# 操作日志

## [2026-06-12] schema | 断链清零 + Lint 流程分工优化

- 全库 641→0 断链。zhishiku 批：去掉不存在的概念/source 的 wikilink 标记保留文字；research 批：`概念N`/`concept-N` 格式统一映射到 `concepts/NN_名称.md`
- `lint-guide.md`：「缺失」维度拆分为「缺失概念」（语义判断）+「断链检测」（由 `vault-scan.py` 独立处理）。Lint 流程启动前先跑扫描，跳过断链直接进入内容层检查
- 断链面板从 `dashboard/` 移入 `tools/`，与 `vault-scan.py` 同目录

## [2026-06-11] schema | CLAUDE.md 拆分为核心规则 + 三个流程指南

- CLAUDE.md 从 ~360 行压缩到 204 行，保留所有核心规则（角色、禁区、YAML、信息源优先级、交叉引用、concept 标准、术语注册表、跨区域联动、index/log、Schema 演化）
- 新建三个流程指南文件，触发时读取：
  - [[../ingest-guide]]（87 行）— 普通 Ingest + 大源处理 + Deep Ingest + 审阅
  - [[../query-guide]]（24 行）— Query 流程 + 回答格式
  - [[../lint-guide]]（41 行）— 三级粒度 + 7 维检查 + 汇报
- 目录结构新增三个指南文件的条目
- 核心流程section 改为触发条件表格，指示 LLM 先读对应指南再执行

## [2026-06-11] schema | 审计修复补充 9 项

排除规模敏感误判后，修复剩余的 9 项建议修/可优化：

- **#6 大源分批暂存持久化**：指定 `.draft-<源标题>.md` 草稿文件作为暂存载体
- **#7 潜在共振可复现性**：增加 ≥3 个共享关键词/原理的判定条件，移至"深度 Lint"可选维度
- **#8 Deep Ingest 子 agent fallback**：不支持并行时串行执行，结果相同
- **#9 YAML-Ingest 交叉引用**：YAML 节末尾增加各 type 页面内容结构的关键引用
- **#10 Query 说不时记录洞察**：在 log 中追加 3-5 句未保存洞察摘要，供后续 Deep Ingest 重新发现
- **#11 跨区域矛盾 Lint 整合**：Lint 矛盾维度新增 notes vs wiki 矛盾检测，引用跨区域联动规则
- **log 格式统一**：在 wiki/log.md section 定义统一格式，所有流程引用之，不再各处重复示例
- **bootup 指令前移**："每次对话先读本文件"从文件末尾移到角色段第 1 行，删除末尾重复
- **Lint 治疗动作**：汇报后对 LLM 可修复的问题提议修复方案，需用户决定的问题仅列选项
- **raw/ backlog 策略**：Ingest 章节开头新增——空闲时主动提醒未摄入文件，建议每批 3-5 源

## [2026-06-11] schema | 审计修复 5 项 + AI 分析报告 confidence 规则修正

基于独立子 agent 对 zhishiku/CLAUDE.md 的全面审计，修复了 4 个 bug + 1 条规则修正：

- **#1 删除 projects/ 空目录引用**：目录结构中移除了指向不存在目录的 `../../projects/` 条目
- **#2 删除"所有原始资料"冗余 section**：该 section 与 Ingest/Query 的 raw/ 读取规则冲突，且信息量已被前文覆盖
- **#3 快速 Lint 首次运行 fallback**：新增"首次运行或无法确定上次 Lint 时间 → 降级为全量 Lint"
- **#4 魔鬼代言人暂存 fallback**：第 3 步末尾新增"等待确认期间若上下文丢失 → 重新读取源恢复质疑内容"
- **#5 AI 分析报告 confidence 规则修正**：从"全部标记 low"改为"取决于方法论和引用信源质量"——methodology 透明 + 信源可追溯 → medium；无方法论 + 信源模糊 → low；多人独立方法论交叉验证 → high。与"谁写的"无关，看"怎么写的和引了什么"

## [2026-06-11] schema | Ingest + Lint 蒸馏启发升级

以知识蒸馏的四种机制为启发，系统性地升级了 Ingest 的提取深度和 Lint 的关系扫描能力：

**Ingest 侧（4 项）**：
- **特征蒸馏**：source 摘要页按需增加「论证结构」section——不是复述结论，是提取结论背后的论证框架
- **注意力蒸馏**：魔鬼代言人步骤新增"注意力分配检查"——作者把篇幅花在哪儿、完全没提什么、揭示了什么立场
- **交叉引用置信度标注**：引用 confidence: low 的概念时必须标注——防止低置信度概念通过网络引用在视觉上获得与高置信度概念同等的可信度
- **Deep Ingest 涌现判断**：交汇洞察必须产出至少一条"涌现判断"——不来自任何单源、只能通过同时看到多源才能得出的新认识

**Lint 侧（2 项）**：
- **潜在共振**：扫描互相链接的 concept 页面，发现论证结构相同但来自不同领域的底层同构——标注并建议交叉引用或创建 analysis 页
- **低置信度引用膨胀**：扫描 confidence: low 但被 ≥3 个 medium+ 页面引用的概念——标注膨胀风险

**底层逻辑**：Lint 的七个维度（原5个+新2个）共享同一个核心——系统的结构缺陷不在任何单一组件里，在组件之间的关系中。Lint = 对 wiki 做一次"升温"，暴露页面间关系里暗藏的问题

## [2026-06-11] ingest | 涌现 横纵分析报告（150 年跨学科史）

- 新建 source：[[wiki/sources/涌现 横纵分析报告]] — DeepSeek 22KB，20 信源，150 年五阶段 + 四大 AI 涌现场景 + 三大派别 + 三个未来剧本
- 新建 concepts（2）：[[wiki/concepts/涌现]]、[[wiki/concepts/More Is Different]]
- 新建 entities（3）：[[wiki/entities/Jason Wei]]、[[wiki/entities/Rylan Schaeffer]]、[[wiki/entities/Philip Anderson]]
- 更新 glossary：注册 4 个术语（涌现/Grokking/思维链/相变）
- 交叉发现 A：Jason Wei vs Rylan Schaeffer 的涌现之争和 Philip Anderson 1972 年的 More Is Different 构成了一个历时呼应——50 年前 Anderson 论证"规模创造新性质"，50 年后 Wei 用同一逻辑为大模型涌现辩护，Schaeffer 用度量假象攻击它
- 交叉发现 B：Grokking 的三阶段相变（惰性→独立特征→交互特征）与 [[wiki/concepts/Loop Engineering]] 的 Harness→Loop 跃迁共享"阈值以下有害、阈值以上有益"的 U 型曲线结构
- 交叉发现 C：涌现的"不可从局部推导"和 [[wiki/concepts/知识蒸馏]] 的"暗知识"是同一个硬币的两面——涌现解释为什么整体大于部分之和，暗知识解释为什么部分之和丢失了整体的信息

## [2026-06-11] ingest | 内容创作三步法（数字生命卡兹克）

- 新建 source：[[wiki/sources/内容创作三步法]] — 三年从零到近百万粉的内容方法论内部分享
- 新建 concept：[[wiki/concepts/内容创作三步法]] — 底层讲故事 + 三步(信息→角度→创作) + 四数据指标
- 交叉发现：找角度的核心"陌生化"与 Loop Engineering 的"换框架看问题"、三重验证的"排他性"同源——都不是从已知中推导，而是从已知中发现未知的视角
- 同一作者的第二个 ingest（前一篇：[[wiki/concepts/脚本-Skill-Agent三层金字塔]]），两篇形成互补——工具选择优先级 + 内容创作方法论

## [2026-06-11] ingest | 运营 AI-Native 工程团队（Anthropic 博客）

- 新建 source：[[wiki/sources/运营 AI-Native 工程团队]] — Claude Code 团队一线实践：四个流程重写 + 三条原则 + 三个指标
- 新建 concept：[[wiki/concepts/AI-Native 工程组织]] — agentic coding 成为默认后工程组织的结构性变化，人的价值从产出量转向判断力
- 交叉发现：本文是 [[wiki/concepts/AI-Native Startup 四阶段框架]] Launch 阶段的具体案例展开——"自动化一切可自动化的"+"杀死过时流程"+"角色模糊化"三个主题在 Founder's Playbook 和本报告中独立收敛

## [2026-06-11] ingest | 知识蒸馏 横纵分析报告（20 年完整史）

- 新建 source：[[wiki/sources/知识蒸馏 横纵分析报告]] — 64 信源，五阶段 20 年演化 + 七技术对比 + 暗知识到暗人格概念泛化 + 三个未来剧本
- 新建 concepts（2）：[[wiki/concepts/知识蒸馏]]、[[wiki/concepts/暗知识]]
- 新建 entity：[[wiki/entities/Geoffrey Hinton]] — 深度学习教父，暗知识提出者
- 更新 glossary：注册 4 个术语（知识蒸馏/暗知识/温度参数/人物蒸馏），合并重复的人物蒸馏条目
- 交叉发现 A：暗知识→暗人格的概念泛化存在理论上限——Hinton 有温度 T 暴露暗知识，人的暗人格没有对应的"温度参数"
- 交叉发现 B：知识蒸馏五阶段中"Born-Again Networks 学生超越教师"与 Darwin 棘轮形成对照——蒸馏的"提炼>复制"= Darwin 的"只保留改进"
- 交叉发现 C：知识蒸馏的五阶段叙事和 Loop Engineering 的四级台阶叙事共享"门槛降低、对象抽象化"的进步主义逻辑——两者都需要警惕"演化=进步"的隐含假设

## [2026-06-11] ingest | Nuwa Skill（女娲造人术）

- 新建 source：[[wiki/sources/Nuwa Skill]] — 花叔的六阶段人物 Skill 蒸馏系统，6 路 Agent 采集 + 三重验证提炼 + 诚实边界
- 新建 concepts（2）：[[wiki/concepts/Nuwa Skill 人物蒸馏系统]]、[[wiki/concepts/三重验证提炼法]]
- 更新 entity：花叔已知作品新增 Nuwa Skill、Huashu 系列
- 更新 glossary：注册 3 个新术语（三重验证、人物蒸馏、认知操作系统）
- 底层资产：读取 extraction-framework.md（三重验证方法论 + 表达DNA量化 + 矛盾处理原则）
- 交叉发现 A：Nuwa 与 zhishiku 结构同构——6 路采集≈并行 ingest、三重验证≈魔鬼代言人+confidence、诚实边界≈source 质疑 section。Nuwa 产出线性 Skill，zhishiku 产出网络化 wiki
- 交叉发现 B：三重验证可直接用于 zhishiku 的 concept 创建判断——跨域复现≈多源交叉验证、生成力≈独立可引用、排他性≈非通用观点。可在 concept 创建标准中内化此方法

## [2026-06-11] ingest | Darwin Skill（自主 Skill 优化器）

- 新建 source：[[wiki/sources/Darwin Skill]] — 花叔的自主 Skill 优化器 v2.0，9 维 rubric + git 棘轮 + 人在回路三层守关
- 新建 concepts（2）：[[wiki/concepts/Darwin Skill 自主优化器]]、[[wiki/concepts/Skill 9 维评估 Rubric]]
- 新建 entity：[[wiki/entities/花叔]] — Agent Skill 生态开发者
- 更新 glossary：注册 4 个新术语（Darwin Skill、棘轮机制、SkillLens、SkillOpt）
- 交叉发现：Darwin 的 9 维 rubric（dim5 可执行具体性、dim9 反例黑名单）与 zhishiku 自身的 concept 创建标准、CLAUDE.md 禁区形成映射——都是"定义 not-to-do 比定义 to-do 更值钱"
- 学术根系：SkillLens（arXiv 2605.23899）+ SkillOpt（arXiv 2605.23904），微软 2026-05-22 发布

## [2026-06-11] ingest + schema | 横纵分析法 hv-analysis Skill ingest + Deep Ingest 流程

- 新建 source：[[wiki/sources/横纵分析法 hv-analysis Skill]] — Khazix 的五阶段横纵分析研究 Skill（含 JSON Schema、PDF 生成脚本、反 AI 腔写作规范）
- Schema 演化：zhishiku/CLAUDE.md 新增三项规则
  - **信息源优先级表**：按信息类型区分一级信源和需降级信源，作为 confidence 判断的结构化依据
  - **Deep Ingest 流程**：多源跨主题合成，产出 `wiki/analyses/` 分析页——信息收集→纵向梳理→横向对比→交汇洞察→溯源检查
  - **溯源检查**：Deep Ingest 产出页中每条关键事实声明必须可追溯到具体源，无法溯源标注 `> ❓ 跨源推断`
- 更新 glossary：横纵分析法合并四个源出处，新增 Deep Ingest 术语
- 复盘：之前平行 ingest 的子 agent 用法错误（给了完整方案而非让 agent 独立分析），正确用法是不设框架、只给约束

## [2026-06-10] consolidate | Loop Engineering 概念页合并去重

- 重写：4个概念页以 GLM 为主源重写
  - [[wiki/concepts/Loop Engineering|Loop Engineering]] — 核心枢纽，吸收 AI编程四代范式演进 + Feedback Loop Engineering 内容，新增四级台阶详解、19 节点时间线、五派行业阵营、六原语对比矩阵、魔鬼代言人质疑
  - [[wiki/concepts/Ralph Loop|Ralph Loop]] — 从 GLM 补充 Huntley 背景细节、contextual pressure cooker 机制、Cherny 的 259 PR 量化数据、生态演化、局限性
  - [[wiki/concepts/Harness Engineering|Harness Engineering]] — 从 GLM 补充 Bockeler 发表背景、Osmani 的 guides/sensors 拆解、Anthropic 三角色架构、三个结构性瓶颈详论、Harness=车/Loop=自动驾驶比喻
  - [[wiki/concepts/认知投降|认知投降]] — 吸收 Tokenmaxxing 全部内容，从 GLM 补充 Osmani 原文背景、卸载vs投降区分、三个源共识、Garry Tan "富士康"引用、应对方向
- 删除：3个冗余页面（内容已完整迁移）
  - AI编程四代范式演进 → 内容并入 Loop Engineering 四级台阶
  - Feedback Loop Engineering → 内容并入 Loop Engineering 概念谱系
  - Tokenmaxxing → 内容并入 认知投降
- 保留独立页：Loop Engineering（核心枢纽）、Ralph Loop、Harness Engineering、认知投降
- 重写原则：GLM 为主源（结构骨架），DeepSeek（魔鬼代言人质疑、三个未来剧本展开、Vibe Coding对比、中文社区接受度）和 Kimi（Tokenmaxxing术语、实践案例数据、市场规模、七工具横评）融入补强
- 交叉引用：所有概念页双向链接，附带关系说明（非裸链接）
- 置信度：三源交叉验证 → confidence: medium，单源推断标注 → confidence: low
- index.md 已更新，移除 3 个删除页面，更新 4 个保留页面摘要

## [2026-06-10] ingest-batch | 3×Loop Engineering 横纵分析报告（三 AI 并行 + 汇总合并）

- 处理方式：GLM/DeepSeek/Kimi 三个子 agent 并行执行 ingest，主 agent 补缺（GLM source 页）并汇总去重
- 新建 sources（3）：[[wiki/sources/Loop Engineering 横纵分析-GLM]]、[[wiki/sources/Loop Engineering 横纵分析-DeepSeek]]、[[wiki/sources/Loop Engineering 横纵分析-Kimi]]
- 新建 concepts（7）：[[wiki/concepts/Loop Engineering]]（三源合并，confidence: medium）、AI编程四代范式演进、[[wiki/concepts/Harness Engineering]]、Feedback Loop Engineering、[[wiki/concepts/Ralph Loop]]、[[wiki/concepts/认知投降]]、Tokenmaxxing
- 新建 entities（8）：[[wiki/entities/Addy Osmani]]、[[wiki/entities/Boris Cherny]]、[[wiki/entities/Peter Steinberger]]、[[wiki/entities/Geoffrey Huntley]]、[[wiki/entities/Daniel Demmel]]、[[wiki/entities/Anthropic Claude Code]]、[[wiki/entities/OpenAI Codex]]、[[wiki/entities/MCP 协议]]
- 更新 glossary：注册 10 个新术语，GLM 追加为已有术语的第三信源
- 交叉观察：Loop Engineering 与先前 ingest 的脚本-Skill-Agent 三层 + AI-Native Startup 四阶段形成三角——三层工具选择、四阶段创业、四级 AI 范式，共享同一底层逻辑：人的角色从执行者→编排者

## [2026-06-10] schema | 目录结构清理

- 删除：`journal/`（日记已迁出至顶层 Life OS）、`templates/`（模板已迁出）、`projects/`（迁出至 `E:\life-os\projects\`，与 zhishiku 同级）
- 移除 CLAUDE.md 中的 Notes 区域定义、日记区域定义（笔记格式由 notes/ 下各子目录模板文件自行定义，不在 CLAUDE.md 中规定）
- 新建 notes 模板：`notes/fleeting/闪念笔记模板.md`、`notes/literature/文献笔记模板.md`、`notes/permanent/永久笔记模板.md`

## [2026-06-10] ingest | 《能用脚本就别用Agent。》+《The Founder's Playbook》

- 新建 sources：[[wiki/sources/脚本-Skill-Agent三层金字塔]]、[[wiki/sources/The Founders Playbook]]
- 新建 concepts：[[wiki/concepts/脚本-Skill-Agent三层金字塔]]、[[wiki/concepts/AI-Native Startup 四阶段框架]]、[[wiki/concepts/Claude产品矩阵]]、[[wiki/concepts/AI-Native Startup 失败模式]]
- 新建 entities：[[wiki/entities/数字生命卡兹克]]
- 新建 analyses：[[wiki/analyses/AI技术债与知识管理]] — 审阅后展开分析
- 新建 glossary：[[wiki/glossary]]
- 更新 raw：[[raw/articles/The founder's playbook Building an AI-native startup.md]] — 补充本地 PDF 链接
- 交叉发现：脚本-Skill-Agent 三层 与 Claude 产品矩阵形成跨框架映射（Script≈Chat, Skill≈Cowork, Agent≈Code）
- Schema 演化：zhishiku/CLAUDE.md 新增魔鬼代言人步骤、concept 创建标准（分阶段门槛）、术语注册表机制

## [2026-06-08] query → saved | 三套独立框架的跨源收敛分析
- 新建：[[wiki/analyses/三套独立框架的跨源收敛分析|三套独立框架的跨源收敛分析]] — 毅先生Yeethinks、Dan Koe、ALO 在身份先行、摩擦降低、反馈回路、工具成瘾、负面视觉五个命题上的独立收敛
- 触发问题：跨源共振发现的保存请求
- 核心判断：行为改变是工程问题而非道德问题，五条工程约束可检验任何行为改变方案

## [2026-06-08] ingest-batch | Dan Koe 双视频 + ALO 人生管理系统

- 新建 source：[[wiki/sources/Human 3.0 四象限发展模型|Human 3.0 四象限发展模型]] — Dan Koe 的 Human 3.0 框架
- 新建 source：[[wiki/sources/一天重塑人生协议|一天重塑人生协议]] — Dan Koe 七观点+一整天协议
- 新建 entity：[[wiki/entities/Dan Koe|Dan Koe]] — 美国创作者/作家，Human 3.0 提出者
- 新建 concepts（4个）：
  - [[wiki/concepts/身份认同驱动行为|身份认同驱动行为]] — identity → behavior，行为改变的本质
  - [[wiki/concepts/反愿景|反愿景]] — 用不想要的生活做负面燃料
  - [[wiki/concepts/控制论与目标导向系统|控制论与目标导向系统]] — 目标→行动→感知→对比→迭代的智能系统框架
  - [[wiki/concepts/ALO 人生管理系统设计哲学|ALO 人生管理系统设计哲学]] — 六条设计原则，与已有wiki概念的工程化落地对应
- 更新：[[wiki/concepts/反馈回路|反馈回路]] — 新增控制论视角和身份认同作用
- 更新：[[wiki/concepts/自我设限|自我设限]] — 新增身份认同固化视角和反愿景解法
- 摘要：Dan Koe 的两个框架（Human 3.0 四象限模型和一天重塑协议）与毅先生Yeethinks的24小时重启系统、拖延症神经科学解法形成跨创作者共振——三套框架都指向同一个核心：行为改变的本质不是行动层而是身份层和反馈回路层。ALO 的设计哲学则是对这些理念的工程化落地，六条原则与本库已有概念的对应关系验证了这些概念的实践一致性。

## [2026-06-08] ingest-batch | 毅先生Yeethinks 双视频：《24小时重启系统》《拖延症的神经科学解法》
- 新建 source：[[wiki/sources/24小时重启系统|24小时重启系统]] — 24小时行为设计系统五大模块
- 新建 source：[[wiki/sources/拖延症的神经科学解法|拖延症的神经科学解法]] — 皮质醇循环+认知瘫痪+四套方案
- 新建 entity：[[wiki/entities/毅先生Yeethinks|毅先生Yeethinks]] — B站行为设计/认知科学创作者
- 新建 concepts（9个）：
  - [[wiki/concepts/失控感|失控感]] — 每天在动但没变强的负向循环
  - [[wiki/concepts/自我耗损|自我耗损]] — 意志力有限论
  - [[wiki/concepts/执行意图|执行意图]] — If-then 提前决策
  - [[wiki/concepts/可见交付|可见交付]] — 大脑只奖励可见结果
  - [[wiki/concepts/反馈回路|反馈回路]] — 行为持续的前提条件
  - [[wiki/concepts/认知瘫痪|认知瘫痪]] — 内部冲突导致前额叶死机
  - [[wiki/concepts/反向待办清单|反向待办清单]] — 矛盾干预夺回控制权
  - [[wiki/concepts/垃圾版本法|垃圾版本法]] — 主动降标破完美主义启动
  - [[wiki/concepts/自我设限|自我设限]] — 通过不开始保护自我形象
- 更新：[[wiki/concepts/原子笔记|原子笔记]] — 添加与可见交付、反馈回路的关系
- 更新：[[wiki/concepts/费曼学习法|费曼学习法]] — 添加与垃圾版本法、反馈回路的关系
- 摘要：毅先生Yeethinks 的24小时重启系统（行为设计层）与拖延症神经科学解法（底层机制层）构成互补。核心主张：不靠意志力靠系统设计，通过降低启动摩擦和制造"我赢了"的反馈回路实现持续行为改变。9个新概念可作为后续分析页（如"反馈回路 vs Zettelkasten 闭环写作"）的素材。

## [2026-06-07] schema | 必需插件章节移至 home.md
- 从 CLAUDE.md 移除"必需插件"章节——插件依赖是基础设施信息，不是 LLM 行为规则
- 移至 home.md 折叠区域（`<details>`），含全部 7 个插件及作用说明

## [2026-06-07] schema | 知识库框架初始化
- 创建目录结构（raw/ wiki/ notes/ journal/ projects/ templates/）
- 创建 CLAUDE.md（完整 Schema，含 Ingest/Query/Lint 工作流）
- 创建 home.md、wiki/index.md、wiki/log.md
- 迁移 6 篇已有 Clippings 到 raw/

## [2026-06-07] ingest | 首批 6 篇源文件
- 新建 sources：[Karpathy LLM Wiki 框架](wiki/sources/Karpathy%20LLM%20Wiki%20框架.md) [Blink 的 LLM Wiki Obsidian 实例](wiki/sources/Blink%20的%20LLM%20Wiki%20Obsidian%20实例.md) [Zettelkasten 笔记系统教学](wiki/sources/Zettelkasten%20笔记系统教学.md) [Obsidian 新手入门教程](wiki/sources/Obsidian%20新手入门教程.md) [Obsidian 日记系统搭建](wiki/sources/Obsidian%20日记系统搭建.md) [Claude Code 搭建本地 AI 知识库](wiki/sources/Claude%20Code%20搭建本地%20AI%20知识库.md)
- 新建 concepts：[Zettelkasten 卡片盒笔记法](wiki/concepts/Zettelkasten%20卡片盒笔记法.md) [LLM Wiki](wiki/concepts/LLM%20Wiki.md) [原子笔记](wiki/concepts/原子笔记.md) [费曼学习法](wiki/concepts/费曼学习法.md) [盖尔定律](wiki/concepts/盖尔定律.md) [ACE 文件夹系统](wiki/concepts/ACE%20文件夹系统.md) [RAG 与编译式知识管理的对比](wiki/concepts/RAG%20与编译式知识管理的对比.md)
- 新建 entities：[Andrej Karpathy](wiki/entities/Andrej%20Karpathy.md) [Niklas Luhmann](wiki/entities/Niklas%20Luhmann.md) [Blink](wiki/entities/Blink.md) [枸杞加水](wiki/entities/枸杞加水.md)
- 新建 analyses：[Zettelkasten 与 LLM Wiki 的互补关系](wiki/analyses/Zettelkasten%20与%20LLM%20Wiki%20的互补关系.md)
- 更新 index.md：全部 18 个页面入索引
- 合计：6 sources + 7 concepts + 4 entities + 1 analysis = 18 新页面

## [2026-06-07] schema | sources.raw 字段格式修正
- 问题：raw 字段使用纯文本路径，在 Obsidian 中不可点击
- 修正：全部 18 个 wiki 页面 + CLAUDE.md：`raw: "raw/xxx.md"` → `raw: "[[raw/xxx.md]]"`
- 理由：raw 字段的核心目的是溯源，必须可点击跳转

## [2026-06-07] review | 最终审计修正
- 修正：4 页 wiki 的 raw 溯源链接断裂（Obsidian 新手教程文件名不匹配）
- 修正：templates/daily-template.md Dataview 代码块转义修复 + 查询改为同年月日匹配
- 修正：wiki/entities/Andrej Karpathy.md 移除 Memex（1945） 断链
- 修正：6 个 source 页面移除 sources.wiki 自引用
- 修正：CLAUDE.md 新增"必需插件"章节，日记描述与模板一致
