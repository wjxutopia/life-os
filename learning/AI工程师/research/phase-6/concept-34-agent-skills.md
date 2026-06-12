# 概念 34 — Agent Skills 编写与管理 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29 AI编程Agent]] [[learning/AI工程师/concepts/20_训练流水线.md|concept-20 训练流水线/端云协同]]

---

## 查询记录

### 2026-06-04 — SKILL.md 跨平台标准现状
- **来源**: 社区实践观察（Claude Code/Codex CLI/Cursor/OpenCode/OpenClaw 均支持 SKILL.md）；AI HOT 2026-06-03 条目
- **类型**: 🟢 多源交叉
- **关键发现**: SKILL.md 正在成为跨 Claude Code / Codex CLI / Cursor / OpenCode / OpenClaw 的通用 Agent 扩展标准。Skills 的四个核心组成：触发条件（什么时候加载）、工作流（遇到这类问题怎么做）、领域知识（术语/约束/陷阱）、输出格式（面向用户的最终呈现）
- **可信度**: 🟢 多源交叉验证
- **结论**: 可作为课程中的事实陈述。Skills 与 Tools 的本质区别：Tool 管"能做什么"（无状态原子操作），Skill 管"怎么做好"（有状态多步流程+领域经验+输出标准）

### 2026-06-04 — 商汤 SenseNova-Skills 开源
- **来源**: AI HOT 2026-06-02，X：商汤 SenseTime
- **类型**: 🏛 官方一手
- **关键发现**: 四大办公能力套件——图像信息图生成（可镜像参考风格）、数据分析（多表解析/清洗/可视化）、PPT创建（生成大纲+智能排版、输出可编辑文件）、深度研究（跨学术/技术/社交多源搜索并生成报告）。完全开源，兼容任何技能兼容智能体（OpenClaw/HermesAgent）
- **可信度**: 🟢 官方开源
- **链接**: https://x.com/SenseTime_AI/status/2061822148076093625
- **结论**: 可作为"Skills 生态现状"的教学案例

### 2026-06-04 — Google DeepMind Science Skills 开源
- **来源**: AI HOT 2026-06-02，X：Google AI for Developers
- **类型**: 🏛 官方一手
- **关键发现**: 专为科学发现构建的自主智能体工具包。设计目标：科学基础 + 更高 token 效率。已开源至 GitHub
- **可信度**: 🟢 官方开源
- **链接**: https://github.com/google-deepmind/science-skills
- **结论**: 可作为"不同领域的 Skills 有不同设计目标"的案例

### 2026-06-04 — NVIDIA Agent Skills for Jetson
- **来源**: AI HOT 2026-06-02，NVIDIA Developer Blog
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA JetPack 7.2 支持一键部署开源 NemoClaw 堆栈（为 OpenClaw 添加隐私与安全控制），同时引入 agent skills for Jetson，针对边缘设备优化
- **可信度**: 🟢 官方发布
- **结论**: Skills 生态已从云端延伸到边缘设备

### 2026-06-04 — 书籍→Skill 管线（《非暴力沟通》案例）
- **来源**: AI HOT 2026-06-01，X：阿易 AI Notes
- **类型**: 🟡 社区实践
- **关键发现**: 用 Claude Opus 4.8 将一本书提炼为可调用 AI Skill。六步流程：文本准备→全局结构分析→五类提炼（框架/原则/技法/反模式/作者声音）→技能生成→自检。耗时约45分钟，消耗约30万 token，成本不到20元人民币。保留原书框架命名（如OFNR四要素、长颈鹿语言），触发词优化为日常表达
- **可信度**: 🟡 个人实践分享，未经独立验证
- **链接**: https://x.com/AYi_AInotes/status/2061419197154857286
- **结论**: 可作为"Skills 的成本和效率"参考数字。教学中标注为"社区案例"

### 2026-06-04 — Skill Distillation（技能提炼）概念
- **来源**: AI HOT 2026-05-29，Tomer Tunguz 博客（VC 分析）
- **类型**: 🟡 权威二手（知名 VC 分析师）
- **关键发现**: 不同于知识蒸馏（压缩模型权重）或 RAG（检索事实），技能提炼是第三种知识转移——前沿大模型（Opus 4.7/GPT-5.1/Gemini 3 Pro）撰写标准化 SKILL.md 流程文件，本地小模型（Qwen 35B/Gemma 26B）直接执行。形成"前沿模型做教师、小模型做执行者"的循环
- **可信度**: 🟡 概念提出者是有信誉的分析师，但概念本身仍在早期
- **链接**: https://www.tomtunguz.com/the-pi-agent-skill-distillation
- **结论**: 与课程的"端云协同"（概念20）直接关联——Skills 是端云协同的具象化：云侧大模型设计流程（写 Skill），端侧小模型执行流程（跑 Skill）

### 2026-05-28 — Claude Code v2.1.152 Skills 基础设施演进
- **来源**: Claude Code GitHub Releases
- **类型**: 🏛 官方一手
- **关键发现**: Skills 可通过 frontmatter 的 `disallowed-tools` 声明禁止使用的工具——Skills 不仅定义"能做什么"，也定义"不能用什么"，是一种安全边界机制。新增 `/reload-skills` 命令，不重启会话即可重新扫描技能目录，Skills 开发迭代循环缩短。`SessionStart` 钩子可返回 `reloadSkills` 指令，启动时自动刷新技能。`/code-review --fix` 直接将审查建议应用到工作目录——Skills 从"建议提供者"走向"自主执行者"
- **可信度**: 🟢 官方发布
- **链接**: https://github.com/anthropics/claude-code/releases/tag/v2.1.152
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28 Harness Engineering]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]]
- **结论**: 辅助案例——展示 Skills 需要 harness 层的三个系统支持：安全边界（disallowed-tools）、热更新（reload）、自主执行（--fix）。教学中用来说明 Skills 不只是一堆 Markdown 文件，基础设施决定了 Skills 的能力上限

### 2026-05-13 — Claude 法律行业 Skills + MCP 连接器落地
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: Anthropic 为法律行业发布 20+ MCP 连接器及 12 个专用插件，将 Claude 深度集成至合同管理、文档处理等法律核心软件栈。Claude 可直接在 Microsoft Word、Outlook 中工作，具备起草、修订、条款比对等可复用技能。垂直行业的 Skills 落地模式清晰呈现：MCP 连接器打通数据系统 + 领域专用 Skills 封装工作流。同时与多个司法公益组织合作扩大法律服务可及性
- **可信度**: 🟢 官方发布
- **链接**: https://claude.com/blog/claude-for-the-legal-industry
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29 AI编程Agent]] [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35 Agent经济性]]
- **结论**: 核心论据——Skills 在垂直行业的落地验证了"MCP + Skills"的组合模式可跨行业复用。教学中用来说明 Skills 从通用编程工具向行业解决方案的扩展路径

### 2026-05-09 — Perplexity 发布 Agent Skills 设计方法论官方指南
- **来源**: Perplexity Research Blog
- **类型**: 🏛 官方一手
- **关键发现**: Perplexity 公开其构建 Agent Skills 的内部手册，覆盖完整生命周期：设计（如何确定一个 Skill 的边界）、迭代优化（如何根据使用数据改进）、长期维护（如何防止 Skills 腐化）。核心观点：开发者需要"全新的思维方式"来构建 Skills——不是写 API 文档，是设计 Agent 的行为模式。该指南托管于 Perplexity 研究子域名，是继 Anthropic 生态之后第二家发布官方 Skills 设计方法论的主流 AI 公司
- **可信度**: 🟢 官方发布
- **链接**: https://research.perplexity.ai/articles/designing-refining-and-maintaining-agent-skills-at-perplexity
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28 Harness Engineering]]
- **结论**: 核心论据——可与 Anthropic 的 Skills 设计哲学（如 CLAUDE.md / hooks / subagents）对比教学，展示不同公司的 Skills 设计方法论异同

### 2026-06-04 — OpenClaw 2026.6.1发布：新增Windows节点与技能工坊
- **来源**: X：OpenClaw (@openclaw) + https://x.com/openclaw/status/2062288421406785710
- **类型**: 🟠 单一来源
- **关键发现**: OpenClaw 2026.6.1 已上线 🦞 🪟 原生 Windows 节点主机 🛠️ 用于自主学习型智能体的技能工坊（Skill Workshop） 📋 工作板（Workboard）编排 🧠 支持 MiniMax M3 Windows 加入集群；https://github.com/openclaw/openclaw/releases/tag/v2026.6.1
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/openclaw/status/2062288421406785710
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 智能体工程实战窍门全录
- **来源**: X：邵猛 (@shao__meng) + https://x.com/shao__meng/status/2061974983094755575
- **类型**: 🟠 单一来源
- **关键发现**: 该内容源自@mvanhorn的分享，介绍了“智能体工程”如何重塑软件开发；其核心是从“人主导编码”转向“人主导方向、智能体执行”，中心从IDE变为终端与计划文件；方法论遵循Research → Plan → Work循环，核心是让plan.md约束智能体行为；分享者总结了22条实战技巧，涵盖规划、并行执行、输入方式、远程控制等方面，并列出了完整的工具栈
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/shao__meng/status/2061974983094755575
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Anthropic 用 Claude 赋能自助数据分析
- **来源**: Claude：Blog（网页） + https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **类型**: 🟠 单一来源
- **关键发现**: Anthropic 使用 Claude 自动化了 95% 的业务分析查询，整体准确率约 95%；其关键在于构建智能体分析栈（agentic analytics stack），通过数据基础层、维护验证流程和技能（skills）分别解决概念-实体歧义、数据过时和检索失败三大错误来源；相比编码场景，数据分析的难点在于将用户问题映射到正确的数据实体，而执行 SQL 反而是简单的；Anthropic 的数据科学团队因此得以专注于因果建模、预测和机器学习等战略工作
- **可信度**: 🟠 + 社媒/X
- **链接**: https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **关联**: [[learning/AI工程师/concepts/16_RAG.md|concept-16-rag]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Karpathy 的 llm-wiki 项目获超五千星
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2062054848762450324
- **类型**: 🟠 单一来源
- **关键发现**: @karpathy 的 llm-wiki 在几周内获得了 5,000+ 颗星；其理念是：停止在每个会话中重新发现知识；让一个大语言模型构建并维护一个维基，每次使用时它都会变得更智能；以下是如何使用 @opencode + @justsisyphus OMO + SiliconFlow 构建你自己的版本 🧵
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/SiliconFlowAI/status/2062054848762450324
- **关联**: [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Meet OpenJarvis：一个本地优先的设备端个人AI智能体框架，支持工具、记忆与学习
- **来源**: MarkTechPost（RSS） + https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **类型**: 🟠 单一来源
- **关键发现**: Stanford 研究人员发布 OpenJarvis，一个完全在设备端运行推理、智能体、记忆与学习的开源框架；它将个人 AI 系统分解为五个可组合原语：Intelligence、Engine、Agents、Tools & Memory 和 Learning；该框架与最佳云端模型的性能差距在 3.2 points 以内，边际 API 成本降低约 800 倍
- **可信度**: 🟠 + AI资讯聚合
- **链接**: https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 375个公众号RSS源优化Agent输入
- **来源**: X：洪明 (@hongming731) + https://x.com/hongming731/status/2062764845494317493
- **类型**: 🟠 单一来源
- **关键发现**: 你的 Agent 还在全网垃圾里捞内容？不如先喂它 375 个高质量微信公众号 RSS 源
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/hongming731/status/2062764845494317493
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — GitHub 开源 Spec Kit 工具包，用产品规范引导 AI 编码
- **来源**: X：Rohan Paul (@rohanpaul_ai) + https://x.com/rohanpaul_ai/status/2063246343842501091
- **类型**: 🟠 单一来源
- **关键发现**: GitHub 发布开源工具包 Spec Kit，旨在解决 "vibe coding" 的最大弱点——AI 常在规则未明确时就开始编码；它把流程从 "让 AI 直接构建" 改为 "先写产品规范，再让 AI 根据规范实现"；当前 AI 编码模式常因松散提示直接跳入代码，导致需求薄弱、边界遗漏和反复返工；Spec Kit 推动反向流程：先定义产品功能，再澄清差距、制订技术计划、分解任务，最后让 agent 执行
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/rohanpaul_ai/status/2063246343842501091
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接
