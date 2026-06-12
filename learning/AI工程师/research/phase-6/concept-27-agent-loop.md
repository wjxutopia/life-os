# 概念27 -- AI Agent 基础循环: Agent = Model + Scaffolding + Harness · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/14_Prompt工程.md|概念14]] [[learning/AI工程师/concepts/15_Context工程.md|概念15]] [[learning/AI工程师/concepts/18_Function calling.md|概念18]] [[learning/AI工程师/concepts/19_MCP协议.md|概念19]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29]] [[learning/AI工程师/concepts/30_多Agent协作.md|概念30]]

---

## 查询记录

### 2026-05-26 -- HuggingFace: Harness、Scaffold 与 AI Agent 术语辨析
- **来源**: Hugging Face：Blog + https://huggingface.co/blog/agent-glossary
- **类型**: 🟡 权威二手（HuggingFace 官方博客）
- **关键发现**: (1) 核心定义——Model（无记忆、无循环的 LLM）+ Scaffolding（行为定义层：系统提示、工具描述）+ Harness（执行层：调用循环、工具执行、停止条件）；(2) 同一模型搭配不同 Harness 会产生迥异体验——以 Claude Code 和 Codex 为例；(3) Agent = Model + Harness 是常见简化，但设计和调试时必须拆开
- **可信度**: 🟡 HuggingFace 官方博客，定义清晰
- **链接**: https://huggingface.co/blog/agent-glossary
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29]]
- **结论**: 这是概念 27 的最佳教学入口——HuggingFace 官方把 Model/Scaffolding/Harness 三个概念讲清楚了。教学中直接用这篇文章的结构：先给简化定义（Agent = Model + Harness），再展开三层分解

### 2026-06-02 -- 美团 AI Agent"小美"与腾讯元宝深度合作: To A 时代来临
- **来源**: IT之家 + https://www.ithome.com/0/958/410.htm
- **类型**: 🟡 权威二手（科技媒体）
- **关键发现**: (1) 王兴在财报电话会提出"面向智能体的服务（To A）正变得日益重要"；(2) 用户在腾讯元宝中提交需求，无缝连接至美团外卖点餐、配送生态；(3) AI 助手"小团"已置于 App 核心位置——Agent 成为用户入口
- **可信度**: 🟡 科技媒体，引用财报电话会内容
- **链接**: https://www.ithome.com/0/958/410.htm
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35]]
- **结论**: 教学中用美团案例讲"Agent 不只是技术概念，是商业入口"——当 Agent 开始替用户做决策（点餐、购物），用户从"自己操作 App"变成"告诉 Agent 要什么"。这是 Agent 循环在产品层的体现

### 2026-05-10 -- Google Fitbit Air Health API: 为 AI Agent 提供真实健康数据源
- **来源**: X：Berry Xia (@berryxia) + https://x.com/berryxia/status/2053256690498433146
- **类型**: 🏛 官方一手
- **关键发现**: (1) 31 种健康数据点（运动/睡眠/心率/血氧）+ Webhooks 实时推送 + 精细化读写权限；(2) 开发者可基于个人真实健康数据构建 AI Agent、MCP Server、CLI 或实时监控系统；(3) 已发布首次调用入门指南
- **可信度**: 🟢 Google 官方 API 发布
- **链接**: https://x.com/berryxia/status/2053256690498433146
- **关联**: [[learning/AI工程师/concepts/19_MCP协议.md|概念19]] [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35]]
- **结论**: 教学中用 Fitbit API 讲"Agent 需要数据源"——Agent 循环 = 感知（获取健康数据）+ 思考（分析趋势）+ 行动（发送提醒/调整计划）。API 是 Agent 感知外部世界的"感官"

---

### 2026-06-04 — NousResearch 发布 Hermes Agent 桌面应用公测版
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2062042813852995899
- **类型**: 🟠 单一来源
- **关键发现**: 官方 Hermes Agent 桌面应用现已推出！
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/SiliconFlowAI/status/2062042813852995899
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — xAI Grok语音模型上线Vapi平台
- **来源**: X：xAI (@xai) + https://x.com/xai/status/2062209374039499178
- **类型**: 🟡 权威二手
- **关键发现**: 试试 @Vapi_AI 上最自然的TTS和性价比最高的STT API；来自 @xai 的Grok STT和Grok TTS现已在企业语音AI平台Vapi上线；基于Vapi构建自定义语音智能体，可让它们用客户的语言交流、在受监管的工作流中捕捉重要细节，并在每次通话中明显更具人性化
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/xai/status/2062209374039499178
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — NVIDIA Research 在 CVPR 2026 发表三篇论文：规模化训练实现抓取、自动驾驶与...
- **来源**: NVIDIA AI Blog + https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA Research 在 CVPR 2026 上发表三篇论文，展示规模化训练带来的泛化能力；GraspGen-X 是首个零样本抓取基础模型，基于 20 亿次模拟抓取训练，可为任意末端执行器生成抓取姿态；LCDrive 用紧凑潜在表示替代文本推理，让自动驾驶在嵌入式硬件上更快推理；NitroGen 基于 Isaac GR00T 架构，在大量虚拟环境中训练具身智能体
- **可信度**: 🟢 + 官方博客
- **链接**: https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training
- **关联**: [[learning/AI工程师/concepts/04_神经网络直觉.md|concept-04-neural-networks]] [[learning/AI工程师/concepts/20_训练流水线.md|concept-20-training-pipeline]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 智能体工程实战窍门全录
- **来源**: X：邵猛 (@shao__meng) + https://x.com/shao__meng/status/2061974983094755575
- **类型**: 🟠 单一来源
- **关键发现**: 该内容源自@mvanhorn的分享，介绍了“智能体工程”如何重塑软件开发；其核心是从“人主导编码”转向“人主导方向、智能体执行”，中心从IDE变为终端与计划文件；方法论遵循Research → Plan → Work循环，核心是让plan.md约束智能体行为；分享者总结了22条实战技巧，涵盖规划、并行执行、输入方式、远程控制等方面，并列出了完整的工具栈
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/shao__meng/status/2061974983094755575
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Anthropic 用 Claude 赋能自助数据分析
- **来源**: Claude：Blog（网页） + https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **类型**: 🟠 单一来源
- **关键发现**: Anthropic 使用 Claude 自动化了 95% 的业务分析查询，整体准确率约 95%；其关键在于构建智能体分析栈（agentic analytics stack），通过数据基础层、维护验证流程和技能（skills）分别解决概念-实体歧义、数据过时和检索失败三大错误来源；相比编码场景，数据分析的难点在于将用户问题映射到正确的数据实体，而执行 SQL 反而是简单的；Anthropic 的数据科学团队因此得以专注于因果建模、预测和机器学习等战略工作
- **可信度**: 🟠 + 社媒/X
- **链接**: https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **关联**: [[learning/AI工程师/concepts/16_RAG.md|concept-16-rag]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]] [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — NVIDIA Nemotron 3 Ultra 为长时间运行的智能体带来更快、更高效的推理能力
- **来源**: NVIDIA Technical Blog（开发者技术博客 · RSS） + https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA 发布 Nemotron 3 Ultra 模型，专为长时间运行的 AI 智能体设计；该模型能够在多轮对话中保持上下文、调用工具、调用子智能体，并高效处理复杂工作流；随着多智能体协作导致模型 token 数量快速增长，Nemotron 3 Ultra 通过优化推理流程显著提升速度并降低计算成本，使长期运行的智能体任务更加可行
- **可信度**: 🟢 + 官方博客
- **链接**: https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]] [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Meet OpenJarvis：一个本地优先的设备端个人AI智能体框架，支持工具、记忆与学习
- **来源**: MarkTechPost（RSS） + https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **类型**: 🟠 单一来源
- **关键发现**: Stanford 研究人员发布 OpenJarvis，一个完全在设备端运行推理、智能体、记忆与学习的开源框架；它将个人 AI 系统分解为五个可组合原语：Intelligence、Engine、Agents、Tools & Memory 和 Learning；该框架与最佳云端模型的性能差距在 3.2 points 以内，边际 API 成本降低约 800 倍
- **可信度**: 🟠 + AI资讯聚合
- **链接**: https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — OpenRouter 翻遍 11 款 LLM 找最快的决策模型：Claude vs. Grok 领衔
- **来源**: OpenRouter：Announcements（RSS） + https://openrouter.ai/announcements/royale-last-agent-standing
- **类型**: 🟠 单一来源
- **关键发现**: OpenRouter 用总价 482 美元的推理花费，让 11 款大语言模型在 30 轮实时决策的“大逃杀”挑战中正面竞争；实验结果表明，传统的静态 benchmark 排名无法反映模型在需要即时反应的智能体任务（如自主控制机器人）中的真实表现，Claude 和 Grok 系列模型在决策速度与任务成功率上表现突出，而多项高分模型的实时调度能力未达预期
- **可信度**: 🟠 + 社媒/X
- **链接**: https://openrouter.ai/announcements/royale-last-agent-standing
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 智能体协作应如同事般对话和手势
- **来源**: X：Michael Truell (@mntruell) + https://x.com/mntruell/status/2062955210897801520
- **类型**: 🟠 单一来源
- **关键发现**: 与 AI 智能体协作应感觉像与同事协作一样；你应能“与它们交谈”——不仅通过文本聊天，还能一起对着屏幕做手势、实时对话等
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/mntruell/status/2062955210897801520
- **关联**: [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|concept-33-multimodal-gui]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Arena 发布真实世界 AI 智能体排行榜 Agent Arena
- **来源**: X：Rohan Paul (@rohanpaul_ai) + https://x.com/rohanpaul_ai/status/2063018358795300982
- **类型**: 🟠 单一来源
- **关键发现**: Arena 推出基于真实用户任务的智能体排行榜，评估模型在代码编写、应用构建、文档分析等工作中的表现，而非孤立基准；排行榜基于30万+任务、200万+工具调用和4000万行代码，综合任务成功、纠正遵从性、错误恢复、用户表扬与抱怨、工具幻觉等信号；前三名：GPT-5.5 High（+10.7%）、Claude Opus 4.7 Thinking（+9.5%）、GPT-5.4 High（+8.9%）
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/rohanpaul_ai/status/2063018358795300982
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 腾讯混元联合人大开源PlanningBench评估框架
- **来源**: X：腾讯混元 (@TencentHunyuan) + https://x.com/TencentHunyuan/status/2062803141314437391
- **类型**: 🟠 单一来源
- **关键发现**: 腾讯混元（Tencent Hunyuan）与中国人民大学高瓴人工智能学院合作，开源PlanningBench——一个可扩展、可验证的LLM规划能力评估与训练框架；该框架包含30+真实世界规划任务，支持自动验证和训练；PlanningBench旨在推动LLM从“说”到“做”的规划能力发展；资源已发布于arXiv、GitHub及HuggingFace
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/TencentHunyuan/status/2062803141314437391
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — Persona Atlas：Hugging Face 上的开源人物思维映射工具
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/persona-atlas
- **类型**: 🏛 官方一手
- **关键发现**: Persona Atlas 是一个运行在 Hugging Face Inference Providers 上的开源项目；它通过工具调用代理执行真实网络搜索，生成公众人物的资料、事实清单和风格假设，然后让该人物回答十个关于身份、伦理等开放式问题；每个回答被转化为嵌入向量，从而在向量空间中对不同人物进行距离比较，并基于十个特质锚点绘制热力图；前端采用 Gradio，提供研究、比较和检查代理完整追溯三个标签页，预设多个人物角色，无需 token 即可直接体验
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/persona-atlas
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13-embedding-retrieval]] [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]]
- **结论**: 教学中用于概念与行业实践连接
