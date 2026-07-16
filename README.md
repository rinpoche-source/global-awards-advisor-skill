全球企业奖项申请顾问
按照企业战略用途分类：

品牌影响力奖（Brand Reputation）

工业设计与产品创新奖（Industrial Design & Product Innovation）

科技创新奖（Technology & R&D）

商业管理奖（Business Excellence）

可持续发展 ESG 奖（Sustainability）

制造业与工业工程奖（Manufacturing & Engineering）

建筑与空间设计奖（Architecture & Interior）

数字产品 / UX / AI 奖（Digital Innovation）

创业与成长企业奖（Startup & SME）

行业专项奖（汽车、医疗、能源、消费品等）

全球大约168 个奖项 (16 种子 + 52 重点档案 + 100 扩展候选人),覆盖全部 10 大战略分类,官网链接全收录。

串成 4 个工作流 + 单奖项 8 步端到端 + 年度 12 月节奏 + 数据库四阶段建设等
如何用：

# 科技公司 8 月找 AI 相关奖
python score_awards.py --category "Technology & R&D" --industry AI --month 8 --min-score 60

# 品牌团队全球范围看重点以上
python score_awards.py --category "Brand Reputation" --region Global --min-score 70 --top 15

# 扩展数据库:改 build_database.py 后重跑即可
python build_database.py
