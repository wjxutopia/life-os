# 概念 31 — Agent 记忆与上下文 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13 Embedding]] [[learning/AI工程师/concepts/16_RAG.md|concept-16 RAG]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34 Agent Skills]]

---

## 查询记录

### 2026-06-04 — 腾讯混元 Hy-Memory 长期记忆插件
- **来源**: AI HOT 2026-06-01，X：腾讯混元
- **类型**: 🏛 官方一手
- **关键发现**: 专为 OpenClaw 等长期协作 Agent 设计的记忆插件。基于 6 层记忆框架 + System1/System2 双系统 + 三层进化链。性能数据：记忆数量减少 70% 以上，单条记忆信息密度提升 45% 以上，超长上下文场景中 token 消耗降低 35%，记忆更新速度提升 20%
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/TencentHunyuan/status/2061372535267357029
- **结论**: 记忆产品化的最新案例。6 层框架+双系统+进化链可作为记忆系统的架构参考

### 2026-06-04 — WorldMemArena 多模态 Agent 记忆基准
- **来源**: AI HOT 2026-05-28，HuggingFace Daily Papers（arXiv: 2605.29341）
- **类型**: 🏛 学术论文
- **关键发现**: 提出"行动-世界交互循环"记忆模型，构建 WorldMemArena 基准（400 个多会话多模态任务）。首次对长上下文、RAG 等手工设计系统与基于框架的记忆 Agent 进行直接比较。关键发现：记忆写入与存储质量的提升不直接带来性能改善；多模态记忆在利用视觉证据及跨领域稳定性上仍存在挑战
- **可信度**: 🟢 学术论文
- **链接**: https://arxiv.org/abs/2605.29341
- **结论**: 记忆系统评估的前沿研究。可用于教学中"记忆不是存得越多越好"的论点

### 2026-06-04 — Mem0 / Letta / NVIDIA Memoria 产品现状
- **来源**: 前期研究 + GitHub 数据（知识截止日期内）
- **类型**: 🟢 多源交叉
- **关键发现**: Mem0 Cloud（6.8 万星，$42M B 轮，2026 推企业安全版）— 观测学派代表；Letta/MemGPT（3.5 万星）— 操作系统学派代表；NVIDIA Memoria（GTC 2026 发布）— "Git for Memory"框架，Copy-on-Write 让记忆可回溯/可审计/可信赖
- **可信度**: 🟢 GitHub 公开数据 + 官方发布
- **结论**: 记忆三代演进（向量→结构化→基础设施）和三大学派（图基/操作系统/观测）的分类框架已稳定

### 2026-06-04 — 记忆策展（Memory Curation）概念
- **来源**: 社区共识 + Hermes Agent 自我进化记忆模式
- **类型**: 🟡 社区提炼
- **关键发现**: 自动去重、合并相似项、归档过时内容，避免记忆库膨胀退化。Hermes 模式：Agent 完成复杂任务后自动抽取可复用推理模式，以 SKILL.md 持久化——记忆不是被动存储，是主动学习
- **可信度**: 🟡 社区实践共识
- **结论**: 记忆策展是记忆系统的关键但常被忽略的环节

### 2026-06-04 — 记忆选型框架（2026 实用判断）
- **来源**: 前期研究 + 社区共识
- **类型**: 🟡 社区共识
- **关键发现**: 初创快速落地→Mem0 / 研究探索→Letta/A-MEM / 企业工作流→LangGraph Memory / 知识密集型（法律/金融）→LlamaIndex Memory / 高精度合规→Zep。关键原则：先不用框架直接用 RAG+向量库，等"记忆管理"本身成为瓶颈再引入专用方案
- **可信度**: 🟡 选型建议，非绝对标准
- **结论**: "先用简单方案，再升级"的工程原则比具体选型更重要

### 2026-04-23 — Claude Managed Agents 推出内置记忆功能（公测）
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: 基于文件系统的记忆层，Agent 从每个会话中学习并优化跨会话性能。记忆以文件形式存储，开发者可通过 API 导出和管理，支持权限范围、审计日志和并发访问。实际效果：Rakuten Agent 减少 97% 首过错误；Wisedocs 文档验证流程加快 30%；整体降低 27% 成本、减少 93% 延迟。
- **可信度**: 🟢 官方发布 + 客户数据
- **链接**: https://claude.com/blog/claude-managed-agents-memory
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]] [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35 Agent经济学]]
- **结论**: Agent 记忆从社区方案走向平台原生功能的分水岭。97% 首过错误减少是记忆投资回报率的最强数据点。文件系统存储（非向量库）的选择值得注意。

### 2026-05-03 — 个人 AI 助手的身份持久性：换模型不等于换人
- **来源**: X（@frxiaobei）
- **类型**: 🟠 个人观察
- **关键发现**: 将 AI 助手底层模型从 Claude 切换至 GPT-5.5 后，能力提升但互动风格陌生。核心洞察：个人 AI 助手的价值在于可迁移的"身份层"（USER.md + MEMORY.md + SOUL.md），而非特定模型。记忆系统是身份独立于模型供应商的关键。
- **可信度**: 🟠 个人经验，但模式可推广
- **链接**: https://x.com/frxiaobei/status/2050591638054203871
- **关联**: [[learning/AI工程师/concepts/34_Agent-Skills.md|概念34 Agent Skills]]
- **结论**: 记忆与身份的关系——记忆不只是"存信息"，更是"你是谁"的持久化。身份层可迁移是用户不被供应商锁定的关键。

### 2026-05-18 — GBrain：Garry Tan 开源的 8 层 Agent 知识系统
- **来源**: X（@AYi_AInotes）
- **类型**: 🟠 单一来源（开源项目经二手转述）
- **关键发现**: 不是 RAG 工具，而是知识系统。8 层结构：前 4 层升级基础检索，后 4 层实现终身记忆和自我进化。Agent 能持续追踪用户的人际关系、决策轨迹和认知演化。Markdown 为最高优先级数据源，已在生产环境处理大量数据。
- **可信度**: 🟠 开源项目，经二手转述
- **链接**: https://x.com/AYi_AInotes/status/2055954675526934642
- **关联**: [[learning/AI工程师/concepts/16_RAG.md|概念16 RAG]]
- **结论**: 记忆系统的分层设计参考——不是堆更多向量，而是从检索（前 4 层）到进化（后 4 层）的升级路径。Markdown 优先的数据策略值得借鉴。

### 2026-05-18 — 研究揭示：LLM Agent 的记忆重写机制损害可靠性
- **来源**: X（@rohanpaul_ai 转述研究）
- **类型**: 🟡 学术研究转述
- **关键发现**: LLM Agent 通过将原始经历压缩为书面教训建立记忆，但反复重写记忆导致错误分组、规则过度泛化或过拟合。GPT-4 无记忆时可 100% 解决小型 ARC-AGI 问题集，建立记忆并流式更新后性能降至约 54%。伊利诺伊大学与清华等机构联合研究。
- **可信度**: 🟡 学术研究经二手转述，原始论文需核实
- **链接**: https://x.com/rohanpaul_ai/status/2055919204591902771
- **关联**: [[learning/AI工程师/concepts/32_推理模型.md|概念32 推理模型]]
- **结论**: 记忆不是无代价的。记忆重写可能引入比遗忘更严重的系统性错误。100%→54% 的性能退化是最有力的警示数据点。

### 2026-05-26 — Harness、Scaffold 与 AI Agent 术语辨析：模型本身是无记忆的
- **来源**: Hugging Face Blog
- **类型**: 🟡 社区科普
- **关键发现**: 模型（Claude、GPT）本身是无记忆、无循环的 LLM。其行为由 Scaffolding（行为定义层，如系统提示、工具描述）塑造，Harness（执行层）负责调用模型、处理工具调用与控制循环。记忆不是模型属性，是 Harness 提供的服务。
- **可信度**: 🟡 社区共识梳理
- **链接**: https://huggingface.co/blog/agent-glossary
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27 Agent基础循环]]
- **结论**: "模型无记忆"是理解 Agent 记忆系统的第一性原则。所有记忆方案本质上都是在无状态模型外面包一层状态管理层。

### 2026-05-28 — Anthropic 零信任安全框架：记忆投毒是 Agent 特有威胁
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: 提出三层零信任架构（基础/高级/优化级）及八阶段实施流程。明确列出 Agent 特有威胁：提示注入、工具投毒、记忆投毒。前沿 LLM 将漏洞利用周期从数月压缩至数小时，Agent 的自主决策与执行能力加剧风险。
- **可信度**: 🟢 官方安全框架
- **链接**: https://claude.com/blog/zero-trust-for-ai-agents
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|概念17 Agent安全]]
- **结论**: 记忆投毒是独立于提示注入的新威胁类别——攻击者不直接控制当前对话，而是污染记忆库以持续影响后续所有会话。记忆系统的安全设计必须将对记忆的写入视为不可信输入。

### 2026-06-04 — Karpathy 的 llm-wiki 项目获超五千星
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2062054848762450324
- **类型**: 🟠 单一来源
- **关键发现**: @karpathy 的 llm-wiki 在几周内获得了 5,000+ 颗星；其理念是：停止在每个会话中重新发现知识；让一个大语言模型构建并维护一个维基，每次使用时它都会变得更智能；以下是如何使用 @opencode + @justsisyphus OMO + SiliconFlow 构建你自己的版本 🧵
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/SiliconFlowAI/status/2062054848762450324
- **关联**: [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Dreaming: ChatGPT 推出更强的记忆系统，更好记住用户偏好
- **来源**: OpenAI：官网动态（RSS · 排除企业/客户案例） + https://openai.com/index/chatgpt-memory-dreaming
- **类型**: 🏛 官方一手
- **关键发现**: ChatGPT 推出名为 Dreaming 的新记忆系统，能够更有效地记住用户偏好，并在跨对话场景中保持上下文的新鲜感和相关性，从而提升助手的个性化体验
- **可信度**: 🟢 + OpenAI官方
- **链接**: https://openai.com/index/chatgpt-memory-dreaming
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Meet OpenJarvis：一个本地优先的设备端个人AI智能体框架，支持工具、记忆与学习
- **来源**: MarkTechPost（RSS） + https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **类型**: 🟠 单一来源
- **关键发现**: Stanford 研究人员发布 OpenJarvis，一个完全在设备端运行推理、智能体、记忆与学习的开源框架；它将个人 AI 系统分解为五个可组合原语：Intelligence、Engine、Agents、Tools & Memory 和 Learning；该框架与最佳云端模型的性能差距在 3.2 points 以内，边际 API 成本降低约 800 倍
- **可信度**: 🟠 + AI资讯聚合
- **链接**: https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Google AI 本周产品更新：Nano Banana 2、Co-Scientist、dreamb...
- **来源**: X：Google AI (@GoogleAI) + https://x.com/GoogleAI/status/2062942864288387430
- **类型**: 🟡 权威二手
- **关键发现**: Google AI 本周发布多项更新：Nano Banana 2 及 Pro 正式 GA，可通过 Gemini Enterprise Agent Platform、Gemini API 和 Google AI Studio 获取；Co-Scientist 多智能体系统面向科研自动生成优化新假设；Google Labs 推出 dreambeans，根据用户 Google 应用数据每日生成个性化话题集；Gemma 4 12B 统一无编码器多模态模型可完全离线运行于笔记本
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/GoogleAI/status/2062942864288387430
- **关联**: [[learning/AI工程师/concepts/26_视频生成.md|concept-26-video-understanding]] [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|concept-33-multimodal-gui]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 五个实验室，五个心智：用小模型构建多模型金融剧情游戏
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim-v2
- **类型**: 🏛 官方一手
- **关键发现**: Thousand Token Wood v2使用四个不同实验室的小模型（gpt-oss-20b、MiniCPM3-4B、Nemotron-Mini-4B及微调Qwen 0.5B）驱动金融模拟游戏的智能体；核心发现是异构服务层摩擦在于vLLM 0.22.1需CUDA工具包，而非模型本身；通过容忍性JSON解析层，添加模型只需一条配置；信息隔离确保内幕标志不在提示词中，扫描测试验证无泄露
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim-v2
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】Mem0/Letta/Graphiti 融资与星数纠正
- **来源**: Economic Times、vectorize.io、GitHub
- **类型**: 🟢 多源交叉
- **关键发现**: (1) Mem0 累计融资 $24M（种子 $3.9M + A 轮 $20M），非 $42M B 轮；stars ~42K-48K，非 68K；(2) Letta/MemGPT ~21K-22K stars，非 35K；(3) Graphiti ~20K-24K stars，非 32K——三家星数被系统性高估约 50%
- **可信度**: 🟢 财经媒体 + GitHub 公开数据
- **链接**: https://github.com/mem0ai/mem0, https://github.com/letta-ai/letta, https://github.com/getzep/graphiti
- **关联**: [[learning/AI工程师/concepts/16_RAG.md|concept-16]]
- **结论**: 课程中 6 处 Mem0/Letta/Graphiti 星数和融资额已全部修正
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim-v2
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]]
- **结论**: 教学中用于概念与行业实践连接
