# 概念 30 — 多 Agent 协作 + 消息基础设施 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]] [[learning/AI工程师/concepts/19_MCP协议.md|concept-19 MCP协议]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31 Agent记忆]]

---

## 查询记录

### 2026-06-04 — Google Co-Scientist 多智能体科研系统
- **来源**: AI HOT 2026-06-02，X：Google DeepMind
- **类型**: 🏛 官方一手
- **关键发现**: 基于 Gemini 的多智能体系统，为复杂科学问题生成、辩论和演进新颖的假设
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/GoogleDeepMind/status/2061857539977842793
- **结论**: 可作为多 Agent 协作在科研领域的应用案例

### 2026-06-04 — 美团 AI Agent"小美"与腾讯元宝协作
- **来源**: AI HOT 2026-06-01，IT之家（美团Q1财报电话会）
- **类型**: 🟡 权威媒体转述
- **关键发现**: 美团 CEO 王兴透露"小美"将与腾讯元宝深度合作——用户在元宝提交本地服务需求，无缝连接至美团外卖/配送生态。王兴强调"面向智能体的服务（To A）正变得日益重要"
- **可信度**: 🟡 财报电话会内容，媒体转述
- **链接**: https://www.ithome.com/0/958/410.htm
- **结论**: Agent-to-Agent 协作在生产环境的真实案例。可作为"To A"概念的故事锚点

### 2026-06-04 — Apache RocketMQ for AI 专用消息引擎
- **来源**: AI HOT 2026-06-01，X：阿里云 + 官方发布
- **类型**: 🏛 官方一手
- **关键发现**: 专为长时间会话、多 Agent 工作流和公平资源调度构建的新消息引擎。三大特性：Lite-Topics（轻量级主题，Agent 动态创建通信频道，无需事先声明）、有序消息（保证同一任务的消息按顺序投递）、智能流量整形（检测到下游 Agent 过载时自动降速）。解决三个多 Agent 基础设施问题：状态丢失（Agent A 崩溃后 Agent B 不知道上下文）、级联故障（一个 Agent 超时拖垮整个协作链）、突发负载（多个 Agent 同时请求同一资源）。由阿里云大规模构建，现已开源
- **可信度**: 🟢 官方发布 + 开源
- **链接**: https://int.alibabacloud.com/m/1000413178/
- **结论**: 传统消息队列为微服务设计，Agent 场景需要动态拓扑、不确定延迟、长时间会话——这是新的基础设施品类

### 2026-06-04 — 五种多 Agent 架构模式（2026 生产部署统计）
- **来源**: 行业分析 + KPMG/Gartner 报告 + Anthropic Building Effective Agents
- **类型**: 🟢 多源交叉
- **关键发现**: Orchestrator-Worker（~70% 生产部署，全局可控但调度器是单点）、Pipeline（A→B→C 顺序流转，适用固定流程）、Hierarchical（CEO→Manager→Executor 层层委托）、Swarm/Choreography（去中心化，Agent 之间直接通信）、Market-based（Agent 竞标任务）。KPMG 2026 Q1：54% 组织已部署 AI Agent，73% 尝试跨部门 Agent 自动化。Gartner：到 2026 年底 50% 以上大型企业将部署多 Agent 系统
- **可信度**: 🟢 多源交叉验证
- **结论**: Workflow vs Agent 二分法是前置决策——不是所有多步骤任务都需要 Agent。Agent 以延迟和成本换取灵活性

### 2026-04-25 — Sakana AI 发布多智能体编排系统 Fugu Beta
- **来源**: Sakana AI（X 官方账号）
- **类型**: 🏛 官方一手
- **关键发现**: 首款商用多智能体编排产品，动态协调多个前沿基础模型，为每个任务自主选择最优智能体组合与角色分工。在 SWE-Pro、GPQA-D 和 ALE-Bench 上取得 SOTA 成绩。提供 OpenAI 兼容 API。包含 Fugu Mini（低延迟）和 Fugu Ultra（深度推理）两个版本。
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/SakanaAILabs/status/2047596110815056338
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27 Agent基础循环]] [[learning/AI工程师/concepts/32_推理模型.md|概念32 推理模型]]
- **结论**: 多 Agent 编排从研究走向商业产品的标志性事件。动态模型选择是多 Agent 系统降低成本的实用路径。

### 2026-04-28 — Conductor 模型：用 7B 参数协调前沿模型团队
- **来源**: Sakana AI（X 官方账号）
- **类型**: 🏛 学术论文
- **关键发现**: 通过 RL 训练的 7B 模型作为"管理者"动态协调包含 GPT-5、Gemini 等多模型的 Agent 团队。用自然语言输出工作流，指定调用模型、分配子任务、提供上下文。在 LiveCodeBench 上超越所有单个成员模型及昂贵的多 Agent 基线。具备"递归测试时扩展"特性，可自我调用纠正错误。
- **可信度**: 🟢 学术论文
- **链接**: https://x.com/SakanaAILabs/status/2048777689763639741
- **关联**: [[learning/AI工程师/concepts/32_推理模型.md|概念32 推理模型]]
- **结论**: "小模型管大模型"范式的实证——协调器不一定是最大最强的模型。递归自我调用纠正是多 Agent 系统的关键可靠性机制。

### 2026-04-28 — OneManCompany (OMC)：从技能到人才，将异构 Agent 组织为公司
- **来源**: arXiv（cs.AI）
- **类型**: 🏛 学术论文
- **关键发现**: 将技能/工具/配置封装为可移植的"人才"身份，通过类型化接口协调异构后端。社区驱动的"人才市场"实现按需招募，动态弥补能力缺口。"探索-执行-评审"树搜索统一规划、执行与评估。在 PRDBench 达 84.67%，提供终止与无死锁的形式化保证。
- **可信度**: 🟢 学术论文
- **链接**: https://arxiv.org/abs/2604.22446
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35 Agent经济学]]
- **结论**: 多 Agent 系统的组织化隐喻——不是 Orchestrator-Worker 的技术组合，而是公司的人才管理。形式化保证（终止+无死锁）是生产级多 Agent 系统的必要条件。

### 2026-05-13 — Google ADK 构建可暂停/恢复的长时运行多 Agent 系统
- **来源**: Google Developers Blog
- **类型**: 🏛 官方一手
- **关键发现**: 从无状态聊天机器人升级为管理数天/数周企业工作流的 AI Agent。核心架构：持久状态机 + 持久化会话存储 + 事件驱动 Webhook + 多 Agent 委托。Agent 在空闲时间"休眠"，唤醒后以高推理准确性恢复复杂任务。
- **可信度**: 🟢 官方博客
- **链接**: https://developers.googleblog.com/build-long-running-ai-agents-that-pause-resume-and-never-lose-context-with-adk
- **关联**: [[learning/AI工程师/concepts/31_Agent记忆.md|概念31 Agent记忆]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]]
- **结论**: 长时间运行是多 Agent 系统的硬需求。暂停/恢复机制（而非一直保持连接）是企业工作流（HR 入职、审批链）落地的关键工程能力。

### 2026-05-20 — Forge：通过防护机制将 8B 模型多智能体任务从 53% 提升至 99%
- **来源**: Hacker News / GitHub
- **类型**: 🟠 单一来源（开源项目，未经验证）
- **关键发现**: 为自托管 LLM 设计的可靠性层，通过错误解析、重试提示、步骤强制等防护机制和高效上下文管理，将 8B 模型在复杂多步 Agent 任务中从 53% 提升至 99%。提供三种集成方式：全托管工作流运行器、多 Agent 共享调度器、嵌入自有编排循环的 SDK。
- **可信度**: 🟠 开源项目，26 项自建评估，非标准基准
- **链接**: https://github.com/antoinezambelli/forge
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]]
- **结论**: 53%→99% 的提升幅度说明：小模型的瓶颈不在推理能力，而在可靠性工程。防护机制层可能是比换更大模型更经济的路径。

### 2026-05-22 — Claude Code v2.1.147 引入 Workflow 工具，支持确定性多 Agent 编排
- **来源**: Claude Code GitHub Releases
- **类型**: 🏛 官方一手
- **关键发现**: 新增 `Workflow` 工具，支持确定性多 Agent 编排（默认关闭）。将 `/simplify` 重命名为 `/code-review`，支持生成 GitHub PR 内联评论。Workflow 功能逐步从实验走向产品化。
- **可信度**: 🟢 官方发布
- **链接**: https://github.com/anthropics/claude-code/releases/tag/v2.1.147
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29 编码智能体生态]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]]
- **结论**: Claude Code 从单 Agent 走向多 Agent 的关键版本节点。"确定性"编排（vs 即兴）说明 Anthropic 对多 Agent 可靠性的优先级高于灵活性。

### 2026-06-02 — NVIDIA 发布工厂运营蓝图（FOX）：多 Agent 自主工厂管理
- **来源**: NVIDIA Blog
- **类型**: 🏛 官方一手
- **关键发现**: 基于 NVIDIA NemoClaw、AI-Q Blueprint 和 Nemotron 开源模型构建的自主工厂管理 Agent 参考设计。提供统一决策层连接实时机器信号、质量数据和操作警报，实现快速问题解决。针对 DGX Station 桌面部署优化。
- **可信度**: 🟢 官方发布
- **链接**: https://blogs.nvidia.com/blog/factory-operations-fox-blueprint-ai-brain
- **关联**: [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33 多模态+GUI Agent]]
- **结论**: 多 Agent 在工业/制造业的真实落地蓝图。连接物理信号（机器数据）+ 数字决策（AI Agent）是多 Agent 系统最有价值的落地场景之一。

### 2026-06-03 — Claude Code 动态工作流：模型在运行时即兴创建多 Agent 框架
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: 模型在运行时即兴创建和协调拥有独立上下文窗口的子 Agent，解决单一上下文中长时间执行可能出现的"智能惰性"。通过 JavaScript 文件生成和协调子 Agent。适用于研究、安全分析、代码审查等高价值复杂任务，消耗更多 token，最佳实践仍在发展中。
- **可信度**: 🟢 官方发布
- **链接**: https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]] [[learning/AI工程师/concepts/31_Agent记忆.md|概念31 Agent记忆]]
- **结论**: "即兴创建"是 Agent 多 Agent 范式的质变——不是预先设计的 Orchestrator-Worker，而是 Agent 自己判断何时需要子 Agent、需要什么样的子 Agent。独立上下文窗口解决"智能惰性"是多 Agent 的一项新价值主张。

### 2026-06-04 — OpenClaw 2026.6.1发布：新增Windows节点与技能工坊
- **来源**: X：OpenClaw (@openclaw) + https://x.com/openclaw/status/2062288421406785710
- **类型**: 🟠 单一来源
- **关键发现**: OpenClaw 2026.6.1 已上线 🦞 🪟 原生 Windows 节点主机 🛠️ 用于自主学习型智能体的技能工坊（Skill Workshop） 📋 工作板（Workboard）编排 🧠 支持 MiniMax M3 Windows 加入集群；https://github.com/openclaw/openclaw/releases/tag/v2026.6.1
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/openclaw/status/2062288421406785710
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — NVIDIA Nemotron 3 Ultra 为长时间运行的智能体带来更快、更高效的推理能力
- **来源**: NVIDIA Technical Blog（开发者技术博客 · RSS） + https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA 发布 Nemotron 3 Ultra 模型，专为长时间运行的 AI 智能体设计；该模型能够在多轮对话中保持上下文、调用工具、调用子智能体，并高效处理复杂工作流；随着多智能体协作导致模型 token 数量快速增长，Nemotron 3 Ultra 通过优化推理流程显著提升速度并降低计算成本，使长期运行的智能体任务更加可行
- **可信度**: 🟢 + 官方博客
- **链接**: https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — GitHub Universe 回归：齐聚智能体时代
- **来源**: GitHub Blog + https://github.blog/news-insights/company-news/github-universe-is-back-all-together-now-in-the-agentic-era
- **类型**: 🏛 官方一手
- **关键发现**: GitHub Universe 2026 将于 10 月 28–29 日重返旧金山 Fort Mason Center，主题聚焦智能体（agentic）时代
- **可信度**: 🟢 + GitHub官方
- **链接**: https://github.blog/news-insights/company-news/github-universe-is-back-all-together-now-in-the-agentic-era
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Google AI 本周产品更新：Nano Banana 2、Co-Scientist、dreamb...
- **来源**: X：Google AI (@GoogleAI) + https://x.com/GoogleAI/status/2062942864288387430
- **类型**: 🟡 权威二手
- **关键发现**: Google AI 本周发布多项更新：Nano Banana 2 及 Pro 正式 GA，可通过 Gemini Enterprise Agent Platform、Gemini API 和 Google AI Studio 获取；Co-Scientist 多智能体系统面向科研自动生成优化新假设；Google Labs 推出 dreambeans，根据用户 Google 应用数据每日生成个性化话题集；Gemma 4 12B 统一无编码器多模态模型可完全离线运行于笔记本
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/GoogleAI/status/2062942864288387430
- **关联**: [[learning/AI工程师/concepts/26_视频生成.md|concept-26-video-understanding]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|concept-33-multimodal-gui]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 用Qwen2.5-3B构建多智能体经济体：工程报告
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim
- **类型**: 🏛 官方一手
- **关键发现**: 开发者用Qwen2.5-3B构建了五人森林生物多智能体经济体，每个智能体独立运行，通过vLLM部署在Modal，以Gradio为交互窗口；3B模型在100%调用中输出有效JSON，但经济判断能力弱；通过设计稀缺性（食物品种限制、易腐坏、冬季燃料危机）和优化提示词（禁止买入自产物品、给出示例）提升决策质量；15轮模拟中，蜜价从10跌至3、柴价从4涨至7、财富基尼系数从0.14扩至0.38
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35-agent-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 五个实验室，五个心智：用小模型构建多模型金融剧情游戏
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim-v2
- **类型**: 🏛 官方一手
- **关键发现**: Thousand Token Wood v2使用四个不同实验室的小模型（gpt-oss-20b、MiniCPM3-4B、Nemotron-Mini-4B及微调Qwen 0.5B）驱动金融模拟游戏的智能体；核心发现是异构服务层摩擦在于vLLM 0.22.1需CUDA工具包，而非模型本身；通过容忍性JSON解析层，添加模型只需一条配置；信息隔离确保内幕标志不在提示词中，扫描测试验证无泄露
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim-v2
- **关联**: [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】Gartner vs Deloitte 预测归因纠正
- **来源**: Gartner 2026 CIO Agenda Preview、Deloitte predictions
- **类型**: 🟢 多源交叉
- **关键发现**: (1) "2026 年底超过 50% 大型企业将部署自主 AI Agent"是 Deloitte 的预测，非 Gartner；(2) Gartner 实际数字是"40% 企业应用将嵌入 AI Agent"，并将多 Agent 系统列为 2026 十大战略技术趋势；(3) 课程原将二者混淆
- **可信度**: 🟢 可查证原始报告
- **链接**: https://www.gartner.com/, https://www.deloitte.com/
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35]] [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36]]
- **结论**: 课程已修正归因：Gartner→Deloitte，并补充了 Gartner 40% 嵌入的独立数据点
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim-v2
- **关联**: [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]]
- **结论**: 教学中用于概念与行业实践连接
