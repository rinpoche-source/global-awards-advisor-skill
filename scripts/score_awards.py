#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
score_awards.py — 全球企业奖项选型评分器

把《全球企业奖项申请指南》的 100 分评分模型(战略匹配度25 / 权威性20 /
获奖概率15 / 传播价值15 / 准备成本10 / 时间窗口10 / 可复用性5)变成可执行的
筛选与排序工具。

输入:
  - database.csv  (由 build_database.py 生成, 默认读取同目录 ../references/database.csv)
  - 企业画像参数 (命令行或 JSON profile)

输出:
  按综合得分降序排列的候选奖项, 含各维度子分、推荐等级、时间窗口提示。

用法示例:
  python score_awards.py --category "Technology & R&D" --industry AI --month 8
  python score_awards.py --category "Brand Reputation" --region Global --min-score 70
  python score_awards.py --profile myprofile.json
  python score_awards.py --list-categories
"""

import argparse
import csv
import json
import os
import sys

# ---- 评分权重 (与指南一致, 合计 100) ----
WEIGHTS = {
    "strategic_match": 25,   # 战略匹配度
    "authority": 20,         # 权威性
    "win_prob": 15,          # 获奖概率
    "comms": 15,             # 传播价值
    "prep_cost": 10,         # 准备成本
    "timing": 10,            # 时间窗口
    "reuse": 5,              # 可复用性
}

MONTH_TO_Q = {1: "Q1", 2: "Q1", 3: "Q1", 4: "Q2", 5: "Q2", 6: "Q2",
              7: "Q3", 8: "Q3", 9: "Q3", 10: "Q4", 11: "Q4", 12: "Q4"}
QUARTERS = {"Q1": [1, 2, 3], "Q2": [4, 5, 6], "Q3": [7, 8, 9], "Q4": [10, 11, 12]}


def num(v, default=3):
    """把字段安全转成数字; 空或非数字返回 default。"""
    try:
        return float(str(v).strip())
    except (ValueError, AttributeError):
        return default


def parse_window_months(timeline):
    """从 Annual Timeline 文本里尽量解析出涉及的月份, 返回 set(int)。"""
    if not timeline:
        return set()
    t = timeline.lower()
    months = {}
    for i, name in enumerate(
        ["jan", "feb", "mar", "apr", "may", "jun",
         "jul", "aug", "sep", "oct", "nov", "dec"], start=1):
        if name in t:
            months[i] = True
    # 季度解析
    for q, ms in QUARTERS.items():
        if q.lower() in t:
            for m in ms:
                months[m] = True
    return set(months.keys())


def timing_fit(timeline, month):
    """给定目标月份, 评估时间窗口匹配度 (0~1)。"""
    if not month:
        return 0.6  # 未指定月份时取中性值
    win = parse_window_months(timeline)
    if not win:
        return 0.4  # 窗口未知, 保守
    if month in win:
        return 1.0
    # 相邻月份也算半适配
    if (month - 1) in win or (month + 1) in win:
        return 0.7
    return 0.2


def tier(score):
    if score >= 85:
        return "年度必投 (Must-Apply)"
    if score >= 70:
        return "重点观察 (Watch / Apply-if-reusable)"
    if score >= 55:
        return "条件匹配可投 (Selective)"
    return "暂不投 / 观察库 (Backlog)"


def score_row(row, profile):
    cat = profile.get("category", "")
    industry = (profile.get("industry") or "").lower()
    region = (profile.get("region") or "").lower()
    month = profile.get("month")

    difficulty = num(row["Difficulty 1-5"], 3)
    brand = num(row["Brand Value 1-5"], 3)
    sales = num(row["Sales Enablement Value 1-5"], 3)
    esg = num(row["ESG Investor Value 1-5"], 3)

    # 1) 战略匹配度 25: 精确分类命中满分, 行业命中加分, 否则降低
    strategic = 0.0
    if cat and cat.strip():
        if row["Strategic Category"].strip().lower() == cat.strip().lower():
            strategic = 1.0
        else:
            strategic = 0.15
    else:
        strategic = 0.5  # 未指定分类时中性
    # 行业匹配额外加权 (行业是二次筛选信号)
    if industry and industry in (row["Industry Vertical"] or "").lower():
        strategic = min(1.0, strategic + 0.15)

    # 2) 权威性 20: 取品牌传播价值
    authority = brand / 5.0

    # 3) 获奖概率 15: 难度越低概率越高
    win_prob = (6.0 - difficulty) / 5.0
    win_prob = max(0.0, min(1.0, win_prob))

    # 4) 传播价值 15: 品牌 + ESG 综合 (B2B 偏品牌, ESG 项目另加权)
    comms = (brand / 5.0) * 0.7 + (esg / 5.0) * 0.3

    # 5) 准备成本 10: 难度越低成本越低 -> 得分越高
    prep_cost = (6.0 - difficulty) / 5.0
    prep_cost = max(0.0, min(1.0, prep_cost))

    # 6) 时间窗口 10
    timing = timing_fit(row["Annual Timeline"], month)

    # 7) 可复用性 5: 销售赋能价值
    reuse = sales / 5.0

    subs = {
        "strategic_match": strategic,
        "authority": authority,
        "win_prob": win_prob,
        "comms": comms,
        "prep_cost": prep_cost,
        "timing": timing,
        "reuse": reuse,
    }
    total = sum(WEIGHTS[k] * subs[k] for k in WEIGHTS)
    return round(total, 1), subs


def passes_filters(row, profile):
    cat = profile.get("category", "").strip().lower()
    region = (profile.get("region") or "").strip().lower()
    status = profile.get("status", "").strip().lower()
    industry = (profile.get("industry") or "").strip().lower()

    if cat and row["Strategic Category"].strip().lower() != cat:
        return False
    if region and row["Region"].strip().lower() != region:
        # 允许 Global 奖项匹配任何区域需求
        if not (row["Region"].strip().lower() == "global" or region == "global"):
            return False
    if status and row["Status"].strip().lower() != status:
        return False
    if industry and industry not in (row["Industry Vertical"] or "").lower():
        return False
    return True


def main():
    ap = argparse.ArgumentParser(description="全球企业奖项选型评分器")
    ap.add_argument("--database", help="database.csv 路径 (默认 ../references/database.csv)")
    ap.add_argument("--category", help="战略分类 (如 'Technology & R&D')")
    ap.add_argument("--industry", help="行业关键词 (匹配 Industry Vertical, 如 AI)")
    ap.add_argument("--region", help="区域 (如 Global / Europe / APAC)")
    ap.add_argument("--month", type=int, help="目标投递月份 1-12 (用于时间窗口评分)")
    ap.add_argument("--status", help="过滤状态 (如 Watchlist / To Research)")
    ap.add_argument("--min-score", type=float, default=0, help="最低综合分阈值")
    ap.add_argument("--top", type=int, default=0, help="只显示前 N 条")
    ap.add_argument("--profile", help="JSON 画像文件路径 (含上述字段)")
    ap.add_argument("--list-categories", action="store_true", help="列出全部战略分类后退出")
    args = ap.parse_args()

    base = os.path.dirname(os.path.abspath(__file__))
    db_path = args.database or os.path.normpath(
        os.path.join(base, "..", "references", "database.csv"))

    if not os.path.exists(db_path):
        print(f"ERROR: 找不到数据库文件 {db_path}, 请先运行 build_database.py", file=sys.stderr)
        sys.exit(2)

    with open(db_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if args.list_categories:
        cats = sorted({r["Strategic Category"] for r in rows})
        print("可用战略分类:")
        for c in cats:
            print(f"  - {c}")
        return

    profile = {}
    if args.profile:
        with open(args.profile, encoding="utf-8") as f:
            profile = json.load(f)
    for k in ("category", "industry", "region", "status"):
        v = getattr(args, k)
        if v:
            profile[k] = v
    if args.month:
        profile["month"] = args.month

    if not any(profile.get(k) for k in ("category", "industry", "region", "status", "month")):
        print("提示: 未提供任何筛选条件, 将按全部奖项评分 (可用 --category / --industry / --region / --month 聚焦)。",
              file=sys.stderr)

    scored = []
    for r in rows:
        if not passes_filters(r, profile):
            continue
        total, subs = score_row(r, profile)
        if total < args.min_score:
            continue
        scored.append((total, r, subs))

    scored.sort(key=lambda x: x[0], reverse=True)
    if args.top:
        scored = scored[:args.top]

    print(f"{'得分':>5} | {'等级':<26} | {'ID':<14} | 奖项 (EN) | 分类 | 时间窗口")
    print("-" * 110)
    for total, r, subs in scored:
        timing_flag = "●窗口" if subs["timing"] >= 1.0 else ("○临近" if subs["timing"] >= 0.7 else "·待定")
        name = r["Award Name EN"]
        if len(name) > 34:
            name = name[:31] + "..."
        print(f"{total:>5.1f} | {tier(total):<24} | {r['Award ID']:<14} | {name:<34} | {r['Strategic Category'][:10]:<10} | {timing_flag}")
    print("-" * 110)
    print(f"共 {len(scored)} 个候选。推荐等级: 85+ 必投 / 70-84 重点 / 55-69 选择性 / <55 观察库。")


if __name__ == "__main__":
    main()
