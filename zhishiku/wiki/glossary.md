# 术语注册表

规范术语的形式和中英文对应。每引入新术语时注册，已有术语在新源中复用时更新出处。

| 术语 | English | 出处 | 定义 |
|------|---------|------|------|
| 产品市场匹配 | Product-Market Fit (PMF) | [[wiki/sources/The Founders Playbook]] | 真实用户群发现产品有价值到愿意留存/付费/推荐的状态 |
| 问题-方案匹配 | Problem-Solution Fit | [[wiki/sources/The Founders Playbook]] | Idea 阶段退出条件：有定性证据证明你在为真实的人解决真实的问题 |
| Agentic Coding | — | [[wiki/sources/The Founders Playbook]] | 用 AI Agent 自主编写、测试、调试、重构生产级代码 |
| 魔鬼代言人 | Devil's Advocate | [[wiki/sources/The Founders Playbook]] | 结构化地让 AI 从反方论证自己的观点，用于对抗确认偏误 |
| 能力下沉 | — | [[wiki/sources/脚本-Skill-Agent三层金字塔]] | 将 Agent 探索后固化的能力向下沉淀为 Skill 或脚本 |
| 卡片盒笔记法 | Zettelkasten | [[wiki/sources/Zettelkasten 笔记系统教学]] | Niklas Luhmann 发明的原子化笔记方法，核心三原则 |
| LLM Wiki | — | [[wiki/sources/Karpathy LLM Wiki 框架]] | Karpathy 提出的 AI 编译式知识管理范式，区别于 RAG |
| 费曼学习法 | Feynman Technique | — | 用自己的话输出 = 真正理解 |
| 执行意图 | Implementation Intention | [[wiki/sources/24小时重启系统]] | If-then 提前写死决策，现场不耗意志力 |
| 自我耗损 | Ego Depletion | [[wiki/sources/24小时重启系统]] | 意志力像电池一样有限，手动对抗自动长期必输 |
| 循环工程 | Loop Engineering | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-DeepSeek]], [[wiki/sources/Loop Engineering 横纵分析-Kimi]] | AI Agent 工程范式：设计能自主发现任务→执行→验证→重复的循环系统 |
| Ralph 循环 | Ralph Loop / Ralph Wiggum Loop | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-DeepSeek]] | Geoffrey Huntley 创建的极简 AI 自主循环技术：while :; do cat PROMPT.md \| agent; done |
| 管控工程 | Harness Engineering | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-DeepSeek]] | Bockeler 公式 Agent = Model + Harness，Harness 是让模型有用和可控的外围设施 |
| 反馈循环工程 | Feedback Loop Engineering | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-DeepSeek]] | Demmel 的四层交互工程分层：Prompt → Context → Feedback Loop → Harness |
| 六大原语 | Six Primitives | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-DeepSeek]] | Osmani 定义的 Loop Engineering 六组件：Automations/Worktrees/Skills/Connectors/Sub-agents/State-Memory |
| 横纵分析法 | Horizontal-Vertical Analysis | [[wiki/sources/横纵分析法 hv-analysis Skill]], [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-DeepSeek]], [[wiki/sources/Loop Engineering 横纵分析-Kimi]] | 融合历时-共时分析的研究方法论，纵向追踪生命史、横向做范式对比、交汇产出新判断 |
| 认知投降 | Cognitive Surrender | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-Kimi]] | 当 AI 循环运行顺畅时工程师停止独立判断、盲目接受 AI 输出的风险 |
| 理解债务 | Comprehension Debt | [[wiki/sources/Loop Engineering 横纵分析-GLM]], [[wiki/sources/Loop Engineering 横纵分析-Kimi]] | 代码存在但人类不理解它，为认知投降的直接后果 |
| Tokenmaxxing | — | [[wiki/sources/Loop Engineering 横纵分析-Kimi]] | Token 经济下激励扭曲：开发者倾向于让 AI 执行更多操作以求更高产出指标 |
| MCP | Model Context Protocol | [[wiki/sources/Loop Engineering 横纵分析-Kimi]] | Anthropic 2025 年底提出的开放标准协议，允许 AI Agent 统一连接外部工具和数据源 |
| 四代范式 | Four-Generation Paradigm | [[wiki/sources/Loop Engineering 横纵分析-GLM]] | Prompt → Context → Harness → Loop 四级 AI 编程范式跃迁 |
| Deep Ingest | — | zhishiku/CLAUDE.md | 以主题为单位的跨源合成 Ingest 变体，产出 wiki/analyses/ 分析页而非单源 wiki 页面 |
| Darwin Skill | — | [[wiki/sources/Darwin Skill]] | 受 Karpathy autoresearch 启发的自主 Skill 优化器，9 维 rubric + git 棘轮 + 人在回路 |
| 棘轮机制 | Git Ratchet | [[wiki/sources/Darwin Skill]] | 只保留有改进的 commit，自动回滚退步——分数只升不降 |
| SkillLens | — | arXiv 2605.23899 | 微软研究院提出的 Skill 质量评估实证研究，发现 LLM 自评准确率 46.4%，加 meta-skill 三维度后 73.8% |
| SkillOpt | — | arXiv 2605.23904 | 微软研究院提出的 validation-gated edits 形式化框架，把 Skill 当作 frozen 模型的"外部可训练状态" |
| 三重验证 | Triple Verification | [[wiki/sources/Nuwa Skill]] | Nuwa 的心智模型筛选漏斗：跨域复现 ≥2 领域 + 有生成力 + 有排他性 |
| 人物蒸馏 | Person Distillation / Persona Distillation | [[wiki/sources/知识蒸馏 横纵分析报告]], [[wiki/sources/Nuwa Skill]] | 知识蒸馏的 Agent 时代泛化：从人类公开表达中提取认知模式，载体为 SKILL.md |
| 认知操作系统 | Cognitive Operating System | [[wiki/sources/Nuwa Skill]] | Nuwa 蒸馏的五层结构：怎么说话→怎么想→怎么判断→什么不做→知道局限 |
| 知识蒸馏 | Knowledge Distillation | [[wiki/sources/知识蒸馏 横纵分析报告]] | "行为模仿"范式：将复杂系统的行为模式迁移到更轻量载体，载体从权重到 SKILL.md |
| 暗知识 | Dark Knowledge | [[wiki/sources/知识蒸馏 横纵分析报告]] | Hinton 概念：教师模型错误类别间的相对概率蕴含数据结构信息，温度 T 是暴露机制 |
| 温度参数 | Temperature T | [[wiki/sources/知识蒸馏 横纵分析报告]] | 蒸馏中的关键参数，T>1 软化 softmax 输出，暴露暗知识；T 越高分布越平坦 |
| JIT 规划 | Just-in-Time Planning | [[wiki/sources/运营 AI-Native 工程团队]] | 编码太快以致预规划赶不上变化 → 原型→内部用户→反馈迭代的规划模式 |
| 陌生化 | Defamiliarization / Ostranenie | [[wiki/sources/内容创作三步法]] | 什克洛夫斯基提出：艺术的目的不是认识新事物，而是对已熟悉的事物产生全新感知——内容找角度的底层逻辑 |
| 赞阅比 | Like-to-Read Ratio | [[wiki/sources/内容创作三步法]] | 公众号质量指标：1 万阅读的点赞数占比，≥2.5% 为硬指标 |
| 涌现 | Emergence | [[wiki/sources/涌现 横纵分析报告]] | 系统规模过临界点后突然出现无法从局部推导的新能力；AI 语境中特指大模型参数越过阈值后的能力跃迁 |
| Grokking | — | [[wiki/sources/涌现 横纵分析报告]] | 网络先完美过拟合训练数据，再经额外训练突然跃迁到泛化——惰性→独立特征→交互特征三阶段相变 |
| 思维链 | Chain-of-Thought | [[wiki/sources/涌现 横纵分析报告]] | 小模型上用思维链反而损害性能，超过约 62B 临界规模后才显著有益——涌现的 U 型曲线证据 |
| 相变 | Phase Transition | [[wiki/sources/涌现 横纵分析报告]] | 涌现的一种物理实现机制：底层机制连续但宏观行为不连续（水结冰），相变 ⊆ 涌现 |
