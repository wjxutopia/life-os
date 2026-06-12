# 概念 35 — Agent 生产经济性与护栏 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23 模型经济]] [[learning/AI工程师/concepts/28_Harness工程.md|concept-28 Harness Engineering]] [[learning/AI工程师/concepts/17_Agent安全.md|concept-17 Agent安全]]

---

## 查询记录

### 2026-06-04 — OpenRouter 护栏架构
- **来源**: AI HOT 2026-06-01，X：OpenRouter
- **类型**: 🏛 官方产品发布
- **关键发现**: 可堆叠护栏架构——预算限制（硬性熔断）→ 数据留存控制（Zero Data Retention）→ 模型/提供商限制（拒绝列表）→ 提示注入防御 → DLP/敏感信息检测。每层独立开关，按需叠加拿起来用。不是"防止 Agent 做坏事"，是"限制 Agent 做坏事的半径"
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/OpenRouter/status/2061452942385783050
- **结论**: 护栏的核心设计原则：假设 Agent 一定会被攻破或犯错，护栏把错误的爆炸半径控制在可接受范围内

### 2026-06-04 — OpenRouter Auto Router 成本/质量权衡参数
- **来源**: AI HOT 2026-06-01，X：OpenRouter
- **类型**: 🏛 官方产品发布
- **关键发现**: `cost_quality_tradeoff` 参数 0-10。0=永远选最强模型不管价格，10=最便宜模型胜出。简单任务（文本分类/格式转换）路由到便宜模型，复杂推理才调用贵模型
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/OpenRouter/status/2061476882470580329
- **结论**: 模型分级路由是 Agent 成本控制的核心策略之一

### 2026-06-04 — 智能性价比（Intelligence Per Dollar）指标
- **来源**: AI HOT 2026-06-03，Tomer Tunguz 博客
- **类型**: 🟡 权威二手（知名 VC 分析师）
- **关键发现**: 微软在模型发布卡中首次加入平均 token 使用量指标。其模型在 SWE-Bench Verified 上达 71.6 分，仅消耗约 Claude Haiku 4.5 三分之一的 token。Artificial Analysis Intelligence Index 显示 GPT 5.5 与 Claude Opus 4.8 得分相近（约 60 分），但 Opus 4.8 运行成本高出 40%（$4,685 vs $3,357）
- **可信度**: 🟡 数据来自 Artificial Analysis，由 Tunguz 引述
- **链接**: https://www.tomtunguz.com/tokens-per-result
- **结论**: 模型公司如今需同时在性能和成本两个维度竞争。"Intelligence Per Dollar"成为新指标

### 2026-06-04 — Uber/Salesforce AI 预算超支案例
- **来源**: AI HOT 2026-06-03，Tomer Tunguz 博客
- **类型**: 🟡 权威二手
- **关键发现**: Uber 因四个月内 AI 预算超支限制员工使用；Salesforce 花费 $3 亿购买 Anthropic tokens 并冻结工程招聘
- **可信度**: 🟡 VC 分析师引述，具体数字来源未公开
- **结论**: 教学中可作为"Agent 经济性不是精益优化，是会不会把公司花破产"的故事锚点。标注"据报道"

### 2026-06-04 — IBM Agent Logic 降低 token 消耗 30 倍
- **来源**: AI HOT 2026-06-01，Hugging Face Blog（IBM Research）
- **类型**: 🏛 官方研究
- **关键发现**: 在理解大型遗留代码库任务中，用程序分析引导 LLM（Agent Logic 方法）比纯 LLM 基线 token 消耗低约 30 倍，代码覆盖度提升 20%-45%。核心洞察：不是换更便宜的模型，是让 Agent 调用模型的次数更少、每次更精准
- **可信度**: 🟢 官方研究
- **链接**: https://huggingface.co/blog/ibm-research/agent-logic-and-scalable-ai-adoption
- **结论**: Token 效率优化的关键不是模型价格，是调用策略

### 2026-06-03 — 开放模型占据 69.1% Token 使用量，市场竞争驱动降价
- **来源**: Tomer Tunguz 博客（VC 分析，基于 OpenRouter 平台数据）
- **类型**: 🟡 权威二手
- **关键发现**: 开放权重模型产生 69.1% token 使用量，闭源仅 30.9%。开放模型市场竞争激烈，领导地位频繁更迭：DeepSeek 早期优势在 2025 末至 2026 初被 MiniMax 与 Kimi 取代，随后 MiMo、Qwen、腾讯 Hy3、阿里等交替领先。新模型发布吸引开发者测试，推动 token 使用量跃升至新平台期。竞争驱动的价格下降是 Agent 成本改善的重要底层力量
- **可信度**: 🟡 数据仅反映 OpenRouter 单一平台，不代表全市场；但趋势方向可信
- **链接**: https://www.tomtunguz.com/the-thriving-ecosystem-of-open-models
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23 模型经济]]
- **结论**: 辅助案例——开放模型市场竞争是 Agent 经济性改善的底层驱动力之一。教学中注意标注"数据仅反映 OpenRouter 平台"，避免过度推广

### 2026-05-12 — Pareto Code：基于真实市场需求的模型帕累托最优选择
- **来源**: OpenRouter 官方
- **类型**: 🏛 官方产品发布
- **关键发现**: 不同于仅靠基准测试分数选模型，Pareto Code 基于 OpenRouter 平台真实市场需求数据观察帕累托前沿——找"在给定价格下性能最好的模型"。DeepSeek V4 Pro 占据帕累托前沿首位，GPT 5.4 Mini 和 Gemini 3.1 Pro 紧随其后。该方法与 Auto Router 的 `cost_quality_tradeoff` 参数互补：Pareto Code 提供静态最优模型集合，Auto Router 做请求级动态路由
- **可信度**: 🟢 官方发布，方法论透明
- **链接**: https://openrouter.ai/openrouter/pareto-code
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23 模型经济]]
- **结论**: 辅助案例——Pareto Code 是可教授的模型选择思维框架。教学中可与 Auto Router 的 cost_quality_tradeoff 参数对比讲解：静态最优 vs 动态路由的区别和适用场景

### 2026-05-07 — Anthropic 获 SpaceX 超 300MW 算力，Claude 速率限制翻倍
- **来源**: Anthropic Newsroom
- **类型**: 🏛 官方一手
- **关键发现**: Anthropic 与 SpaceX 达成合作，获得其 Colossus 1 数据中心超 300 兆瓦算力（逾 22 万块 NVIDIA GPU）。Claude Code Pro、Max 等多档计划的五小时速率限制立即翻倍，高峰时段限流取消；Claude Opus API 速率也大幅提升。公司同时公布与 Amazon、Google、Microsoft 的大规模算力协议，总投资额巨大
- **可信度**: 🟢 官方发布
- **链接**: https://www.anthropic.com/news/higher-limits-spacex
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23 模型经济]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29 AI编程Agent]]
- **结论**: 核心论据——Agent 经济性有供给侧硬约束：算力不够时速率限制直接卡住 Agent 可用性。速率限制不是产品策略选择，是物理资源约束。教学中用来解释"为什么 Agent 体验时好时坏"

### 2026-04-30 — Claude Code 提示缓存优化：缓存即一切
- **来源**: Claude Blog（Claude Code 团队）
- **类型**: 🏛 官方一手
- **关键发现**: 提示缓存基于前缀匹配工作，高命中率可显著降低延迟与成本，还能支持更宽松的订阅速率限制。四条核心实践：(1) 静态系统提示和工具定义放在提示词前端以最大化共享前缀；(2) 通过消息而非修改提示词来传递更新信息，避免缓存失效；(3) 会话中不切换模型、不增删工具以维持缓存前缀稳定；(4) 工具过多时发送轻量存根或设计专用工具规避缓存膨胀
- **可信度**: 🟢 官方一手工程实践
- **链接**: https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything
- **关联**: [[learning/AI工程师/concepts/28_Harness工程.md|concept-28 Harness Engineering]] [[learning/AI工程师/concepts/23_模型经济.md|concept-23 模型经济]]
- **结论**: 核心论据——提示缓存是 Agent 成本控制的工程基石。缓存命中率直接决定 Agent 的经济可行性。教学中可与 IBM Agent Logic（减少调用次数）形成策略对比：缓存降单价 vs 减少调用量，两条路径互补

### 2026-04-24 — GPT-5.5 Token 成本降至前代 1/35，每兆瓦输出提升 50 倍
- **来源**: IT之家（报道 OpenAI 发布）
- **类型**: 🟡 权威二手
- **关键发现**: GPT-5.5 完成相同任务所需 Token 消耗显著减少，成本降至前代的 1/35。每兆瓦 Token 输出量提升 50 倍——不仅是算法效率提升，也是能源效率的飞跃。Terminal-Bench 2.0 准确率达 82.7%。API 输入定价 $1/百万 tokens
- **可信度**: 🟡 媒体报道，数字来源于 OpenAI 官方但经二手转述
- **链接**: https://www.ithome.com/0/942/841.htm
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23 模型经济]]
- **结论**: 核心论据——Agent 经济性的需求端趋势：模型本身的 token 效率在大幅提升（35x），意味着"能跑 Agent"的门槛在快速降低。教学中与 Uber/Salesforce 超支案例对照：单次调用成本在降，但 Agent 调用频次和使用量在爆增，总支出曲线未必下降

### 2026-06-04 — Meta 面向 WhatsApp Business 的 AI 智能体现已全球上线
- **来源**: TechCrunch：AI（RSS） + https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally
- **类型**: 🟡 权威二手
- **关键发现**: Meta 为 WhatsApp Business 打造的 AI 智能体面向全球商家开放，将按照模型 token 使用量向企业收费
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://techcrunch.com/2026/06/03/metas-ai-agent-for-whatsapp-business-is-now-available-globally
- **关联**: [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Grok模型登陆Cloudflare AI Gateway
- **来源**: X：xAI (@xai) + https://x.com/xai/status/2062294202625696081
- **类型**: 🟡 权威二手
- **关键发现**: 在 @Cloudflare 的 AI Gateway 上尝试 Grok 模型！
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/xai/status/2062294202625696081
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 优步每月 1,500 美元的 AI 使用上限为 AI 工具定价提供参考
- **来源**: Hacker News 热门（buzzing.cc 中文翻译） + https://simonwillison.net/2026/Jun/3/uber-caps-usage
- **类型**: 🟠 单一来源
- **关键发现**: 优步将 AI 工具每月使用上限定为 1500 美元，这一做法为行业 AI 工具定价提供了有价值的参考信号
- **可信度**: 🟠 + 社区聚合
- **链接**: https://simonwillison.net/2026/Jun/3/uber-caps-usage
- **关联**: [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Replit Agent 联手 Shopify 快速建店
- **来源**: X：Replit (@Replit) + https://x.com/Replit/status/2062594881625940379
- **类型**: 🟠 单一来源
- **关键发现**: 我们与 Shopify 合作，让你从想法到上线商店只需几分钟 只需告诉 Replit Agent 你想卖什么；它会： - 构建自定义店铺页面 - 创建你的 Shopify 商店 - 帮你添加商品 在 Shopify 中认领店铺，设置支付，即可开业
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/Replit/status/2062594881625940379
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 你的AI账单失控了。Cloudflare现在可以解决这个问题。
- **来源**: Cloudflare Blog + https://blog.cloudflare.com/ai-gateway-spend-limits
- **类型**: 🏛 官方一手
- **关键发现**: Cloudflare AI Gateway新增实时消费限制功能，防止跨多个AI提供商的token账单失控；通过与Cloudflare Access集成，企业可以使用基于身份的预算和策略管理AI使用成本
- **可信度**: 🟢 + Cloudflare官方
- **链接**: https://blog.cloudflare.com/ai-gateway-spend-limits
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 用Qwen2.5-3B构建多智能体经济体：工程报告
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim
- **类型**: 🏛 官方一手
- **关键发现**: 开发者用Qwen2.5-3B构建了五人森林生物多智能体经济体，每个智能体独立运行，通过vLLM部署在Modal，以Gradio为交互窗口；3B模型在100%调用中输出有效JSON，但经济判断能力弱；通过设计稀缺性（食物品种限制、易腐坏、冬季燃料危机）和优化提示词（禁止买入自产物品、给出示例）提升决策质量；15轮模拟中，蜜价从10跌至3、柴价从4涨至7、财富基尼系数从0.14扩至0.38
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]]
- **结论**: 教学中用于概念与行业实践连接
