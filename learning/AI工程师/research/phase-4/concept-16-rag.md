# 概念16 -- RAG（检索增强生成）: 给 LLM 装上"外脑" · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|概念13]] [[learning/AI工程师/concepts/14_Prompt工程.md|概念14]] [[learning/AI工程师/concepts/15_Context工程.md|概念15]]

---

## 查询记录

### 2026-05-15 -- Claude Code 大型代码库实践: 为何选择 Agent 搜索而非传统 RAG
- **来源**: Claude：Blog + https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start
- **类型**: 🏛 官方一手
- **关键发现**: (1) Claude Code 采用 Agent 搜索模式直接在开发者本地实时代码库上操作——不构建集中式索引，避免传统 RAG 在活跃大型代码库中索引过时的问题；(2) 五个关键扩展点：CLAUDE.md、Hooks、Skills、Plugins、MCP；(3) "工具套件"而非仅依赖模型——对代码库的设置投入决定导航效果
- **可信度**: 🟢 Anthropic 官方工程实践分享
- **链接**: https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29]] [[learning/AI工程师/concepts/34_Agent-Skills.md|概念34]]
- **结论**: 教学中用这个案例讨论"RAG 不是万能方案"——RAG 的索引在活跃代码库中会过时，Agent 搜索绕过了这个问题。理解 RAG 的适用场景和局限，是使用 RAG 的前提

### 2026-05-10 -- OncoAgent: 四阶段 Corrective RAG + 70+ 临床指南检索
- **来源**: Hugging Face：Blog + https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/oncoagent-official-paper
- **类型**: 🟡 权威二手（学术论文）
- **关键发现**: (1) 双层多 Agent 框架 + LangGraph 拓扑 + 四阶段 Corrective RAG 流程；(2) 检索超 70 份权威临床指南，按查询复杂度路由至 9B 或 27B 模型；(3) 强制零 PHI 策略 + 三层反射安全验证器 + 完全本地部署
- **可信度**: 🟡 学术论文
- **链接**: https://huggingface.co/blog/lablab-ai-amd-developer-hackathon/oncoagent-official-paper
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|概念15]] [[learning/AI工程师/concepts/30_多Agent协作.md|概念30]]
- **结论**: 教学中用 OncoAgent 展示"Corrective RAG"(纠正型 RAG)的实际运作——不是检索一次就生成，而是四阶段循环：检索->评估->纠正->再检索。这是 RAG 2.0 到 Agentic RAG 的实战案例

### 2026-05-29 -- Mistral Search Toolkit: 生产级 RAG 搜索管线框架
- **来源**: Mistral AI：News + https://mistral.ai/news/search-toolkit
- **类型**: 🏛 官方一手
- **关键发现**: (1) 可组合框架将数据摄取、检索和评估整合到单一框架与共享接口中；(2) 开源，支持云端/本地/边缘部署；(3) 覆盖企业搜索、RAG 等多种检索场景
- **可信度**: 🟢 Mistral 官方发布
- **链接**: https://mistral.ai/news/search-toolkit
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|概念13]]
- **结论**: 教学中用 Mistral Search Toolkit 说明"RAG 的工程化"——RAG 从实验室到生产需要数据摄取、检索、评估三件套，不是"接个向量数据库就行了"

### 2026-04-28 -- AgentSearchBench: 语义相似度与 Agent 实际性能存在持续差距
- **来源**: arXiv：cs.AI + https://arxiv.org/abs/2604.22436
- **类型**: 🟡 权威二手（学术论文）
- **关键发现**: (1) 近 10,000 真实世界 Agent 的搜索基准——语义相似性与 Agent 实际性能之间存在持续差距；(2) 仅依赖描述进行检索和重排序的方法有局限——"描述相似"不等于"能力匹配"；(3) 轻量行为信号（执行感知探测）能显著提升排序质量
- **可信度**: 🟡 学术论文
- **链接**: https://arxiv.org/abs/2604.22436
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|概念13]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]
- **结论**: 教学中用这个发现讲"向量检索的陷阱"——语义相似不等于功能匹配。两个 Agent 的描述可能很相似，但实际表现差异巨大。这是 RAG 检索质量评估的前沿问题

---

### 2026-06-04 — Anthropic 用 Claude 赋能自助数据分析
- **来源**: Claude：Blog（网页） + https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **类型**: 🟠 单一来源
- **关键发现**: Anthropic 使用 Claude 自动化了 95% 的业务分析查询，整体准确率约 95%；其关键在于构建智能体分析栈（agentic analytics stack），通过数据基础层、维护验证流程和技能（skills）分别解决概念-实体歧义、数据过时和检索失败三大错误来源；相比编码场景，数据分析的难点在于将用户问题映射到正确的数据实体，而执行 SQL 反而是简单的；Anthropic 的数据科学团队因此得以专注于因果建模、预测和机器学习等战略工作
- **可信度**: 🟠 + 社媒/X
- **链接**: https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]] [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — NotebookLM 来源归属功能上线
- **来源**: X：NotebookLM (@NotebookLM) + https://x.com/NotebookLM/status/2062653124326863077
- **类型**: 🟠 单一来源
- **关键发现**: 今天，我们推出又一项呼声很高的功能：来源归属！🥳 无需再猜测；现在你可以看到每个创作物背后所用的确切公式（提示词 + 来源）；想要调整？只需轻点“迭代”，随心定制 💖
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/NotebookLM/status/2062653124326863077
- **结论**: 教学中用于概念与行业实践连接
