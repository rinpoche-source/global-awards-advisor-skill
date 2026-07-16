# 年度申请节奏 · 端到端工作流 · 数据库建设

本文件给出三件事: ① 12 个月申请节奏; ② 单个奖项从选型到归档的标准流程; ③ 3000 条情报库的建设四阶段。

---

## 1. 年度 12 个月节奏

| 月份 | 工作重点 |
|---|---|
| 1 月 | 建立年度奖项日历; 锁定 Cannes、Fast Company、ESG、设计奖早鸟; 收集上一年结果数据 |
| 2 月 | 品牌、ESG、设计、科技奖集中写案例; 制作案例视频脚本 |
| 3 月 | Red Dot、IDEA、R&D 100、Webby 等重点投递; 准备样品与授权 |
| 4 月 | 建筑、数字、ESG、管理奖投递; 做第一批 PR 素材 |
| 5 月 | 科技、设计、制造、行业专项补投; 复盘入围情况 |
| 6 月 | Cannes 等颁奖节点传播; 准备 Q3 数字/创业类奖项 |
| 7 月 | CES Innovation、创业成长榜单、区域奖项资料更新 |
| 8 月 | 产品上市奖项绑定; 整理专利、测试、客户证明 |
| 9 月 | iF、Webby、Lovie、区域商业奖投递 |
| 10 月 | 明年预算、奖项库更新、旗舰奖提前写作 |
| 11 月 | GOOD DESIGN、Fast Company、设计类奖项投递 |
| 12 月 | 年度获奖资产归档; 下一年度奖项组合策略 |

> 用 `score_awards.py --month <月>` 可动态查看当月时间窗口匹配的奖项。

---

## 2. 单个奖项端到端工作流

```text
① 选型     → score_awards.py 筛选出匹配奖项, 人工核验 Source URL 与时间/费用
② 评分     → 按 scoring.md 模型打分, 确定等级 (必投/重点/选择性)
③ 建档     → 在 database.csv 复制 taxonomy.md §5 模板, Status=Preparing, 填 Internal Owner
④ 写材料   → 套用 materials.md 五段式 + 素材包, 对齐该奖 Judging Criteria
⑤ 核验     → materials.md §5 自检清单; 官网二次核验截止日/费用/类别
⑥ 投递     → Status=Submitted; 记录投递编号与联系人
⑦ 跟踪     → Finalist / Winner 更新状态; 归档获奖传播包 (materials.md §4.8)
⑧ 复盘     → 入围/未入围原因回流到评分模型, 优化下次选型
```

状态流转: `To Research → Watchlist → Preparing → Submitted → Finalist → Winner`, 失败/过期 → `Archived`。

---

## 3. 数据库建设四阶段 (向 3000 条演进)

### 阶段 1:种子库 300 条 (2–4 周)
- 覆盖十大战略分类、主要区域、关键行业
- 输出: 300 条基础字段 + 50 条深度档案 + 年度申请日历
- 当前 V1 已交付 168 条 (含 71 条深度档案 + 97 条候选人), 接近该阶段目标

### 阶段 2:扩展库 1000 条 (6–8 周)
- 加入区域奖、行业奖、媒体榜单、协会奖、会议奖
- 输出: 1000 条标准化数据 + 评分模型 + 投递优先级

### 阶段 3:完整库 3000 条 (3–6 个月)
- 形成企业内部 Global Awards Intelligence Database
- 输出: 3000 条记录 + 年度更新机制 + 申请管理看板 + 获奖资产库

### 阶段 4:运营机制 (每月)
1. 官网申请时间变更
2. 新增/取消类别
3. 费用更新
4. 往届获奖案例
5. 公司内部可投项目匹配
6. 已投递状态与结果

> 扩展数据库: 编辑 `scripts/build_database.py` 的 `SEED/S5/SECTION6` 数据后重跑,
> 或直接在 `references/database.csv` 追加行 (保持表头列顺序)。

---

## 4. 每月运营 Checklist
- [ ] 标记本月 `Status=Preparing` 奖项的截止日提醒
- [ ] 对 `To Research` 候选人按 `--top` 抽检, 核验后转 `Watchlist`
- [ ] 更新上月 `Submitted` 奖项结果 (Finalist/Winner/Archived)
- [ ] 把新获奖资产归入 materials.md §4 传播包
- [ ] 用 `score_awards.py --month <下月>` 预排下月重点
