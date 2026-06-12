# 概念15 -- Context 工程: 上下文预算管理 + Lost in the Middle · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/14_Prompt工程.md|概念14]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28]]

---

## 查询记录

### 2026-05-08 -- Amp Neo CLI: 自动上下文压缩，淘汰手动管理
- **来源**: X：邵猛 (@shao__meng) + https://x.com/shao__meng/status/2052212574306095337
- **类型**: 🟠 单一来源（产品发布）
- **关键发现**: (1) Amp Neo 引入自动上下文压缩——不再需要开发者手动管理上下文；(2) 长链路 Agent 方向——减少人工介入、支持随处运行与触发；(3) 权限模型彻底反转——默认允许所有操作，安全控制移交插件系统
- **可信度**: 🟠 产品发布，未独立评估
- **链接**: https://x.com/shao__meng/status/2052212574306095337
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|概念28]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29]]
- **结论**: 教学中用 Amp Neo 讲"上下文压缩为什么是工程问题"——Agent 多轮循环中上下文持续膨胀，不压缩就会 OOM 或超出窗口限制。自动上下文压缩是 Context 工程的核心技术之一

### 2026-05-20 -- Forge: 高效上下文管理将 8B 模型任务完成率从 53% 推到 99%
- **来源**: Hacker News：AI 热帖 + https://github.com/antoinezambelli/forge
- **类型**: 🟠 单一来源（开源项目）
- **关键发现**: (1) Forge 通过错误解析、重试提示、步骤强制和高效上下文管理，将 8B 模型在复杂多步 Agent 任务中的表现从 53% 提升至 99%；(2) 核心配置（Ministral-3 8B）在 26 项自建评估中综合得分 86.5%；(3) 三种集成方式：全托管工作流运行器、共享调度器、防护中间件
- **可信度**: 🟠 开源项目，未独立验证
- **链接**: https://github.com/antoinezambelli/forge
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|概念18]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]
- **结论**: 教学中用 Forge 讲"上下文管理不是锦上添花"——同样的 8B 模型，上下文管理好就是 99% 成功率，不好就是 53%。这是 Context 工程价值的最直观量化证据

---

### 2026-06-04 — 智能体工程实战窍门全录
- **来源**: X：邵猛 (@shao__meng) + https://x.com/shao__meng/status/2061974983094755575
- **类型**: 🟠 单一来源
- **关键发现**: 该内容源自@mvanhorn的分享，介绍了“智能体工程”如何重塑软件开发；其核心是从“人主导编码”转向“人主导方向、智能体执行”，中心从IDE变为终端与计划文件；方法论遵循Research → Plan → Work循环，核心是让plan.md约束智能体行为；分享者总结了22条实战技巧，涵盖规划、并行执行、输入方式、远程控制等方面，并列出了完整的工具栈
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/shao__meng/status/2061974983094755575
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Gemini macOS 双击 Command 附加活动窗口
- **来源**: X：Gemini (@GeminiApp) + https://x.com/GeminiApp/status/2062652523945836770
- **类型**: 🟠 单一来源
- **关键发现**: 使用适用于 macOS 的 Gemini 应用，获取针对屏幕内容的定制帮助；💻 只需同时按下两个 Command ⌘ 键，即可将当前活动窗口无缝附加到聊天中，无需手动截图或切换标签页
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/GeminiApp/status/2062652523945836770
- **关联**: [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|concept-33-multimodal-gui]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 375个公众号RSS源优化Agent输入
- **来源**: X：洪明 (@hongming731) + https://x.com/hongming731/status/2062764845494317493
- **类型**: 🟠 单一来源
- **关键发现**: 你的 Agent 还在全网垃圾里捞内容？不如先喂它 375 个高质量微信公众号 RSS 源
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/hongming731/status/2062764845494317493
- **关联**: [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — GitHub 开源 Spec Kit 工具包，用产品规范引导 AI 编码
- **来源**: X：Rohan Paul (@rohanpaul_ai) + https://x.com/rohanpaul_ai/status/2063246343842501091
- **类型**: 🟠 单一来源
- **关键发现**: - **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】Context Engineering 术语起源纠正
- **来源**: Riley Goodside (Twitter)、dev.to、the-decoder.com、Anthropic Blog
- **类型**: 🟢 多源可追溯
- **关键发现**: (1) 术语最早由提示工程师 Riley Goodside 2023 年初首次使用；(2) 2025.06 被 Shopify CEO Tobi Lutke 和 Andrej Karpathy 推广，Karpathy 定义："Context engineering is the art and science of managing what an LLM sees"；(3) 2025.09 Anthropic 系统化为工程方法论
- **可信度**: 🟢 可追溯至原始推文和博客
- **链接**: https://dev.to/, https://the-decoder.com/
- **关联**: [[learning/AI工程师/concepts/14_Prompt工程.md|concept-14]]
- **结论**: 课程原写"2024 年 Anthropic 研究者开始用"，已修正为 Goodside 2023→Lutke/Karpathy 2025.06→Anthropic 2025.09 完整链条
