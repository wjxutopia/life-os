# 操作日志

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
- 修正：wiki/entities/Andrej Karpathy.md 移除 [[Memex（1945）]] 断链
- 修正：6 个 source 页面移除 sources.wiki 自引用
- 修正：CLAUDE.md 新增"必需插件"章节，日记描述与模板一致
