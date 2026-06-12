# 概念 36 — AI-Native 工程组织与流程 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28 Harness Engineering]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29 AI编程Agent]] [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35 Agent经济性]]

---

## 查询记录

### 2026-06-04 — Claude Code 团队 "Running an AI-native engineering org"
- **来源**: AI HOT 2026-06-02，Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: Code w/ Claude SF 2026 活动上，Claude Code 工程团队分享将 Agent 编程设为默认后的组织变革：
  - 规划转向 JIT 模式，强调快速原型与反馈
  - 上下文收集变为"先问 Claude"——遇到任何技术问题先让 Claude 回答，再决定是否需要人工讨论
  - 代码审查角色分化：Claude 处理风格一致性、测试覆盖、常见反模式（体力型审查），人工审查聚焦法律合规、安全风险、架构一致性（判断型审查）
  - 工程瓶颈从"编写代码"转向"验证和审查跟不上代码生成速度"
- **可信度**: 🟢 官方一手
- **链接**: https://claude.com/blog/running-an-ai-native-engineering-org
- **结论**: 这是唯一的官方一手 AI-Native 组织实践文献，可作为概念 36 核心信源

### 2026-06-04 — 智能体工程 22 条实战技巧
- **来源**: AI HOT 2026-06-03，X：邵猛 转发 @mvanhorn
- **类型**: 🟡 社区实践分享
- **关键发现**: 核心方法论：Research → Plan → Work 循环，核心是让 plan.md 约束 Agent 行为。关键技巧包括：先用最强模型分别在 Codex/Claude Code/Cursor 的 Plan 模式下生成方案→选最优→合并其他版本优点；复杂计划拆为多个 Phases 并明确验证标准；执行时按 Phases 推进，人工审核纠偏；避免让多个 Agent 交叉 Review（会导致代码越改越多）
- **可信度**: 🟡 个人实践经验，非官方
- **链接**: https://x.com/shao__meng/status/2061974983094755575
- **结论**: 可作为"plan.md 约束模式"的实操案例，标注为社区最佳实践

### 2026-06-04 — Anthropic 自助数据分析 Agentic Analytics Stack
- **来源**: AI HOT 2026-06-03，Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: Anthropic 使用 Claude 自动化了 95% 的业务分析查询，整体准确率约 95%。关键架构：数据基础层 + 维护验证流程 + Skills 分别解决概念-实体歧义、数据过时、检索失败三大错误来源。数据分析的难点在于将用户问题映射到正确的数据实体，而执行 SQL 反而是简单的
- **可信度**: 🟢 官方一手
- **链接**: https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **结论**: 可作为"AI-Native 工程组织不只是编程，也改变数据分析等岗位"的扩展案例

### 2026-06-04 — Meta 面向 WhatsApp Business 的 AI 智能体现已全球上线
- **来源**: TechCrunch：AI（RSS） + https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally
- **类型**: 🟡 权威二手
- **关键发现**: Meta 为 WhatsApp Business 打造的 AI 智能体面向全球商家开放，将按照模型 token 使用量向企业收费
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35-agent-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 黄仁勋与纳德拉共议智能体AI时代
- **来源**: X：NVIDIA (@nvidia) + https://x.com/nvidia/status/2062228974273716457
- **类型**: 🟡 权威二手
- **关键发现**: 从台北，黄仁勋与@satyanadella共同出席#MSBuild，展示NVIDIA与@Microsoft如何携手构建，从Windows设备到规模化AI工厂；▶️ 观看对话：https://nvda.ws/4uefQbs
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/nvidia/status/2062228974273716457
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 微软与OpenAI分道扬镳——如今双方准备正面交锋
- **来源**: The Verge：订阅版科技（RSS） + https://www.theverge.com/ai-artificial-intelligence/942242/microsoft-build-ai-agents-openai-competition
- **类型**: 🟡 权威二手
- **关键发现**: 微软与OpenAI的合作关系已彻底破裂，双方进入正面竞争态势；前DeepMind高管、现任微软AI主管Mustafa Suleyman明确表示，微软现在必须从头证明自己能独立完成所有必需的任务；这标志着两家科技巨头从紧密合作伙伴转变为直接竞争对手
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.theverge.com/ai-artificial-intelligence/942242/microsoft-build-ai-agents-openai-competition
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Satya Nadella 谈微软 Build 大会主旨演讲
- **来源**: X：Satya Nadella (@satyanadella) + https://x.com/satyanadella/status/2062022060176801826
- **类型**: 🟠 单一来源
- **关键发现**: 与我们共同构建前沿智能生态系统；今早我在 Microsoft Build 上的主旨演讲亮点
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/satyanadella/status/2062022060176801826
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 宏利香港与阿里云达成AI战略合作
- **来源**: X：阿里云 / Alibaba Cloud (@alibaba_cloud) + https://x.com/alibaba_cloud/status/2062006591377829922
- **类型**: 🟠 单一来源
- **关键发现**: 宏利香港宣布与阿里云建立战略合作伙伴关系，旨在构建一个专注于推进负责任的AI创新，并加速AI技术在业务中部署的合作框架
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/alibaba_cloud/status/2062006591377829922
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 微软研究：装瓶厂AI从聊天到决策
- **来源**: X：Microsoft Research (@MSFTResearch) + https://x.com/MSFTResearch/status/2062204914223169635
- **类型**: 🟠 单一来源
- **关键发现**: 一份在中西部装瓶厂进行的三个月试点显示，当AI超越聊天进入决策领域时会发生什么——约束条件变化、风险真实、答案必须可靠；https://msft.it/6015vjYUN
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/MSFTResearch/status/2062204914223169635
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 优步每月 1,500 美元的 AI 使用上限为 AI 工具定价提供参考
- **来源**: Hacker News 热门（buzzing.cc 中文翻译） + https://simonwillison.net/2026/Jun/3/uber-caps-usage
- **类型**: 🟠 单一来源
- **关键发现**: 优步将 AI 工具每月使用上限定为 1500 美元，这一做法为行业 AI 工具定价提供了有价值的参考信号
- **可信度**: 🟠 + 社区聚合
- **链接**: https://simonwillison.net/2026/Jun/3/uber-caps-usage
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35-agent-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — 微软AI负责人：Anthropic模型太贵，正自研更便宜的替代模型
- **来源**: Bloomberg：Technology（RSS） + https://www.bloomberg.com/news/newsletters/2026-06-04/microsoft-says-anthropic-models-are-too-expensive
- **类型**: 🟡 权威二手
- **关键发现**: 微软AI部门负责人表示，Anthropic推出的模型成本过高，公司目前正在内部研发更廉价的替代模型，以降低成本
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.bloomberg.com/news/newsletters/2026-06-04/microsoft-says-anthropic-models-are-too-expensive
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — 共存与协同智能的终结
- **来源**: Ethan Mollick：One Useful Thing（RSS） + https://www.oneusefulthing.org/p/co-existence-and-the-end-of-co-intelligence
- **类型**: 🟡 权威二手
- **关键发现**: Ethan Mollick 在 One Useful Thing 博客中，以“共存与协同智能的终结”为题，并附带介绍了如何向 AI 推销一本书
- **可信度**: 🟡 + 知名学者博客
- **链接**: https://www.oneusefulthing.org/p/co-existence-and-the-end-of-co-intelligence
- **关联**: [[learning/AI工程师/concepts/01_AI全景定位.md|concept-01-ai-ml-dl-llm]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 微软CEO Satya Nadella最新访谈上线
- **来源**: X：swyx (@swyx) + https://x.com/swyx/status/2062854555562565741
- **类型**: 🟠 单一来源
- **关键发现**: Satya Nadella 在 Latent Space 发布最新访谈，链接见原文；原推文仅评论“chat is he cooked”
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/swyx/status/2062854555562565741
- **结论**: 教学中用于概念与行业实践连接
