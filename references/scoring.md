# 奖项选择评分模型与选型流程

本文件把「该不该投这个奖」变成可执行的 100 分评估, 并给出选型决策流程。
脚本 `scripts/score_awards.py` 已实现该模型, 可直接对 `references/database.csv` 打分排序。

---

## 1. 100 分评分模型

每个候选奖项按以下 7 个维度评估, 权重合计 100:

| 指标 | 权重 | 评分问题 | 数据来源 (DB 字段) |
|---|---:|---|---|
| 战略匹配度 | 25 | 是否服务公司本年度品牌/产品/融资/ESG/海外目标 | `--category` / `--industry` 命中 |
| 权威性 | 20 | 主办方、历史、评审、媒体认可度是否足够 | `Brand Value 1-5` |
| 获奖概率 | 15 | 项目与类别是否高度匹配、是否有足够量化结果 | `Difficulty 1-5` (难度越低概率越高) |
| 传播价值 | 15 | 能否用于官网/销售/展会/媒体/招聘 | `Brand Value` + `ESG Investor Value` |
| 准备成本 | 10 | 文案/视频/样品/费用/授权是否可控 | `Difficulty 1-5` (难度越低成本越低) |
| 时间窗口 | 10 | 是否匹配产品上市或传播节点 | `Annual Timeline` + `--month` |
| 可复用性 | 5 | 材料能否复用到多个奖项 | `Sales Enablement Value 1-5` |

### 子分映射 (0–1)
- 战略匹配: 精确分类命中 = 1.0; 行业命中额外 +0.15; 完全不匹配 = 0.15; 未指定分类 = 0.5
- 权威性 = `Brand Value / 5`
- 获奖概率 = `(6 - Difficulty) / 5`
- 传播价值 = `Brand/5 × 0.7 + ESG/5 × 0.3`
- 准备成本 = `(6 - Difficulty) / 5`
- 时间窗口: 目标月在窗口内 = 1.0; 相邻月 = 0.7; 窗口未知 = 0.4; 不在窗口 = 0.2 (未指定月份 = 0.6)
- 可复用性 = `Sales / 5`

综合分 = Σ(权重 × 子分), 范围约 0–100。

### 推荐阈值
- **85–100**: 年度必投 (Must-Apply)
- **70–84**: 重点观察, 若材料可复用则投 (Watch / Apply-if-reusable)
- **55–69**: 仅预算充足或行业适配度高时投 (Selective)
- **<55**: 暂不投, 进入观察库 (Backlog)

---

## 2. 选型决策流程

1. **确定年度目标** → 锁定 1–3 个 `Strategic Category` (如品牌声量 + 科技背书)。
2. **初筛** → 运行 `score_awards.py --category <类> --industry <行业> --month <月>`。
3. **精排** → 用 `--min-score 70` 只看重点以上; 用 `--top 10` 控制数量。
4. **人工校验** → 对 Top 候选打开 `Source URL` 核验年度时间、费用、类别变化 (所有时间以官网为准)。
5. **组合** → 优先选「可复用性」高的奖项, 让一份案例复用 10–20 个奖 (见 materials.md)。
6. **建档** → 把选定奖项 `Status` 从 `Watchlist` 改为 `Preparing`, 写入负责人与时间线。

### 命令行示例
```bash
# 科技公司, 8 月想找 AI 相关奖项
python score_awards.py --category "Technology & R&D" --industry AI --month 8 --min-score 60

# 品牌团队, 全球范围, 只看重点以上
python score_awards.py --category "Brand Reputation" --region Global --min-score 70 --top 15

# 查看所有待研究候选人 (扩展库)
python score_awards.py --status To Research --top 20

# 列出全部战略分类
python score_awards.py --list-categories
```

### JSON 画像 (适合复杂场景)
```json
{
  "category": "Sustainability",
  "industry": "ESG",
  "region": "Europe",
  "month": 11,
  "status": "Watchlist"
}
```
```bash
python score_awards.py --profile myprofile.json
```

---

## 3. 年度奖项组合原则

- **旗舰 + 专业搭配**: 每个战略目标配 1 个 A 层旗舰 + 2–3 个 B 层专业奖, 形成声量梯队。
- **时间错峰**: 避免所有材料集中在同一季度; 按 calendar.md 的月度节奏铺开。
- **材料复用最大化**: 优先选 `Sales Enablement Value` 与 `Brand Value` 双高的奖项, 一稿多投。
- **区域补齐**: 出海企业用 C 层区域奖做本地公关, 不必每个区域都投旗舰。
