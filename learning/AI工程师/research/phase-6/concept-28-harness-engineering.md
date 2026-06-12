# 概念 28 — Harness Engineering · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29 AI编程Agent]] [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36 AI-Native组织]]

---

## 查询记录

### 2026-06-04 — Mitchell Hashimoto Harness Engineering 方法论
- **来源**: Mitchell Hashimoto（HashiCorp 创始人）2026年2月博文
- **类型**: 🟡 权威个人（知名技术领袖）
- **关键发现**: 核心理念："每当 Agent 犯错，就构建工程化方案确保它不再重蹈覆辙。" 三次跃迁：Prompt Engineering（2023，优化单次输入表达质量）→ Context Engineering（2025，管理每次调用的信息环境）→ Harness Engineering（2026，管理 Agent 作为持续运行系统的全部行为边界）
- **可信度**: 🟡 个人观点但来自行业公认的技术领袖，且已被广泛引用
- **结论**: 三次跃迁的叙事框架可作为概念 28 的讲解主线

### 2026-06-04 — Harness Engineering 核心组件
- **来源**: Mitchell Hashimoto 博文 + Claude Code 源码分析 + 社区共识
- **类型**: 🟢 多源交叉
- **关键发现**: 四大组件——
  - 约束层：规则引擎、输出验证、权限控制（执行前拦住危险操作）
  - 反馈回路：自动检测输出质量→标记错误模式→更新约束规则
  - 工作流控制：多步任务的编排、检查点、回滚机制
  - 持续改进循环：从每次错误中自动提炼规则（如 Hermes Agent 的 SKILL.md 模式）
- **可信度**: 🟢 多源交叉验证
- **结论**: 可直接用于课程讲解

### 2026-06-04 — Vibe Coding → SDD → Harness Engineering 范式链
- **来源**: 社区共识 + Anthropic/OpenAI 实践观察
- **类型**: 🟡 社区提炼的叙事框架
- **关键发现**: Vibe Coding（2024-25，自然语言→AI生成代码，零门槛但架构腐化快）→ SDD（2025-26，规格是第一公民，解决"让AI写对代码"）→ Harness Engineering（SDD基础上加运行时约束/验证/纠错/自治分级，解决"让AI持续写对代码"）
- **可信度**: 🟡 分析框架，非官方定义
- **结论**: 可作为讲解的叙事弧线，标注为"行业分析"

### 2026-06-04 — Gartner L1-L4 Agent 自治分级
- **来源**: Gartner 2026
- **类型**: 🟡 权威分析机构
- **关键发现**: L1 观察者（只读/总结）→ L2 建议者（生成方案/起草）→ L3 审批执行者（能执行但每步需确认）→ L4 自主执行者（限定边界内独立完成）。每级有对应的治理要点（数据隔离/审计/审批流/熔断/回滚）
- **可信度**: 🟡 Gartner 分析报告，非学术论文
- **结论**: HITL 不是安全补丁，是架构基础组件。五眼联盟 2026 年联合发布全球首个 AI Agent 安全部署指南，将 HITL 定为核心原则

### 2026-06-04 — Claude Code 源码分析：核心循环 + 基础设施模式
- **来源**: 社区源码分析（buildingbetter.tech），51.2 万行 TypeScript 源码
- **类型**: 🟡 社区分析
- **关键发现**: 核心 while-loop（调模型→跑工具→结果喂回→再调模型）不到 100 行。50 万行代码 95% 在循环之外：五层上下文压缩管线、七模式权限系统、Append-only 会话存储。任何生产级 Agent 系统都需要这个比例——核心逻辑极简，基础设施极厚
- **可信度**: 🟡 社区分析，源码可验证
- **链接**: https://buildingbetter.tech/p/i-read-the-claude-code-source-code
- **结论**: "100 行循环 + 50 万行基础设施"是极佳的故事锚点

### 2026-06-04 — HuggingFace Agent 术语辨析：Harness vs Scaffold
- **来源**: Hugging Face Blog
- **类型**: 🟡 权威二手（技术社区权威）
- **关键发现**: 清晰定义三层关系——Model（LLM 本身，无记忆无循环）、Scaffolding（行为定义层，系统提示、工具描述）、Harness（执行层，调用模型、处理工具调用、控制循环）。同一模型搭配不同 Harness 可产出截然不同的 Agent 行为。以 Claude Code、Codex 为例说明
- **可信度**: 🟡 Hugging Face 博客，技术术语标准化努力
- **链接**: https://huggingface.co/blog/agent-glossary
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29]]
- **结论**: 术语标准化的关键文献——教学时用来建立 Scaffolding vs Harness 的分层心智模型

### 2026-06-04 — Anthropic Agent SDK：用代码构建自己的 Harness
- **来源**: OpenRouter Announcements（引述 Anthropic 发布）
- **类型**: 🏛 官方一手（Anthropic 产品发布）
- **关键发现**: 通过 `create-agent-tui` 和 `create-headless-agent` 两个 skill，几分钟内搭建个性化编码 Agent。TUI 模式提供终端交互界面，Headless 模式便于集成到 CI/CD 流水线。降低构建自定义 Harness 的门槛
- **可信度**: 🟢 官方 SDK 发布
- **链接**: https://openrouter.ai/announcements/create-agent-harness-with-agent-sdk
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29]]
- **结论**: Harness 从概念到可编程组件的标志——SDK 化意味着 Harness 设计进入工程化阶段

### 2026-06-04 — NousResearch 发布 Hermes Agent 桌面应用公测版
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2062042813852995899
- **类型**: 🟠 单一来源
- **关键发现**: 官方 Hermes Agent 桌面应用现已推出！
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/SiliconFlowAI/status/2062042813852995899
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — OpenShell v0.0.55 发布：新增 Vertex AI 推理支持
- **来源**: X：NVIDIA AI (@NVIDIAAI) + https://x.com/NVIDIAAI/status/2062210034109677665
- **类型**: 🟡 权威二手
- **关键发现**: OpenShell v0.0.55 🧩 Google Vertex AI 推理提供者 🔒 基于配置文件的策略可见性 🐳 网关中更好的 Podman 检测 🖥️ 恢复 GPU procfs 基准行为 🔧 CI 与文档修复 运行智能体对接 Vertex ；https://github.com/NVIDIA/OpenShell/releases/tag/v0.0.55
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/NVIDIAAI/status/2062210034109677665
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|concept-17-agent-safety]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — OpenClaw 2026.6.1发布：新增Windows节点与技能工坊
- **来源**: X：OpenClaw (@openclaw) + https://x.com/openclaw/status/2062288421406785710
- **类型**: 🟠 单一来源
- **关键发现**: OpenClaw 2026.6.1 已上线 🦞 🪟 原生 Windows 节点主机 🛠️ 用于自主学习型智能体的技能工坊（Skill Workshop） 📋 工作板（Workboard）编排 🧠 支持 MiniMax M3 Windows 加入集群；https://github.com/openclaw/openclaw/releases/tag/v2026.6.1
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/openclaw/status/2062288421406785710
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 智能体工程实战窍门全录
- **来源**: X：邵猛 (@shao__meng) + https://x.com/shao__meng/status/2061974983094755575
- **类型**: 🟠 单一来源
- **关键发现**: 该内容源自@mvanhorn的分享，介绍了“智能体工程”如何重塑软件开发；其核心是从“人主导编码”转向“人主导方向、智能体执行”，中心从IDE变为终端与计划文件；方法论遵循Research → Plan → Work循环，核心是让plan.md约束智能体行为；分享者总结了22条实战技巧，涵盖规划、并行执行、输入方式、远程控制等方面，并列出了完整的工具栈
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/shao__meng/status/2061974983094755575
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Meet OpenJarvis：一个本地优先的设备端个人AI智能体框架，支持工具、记忆与学习
- **来源**: MarkTechPost（RSS） + https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **类型**: 🟠 单一来源
- **关键发现**: Stanford 研究人员发布 OpenJarvis，一个完全在设备端运行推理、智能体、记忆与学习的开源框架；它将个人 AI 系统分解为五个可组合原语：Intelligence、Engine、Agents、Tools & Memory 和 Learning；该框架与最佳云端模型的性能差距在 3.2 points 以内，边际 API 成本降低约 800 倍
- **可信度**: 🟠 + AI资讯聚合
- **链接**: https://www.marktechpost.com/2026/06/03/meet-openjarvis-a-local-first-framework-for-on-device-personal-ai-agents-with-tools-memory-and-learning
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Google Colab CLI 发布
- **来源**: Google Developers Blog（RSS） + https://developers.googleblog.com/introducing-the-google-colab-cli
- **类型**: 🏛 官方一手
- **关键发现**: Google 推出 Colab 命令行界面（CLI），允许开发者和 AI 智能体将本地终端连接到远程 Colab 运行时，实现无摩擦执行；该轻量级 CLI 支持请求高性能 GPU、远程运行本地 Python 脚本，并检索工件日志或模型（如微调后的 Gemma 3 适配器）；工具可直接集成到标准终端环境，可被 Antigravity、Claude Code 等 AI 智能体调用以管理复杂机器学习流水线
- **可信度**: 🟢 + 官方博客
- **链接**: https://developers.googleblog.com/introducing-the-google-colab-cli
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接
