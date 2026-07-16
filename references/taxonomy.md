# 战略分类法 · 奖项分层 · 行业垂直

本文件定义全球企业奖项情报数据库的「分类维度」, 是打分、筛选和建库的基础。
数据库字段 `Strategic Category` / `Industry Vertical` / `Region` 必须取自本规范。

---

## 1. 十大战略分类 (Strategic Category)

选择奖项时先对齐战略用途, 避免团队盲目投奖。每个分类对应企业的一类目标与成果物。

| # | 战略分类 (英文, 用作 DB 值) | 中文 | 适合的企业目标 | 常见成果物 |
|---|---|---|---|---|
| 1 | Brand Reputation | 品牌影响力 | 全球声誉、传播案例、雇主品牌、投资者沟通 | 品牌案例、媒体结果、业务增长数据 |
| 2 | Industrial Design & Product Innovation | 工业设计与产品创新 | 产品上市背书、渠道招商、设计能力证明 | 产品图、设计说明、上市数据 |
| 3 | Technology & R&D | 科技创新 | 技术领先性、专利价值、研发实力、B2B 可信度 | 白皮书、专利、性能测试、应用案例 |
| 4 | Business Excellence | 商业管理 | 组织管理、质量体系、客户体验、卓越绩效 | 管理体系、KPI、财务/运营结果 |
| 5 | Sustainability | 可持续发展 ESG | ESG 传播、投资者关系、供应链与合规形象 | ESG 报告、减排数据、第三方认证 |
| 6 | Manufacturing & Engineering | 制造业与工业工程 | 工厂标杆、精益运营、工业自动化、质量工程 | 工厂数据、改善案例、良率/安全指标 |
| 7 | Architecture & Interior | 建筑与空间设计 | 总部/展厅/园区/零售空间传播 | 图纸、摄影、设计说明、交付信息 |
| 8 | Digital Innovation | 数字产品 / UX / AI | App、平台、SaaS、AI 产品、数字服务背书 | 演示、用户数据、UX 研究、AI 合规 |
| 9 | Startup & SME | 创业与成长企业 | 融资、招人、市场背书、国际化曝光 | 增长数据、融资信息、商业模式 |
| 10 | Industry Specific | 行业专项 | 汽车、医疗、能源、消费品、金融、教育等垂直 | 行业指标、合规证书、临床/安全材料 |

> DB 中 `Strategic Category` 必须严格等于上表英文值, 保证 `score_awards.py --category` 能精确匹配。

---

## 2. 五层奖项金字塔 (A–E)

将 3000 个潜在奖项拆成 5 层, 决定资源投入优先级。

| 层级 | 数量建议 | 定义 | 用法 |
|---|---:|---|---|
| A. 全球旗舰奖 | 100–150 | 全球知名度高、媒体和行业认可度强 | 年度重点攻坚, 提前 3–6 个月准备 |
| B. 国际专业奖 | 400–600 | 垂直领域权威, 适合产品线或职能部门 | 与产品上市、技术发布、ESG 节点同步 |
| C. 区域权威奖 | 700–900 | 北美/欧洲/亚太/中东/拉美区域奖项 | 支持海外市场准入和本地公关 |
| D. 行业细分奖 | 1000–1200 | 医疗、汽车、能源、工业、消费品等 | 销售赋能、客户背书、渠道传播 |
| E. 媒体榜单与荣誉 | 500–800 | 媒体榜单、最佳雇主、创新企业、增长榜 | PR 节奏、招聘、投资者关系 |

> 当前 V1 数据库已覆盖 A/B 层高价值奖项 + 部分 C/D 候选; 通过 `score_awards.py --status To Research` 可查看待深挖的候选人。

---

## 3. 行业垂直 (Industry Vertical)

`Industry Vertical` 为多选字段, 用逗号分隔。常见取值:

- 通用: Marketing, Brand, Creative, Product, Design, UX, Service, Architecture
- 科技: R&D, Deep Tech, Engineering, AI, Software, Platform, Consumer Electronics, Digital Health, Smart Home
- 商业: Corporate, PR, HR, Management, Customer Experience, Supply Chain, Quality
- ESG: ESG, Climate, Environment, Responsible Business, SDG, Circular
- 制造: Lean, Operations, Manufacturing, Energy
- 行业: Automotive, Mobility, Pharma, Life Sciences, Medical, MedTech, Energy/Oil&Gas/Power, Solar, Storage, Food&Bev, CPG, Beauty, Fintech, Banking, InsurTech, EdTech

> 筛选时用 `score_awards.py --industry AI` 即在 `Industry Vertical` 中做子串匹配。

---

## 4. 区域 (Region)

单选: `Global` / `North America` / `Europe` / `APAC` / `China` / `Middle East` / `Latin America`。
`Global` 奖项在按区域筛选时默认命中任何区域需求。

---

## 5. 单奖项档案模板 (建档用)

新建奖项记录时, 复制以下模板填入 `database.csv` 对应列:

```text
Award ID:          AW-<前缀>-<序号>   (前缀: BR/DES/TECH/BIZ/ESG/MFG/ARCH/DIG/START/IND)
Award Name EN:
Award Name CN:
Strategic Category:   (取第 1 节十类英文值)
Industry Vertical:    (逗号分隔, 取第 3 节)
Organizer:
Region:
Founded / History:
Award Positioning:
Eligible Applicants:
Recommended Applicant Type:
Key Categories:
Application Window:
Entry Fee:
Required Materials:
Judging Criteria:
Winning Benefits:
Preparation Timeline:
Internal Owner:       (Brand/PR, Product/Design, R&D, ESG, Operations/Mfg, HR, Founder/PR, 行业BU)
Risk Notes:
Source URL:
Last Verified:        (YYYY-MM-DD)
Status:               (To Research / Watchlist / Preparing / Submitted / Finalist / Winner / Archived)
```

## 6. 状态机 (Status)

`To Research → Watchlist → Preparing → Submitted → Finalist → Winner`, 失败/过期回 `Archived`。
每月运营时更新状态 (见 calendar.md 的月度节奏)。
