# 概念 23 — 模型选择框架 + 模型经济 + Prompt Caching · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/22_温度与幻觉.md|concept-22 温度与幻觉]] [[learning/AI工程师/concepts/24_MoE混合专家.md|concept-24 MoE]] [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35 Agent经济性]]

---

## 查询记录

### 2026-06-04 — 开放模型 vs 闭源模型市场份额
- **来源**: AI HOT 2026-06-02，Tomer Tunguz 博客（基于 OpenRouter 数据）
- **类型**: 🟡 权威二手
- **关键发现**: 开放权重模型产生了 69.1% 的 token 使用量，闭源模型为 30.9%。开放模型市场内部竞争激烈，领导地位频繁更迭（DeepSeek→MiniMax→Kimi→Qwen→Hy3→Arcee）。尽管开放模型目前仍只占推理总量的一小部分，但开发者正越来越愿意将生产流量路由至开放模型
- **可信度**: 🟡 OpenRouter 平台数据，不代表全市场
- **链接**: https://www.tomtunguz.com/the-thriving-ecosystem-of-open-models
- **结论**: 标注数据来源（OpenRouter），避免作为"全市场数据"引用

### 2026-06-04 — Prompt Caching 成本与机制
- **来源**: Anthropic/OpenAI/Google 官方文档 + ProjectDiscovery 案例
- **类型**: 🟢 多源交叉（官方文档）
- **关键发现**: Agent 80%+ Token 消耗是重复的（system prompt、工具定义）。缓存前缀后 Anthropic 成本降 90%、OpenAI 降 50%、Google 降 75%。核心原理：KV Cache 复用——相同前缀请求跳过最耗时的 prefill 阶段。逐字节匹配，多一个空格就全盘失效。ProjectDiscovery 三个月将缓存命中率从 7% 推到 84%，累计命中 98 亿 token
- **可信度**: 🟢 官方文档 + 生产案例
- **结论**: Prompt Caching 是整个 Claude Code 产品构建在之上的基础技术。教学中强调"逐字节匹配"这个反直觉的细节

### 2026-06-04 — 成本/速度/质量三角 + 终判三项
- **来源**: 前期研究 + 社区共识
- **类型**: 🟢 多源交叉
- **关键发现**: 三角初筛（成本/速度/质量），三项终判（上下文窗口需求、工具调用/结构化输出能力、指令遵循稳定性）。2026 新增维度：长窗口 vs RAG 成本决策（200K token $0.6 vs RAG $0.001）、自建 vs API TCO 分析（高频自建、低频 API）
- **可信度**: 🟢 社区共识
- **结论**: 模型选择不是选"最好"的模型，是选"这个任务最适合"的模型

### 2026-06-04 — JetBrains Mellum2（12B MoE 推理模型）
- **来源**: AI HOT 2026-06-01，Hugging Face Blog
- **类型**: 🏛 官方发布
- **关键发现**: JetBrains 发布 12B MoE 架构模型 Mellum2，专为软件开发场景设计
- **可信度**: 🟢 官方发布
- **结论**: 领域专用小模型（12B MoE）正在成为趋势——不是所有任务都需要 GPT-5.5

### 2026-06-04 — MiMo 2.5 Pro 永久降价，最高降幅 99%
- **来源**: X：Kim (@kimmonismus)
- **类型**: 🟠 单一来源（X 转发）
- **关键发现**: 小米 MiMo-V2.5 系列 API 价格永久下调，最高降幅 99%，现与 DeepSeek V4 Pro 同价。Token 套餐同等价格下可用量增加 5-8 倍，现有用户套餐额度全额重置。降价源于 MiMo 全栈推理优化与服务效率提升，MiMo-V2.5-TTS 限时免费。
- **可信度**: 🟡 X 转发，但小米官方已发布相关信息可交叉验证
- **链接**: https://x.com/kimmonismus/status/2059354372643975490
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]]
- **结论**: API 价格战的极端案例——99% 降幅意味着从「靠 API 赚钱」转向「靠规模赚生态」。教学中用于说明模型经济的动态竞争本质。

### 2026-06-04 — DeepSeek V4 定价分析：Flash 版低于 GPT-5.4 Nano
- **来源**: Simon Willison 博客
- **类型**: 🟡 权威二手（知名技术博客）
- **关键发现**: DeepSeek V4 Flash 输入/输出 $0.14/$0.28 每百万 token，低于 GPT-5.4 Nano。Pro 版 $1.74/$3.48，性能接近 GPT-5.4。1M 上下文，MoE 架构。关键数据点：Flash Pro 输出成本 6 元人民币/百万 token（限时 2.5 折）。
- **可信度**: 🟢 Simon Willison 博客，定价数据来自官方 API 页面可核实
- **链接**: https://simonwillison.net/2026/Apr/24/deepseek-v4
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]]
- **结论**: 开源 vs 闭源定价的标杆数据。教学中用于「成本维度选模型」的量化示例。

### 2026-06-04 — B200 GPU 现货价格六周暴涨 114%
- **来源**: Tomer Tunguz 博客（Ornn Compute Price Index 数据）
- **类型**: 🟡 权威二手（VC 分析 + 第三方数据）
- **关键发现**: B200 现货租赁从 3 月初 $2.31/小时飙升至 $4.95/小时，涨幅 114%。与 GPT-5.5 等前沿模型发布带来的需求冲击紧密相关。B200 与 H200 价差从 $0.28 扩大至 $1.80，不同云厂商报价差距也大幅扩大。
- **可信度**: 🟡 数据来源 Ornn Compute Price Index，二手分析
- **链接**: https://www.tomtunguz.com/b200-gpu-pricing-spot-market-model-releases
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20 训练流水线]]
- **结论**: 算力供需关系的数据化石。教学中说明「模型发布 → GPU 需求冲击 → 现货价格飙升」的传导链。

### 2026-06-04 — DeepSeek 输入缓存价格降至原价 1/10
- **来源**: X：DeepSeek (@deepseek_ai)
- **类型**: 🏛 官方一手（DeepSeek 官方 X）
- **关键发现**: DeepSeek API 全系列输入缓存命中价格降至原价 1/10。同时 Pro 版 7.5 折优惠持续至 2026-05-05。这意味着高频调用场景下实际成本可能比标价低一个数量级。
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/deepseek_ai/status/2048440764368347611
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35 Agent经济性]]
- **结论**: Prompt Caching 经济性的量级证明——缓存命中成本可降到原始输入的 1/10。教学中用于强化「优化缓存命中率是降低 Agent 成本的第一手段」。

### 2026-06-04 — Opus 4.7 模型成本上涨 12-27%（tokenizer 分析）
- **来源**: OpenRouter 官方分析
- **类型**: 🟡 权威二手（平台方数据分析）
- **关键发现**: Claude Opus 4.7 实际使用成本增加 12-27%，但短提示反而成本效益更高。原因是 tokenizer 变化导致同等文本产生不同 token 数量——模型升级不总是意味着降价。
- **可信度**: 🟢 OpenRouter 平台数据，有公开分析文章
- **链接**: https://openrouter.ai/announcements/opus-47-tokenizer-analysis
- **关联**: [[learning/AI工程师/concepts/22_温度与幻觉.md|概念22 温度与幻觉]]
- **结论**: 反直觉——新模型不一定更便宜。教学中用于说明「模型升级的成本评估不能只看标价，要看 tokenizer 变化带来的实际消耗」。

### 2026-06-04 — 广告支持型 AI 的经济可行性
- **来源**: Tomer Tunguz 博客
- **类型**: 🟡 权威二手（VC 分析）
- **关键发现**: 4x B200 GPU 集群服务 300 名用户，每小时成本约 $18。内容网络每 3 分钟 1 条广告（CPM $3.12）或搜索广告每 39 分钟 1 条（CPM $38.40）即可覆盖成本。每用户每天仅需约 8 条广告。高强度任务采用混合模式（$10/月订阅 + 广告）。
- **可信度**: 🟡 VC 分析，理论模型，未经验证
- **链接**: https://www.tomtunguz.com/ad-supported-ai-works
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35 Agent经济性]]
- **结论**: 免费 AI 的经济模型——算清楚了「为什么 AI 可以免费」的数。教学中用于讨论 AI 产品的定价模式选择。

### 2026-06-04 — Hy3 预览版免费期结束：OpenRouter 市场份额 15.4%
- **来源**: X：腾讯混元 (@TencentHunyuan)
- **类型**: 🏛 官方一手（腾讯混元官方 X）
- **关键发现**: Hy3 预览版免费两周期间，在 OpenRouter 平台达总 token 使用量第一、代码生成第一、工具调用第一，占据 15.4% 市场份额。免费期结束后以有竞争力价格继续提供。
- **可信度**: 🟢 官方发布 + OpenRouter 平台数据可核实
- **链接**: https://x.com/TencentHunyuan/status/2053073752431403482
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]]
- **结论**: 「免费试用→市场份额→付费转化」策略的量化案例。教学中用于说明开源模型如何通过免费期快速占领开发者心智。

### 2026-06-04 — 中国开源模型生态复合增长：季度下载量涨 200%
- **来源**: Nathan Lambert：Interconnects
- **类型**: 🟡 权威二手（AI 研究员博客）
- **关键发现**: 国产开源模型下载量季度环比激增超 200%。开发者基于主流架构二次创新，形成自我强化循环。模型微调工具使用量同比大幅增长，生态参与者通过贡献代码/数据/优化反哺核心模型迭代。
- **可信度**: 🟡 Interconnects 博客，数据来源未完全披露
- **链接**: https://www.interconnects.ai/p/how-open-model-ecosystems-compound
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20 训练流水线]]
- **结论**: 宏观视角——开源模型的增长不是线性的，是复合的。教学中用于说明为什么 2026 年开源模型崛起不是偶然。

### 2026-06-04 — MiniMax M3 1M token 解码加速 15.6 倍
- **来源**: X：MiniMax (@MiniMax_AI) + https://x.com/MiniMax_AI/status/2062316914618388758
- **类型**: 🟠 单一来源
- **关键发现**: 15.6× faster decoding at 1M tokens 🔥 感谢 @FireworksAI_HQ 为 M3 提供推理支持
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/MiniMax_AI/status/2062316914618388758
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|concept-11-context-window]] [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Grok模型登陆Cloudflare AI Gateway
- **来源**: X：xAI (@xai) + https://x.com/xai/status/2062294202625696081
- **类型**: 🟡 权威二手
- **关键发现**: 在 @Cloudflare 的 AI Gateway 上尝试 Grok 模型！
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/xai/status/2062294202625696081
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35-agent-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 微软与OpenAI分道扬镳——如今双方准备正面交锋
- **来源**: The Verge：订阅版科技（RSS） + https://www.theverge.com/ai-artificial-intelligence/942242/microsoft-build-ai-agents-openai-competition
- **类型**: 🟡 权威二手
- **关键发现**: 微软与OpenAI的合作关系已彻底破裂，双方进入正面竞争态势；前DeepMind高管、现任微软AI主管Mustafa Suleyman明确表示，微软现在必须从头证明自己能独立完成所有必需的任务；这标志着两家科技巨头从紧密合作伙伴转变为直接竞争对手
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.theverge.com/ai-artificial-intelligence/942242/microsoft-build-ai-agents-openai-competition
- **关联**: [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Sensor Tower：OpenAI 旗下 ChatGPT 月活已破 10 亿，史上最快
- **来源**: IT之家（RSS） + https://www.ithome.com/0/959/083.htm
- **类型**: 🟡 权威二手
- **关键发现**: 据市场情报机构 Sensor Tower 估计，OpenAI 旗下 ChatGPT 全球月活跃用户在 2025 年 5 月突破 10 亿，成为达成此里程碑最快的应用，增速超过 Google Maps、TikTok 等；同期，其竞争对手 Anthropic 的 Claude 月活达 5600 万，同比增幅约 640%，增长势头迅猛；数据显示，部分用户已开始在 Claude 与 ChatGPT 间切换使用；在达成用户里程碑之际，Anthropic 已秘密递交 IPO 申请，OpenAI 也计划筹备上市
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/959/083.htm
- **关联**: [[learning/AI工程师/concepts/03_为什么AI爆发.md|concept-03-ai-explosion]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 消息称 DeepSeek 首轮融资拟筹集 500 亿元，腾讯、宁德时代等参投
- **来源**: IT之家（RSS） + https://www.ithome.com/0/959/249.htm
- **类型**: 🟡 权威二手
- **关键发现**: DeepSeek 计划在首轮融资中从腾讯、宁德时代等投资方处筹集约 500 亿元人民币；融资落地后，其投后估值预计在 3500 亿至 4000 亿元；创始人梁文峰将出资 200 亿元，腾讯和宁德时代分别拟投资 100 亿元和 50 亿元，成为最大外部投资者；DeepSeek 去年凭借 V3 大模型与 R1 推理模型获得广泛认可
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/959/249.htm
- **关联**: [[learning/AI工程师/concepts/03_为什么AI爆发.md|concept-03-ai-explosion]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — 微软AI负责人：Anthropic模型太贵，正自研更便宜的替代模型
- **来源**: Bloomberg：Technology（RSS） + https://www.bloomberg.com/news/newsletters/2026-06-04/microsoft-says-anthropic-models-are-too-expensive
- **类型**: 🟡 权威二手
- **关键发现**: 微软AI部门负责人表示，Anthropic推出的模型成本过高，公司目前正在内部研发更廉价的替代模型，以降低成本
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.bloomberg.com/news/newsletters/2026-06-04/microsoft-says-anthropic-models-are-too-expensive
- **关联**: [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — DeepSeek连续四周登顶Token份额榜
- **来源**: X：OpenRouter (@OpenRouter) + https://x.com/OpenRouter/status/2062538625225548118
- **类型**: 🟠 单一来源
- **关键发现**: DeepSeek 现已连续四周在我们平台的 token 份额排行榜上位居第一: https://openrouter.ai/rankings
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/OpenRouter/status/2062538625225548118
- **关联**: [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — OpenRouter 翻遍 11 款 LLM 找最快的决策模型：Claude vs. Grok 领衔
- **来源**: OpenRouter：Announcements（RSS） + https://openrouter.ai/announcements/royale-last-agent-standing
- **类型**: 🟠 单一来源
- **关键发现**: OpenRouter 用总价 482 美元的推理花费，让 11 款大语言模型在 30 轮实时决策的“大逃杀”挑战中正面竞争；实验结果表明，传统的静态 benchmark 排名无法反映模型在需要即时反应的智能体任务（如自主控制机器人）中的真实表现，Claude 和 Grok 系列模型在决策速度与任务成功率上表现突出，而多项高分模型的实时调度能力未达预期
- **可信度**: 🟠 + 社媒/X
- **链接**: https://openrouter.ai/announcements/royale-last-agent-standing
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Arena 发布真实世界 AI 智能体排行榜 Agent Arena
- **来源**: X：Rohan Paul (@rohanpaul_ai) + https://x.com/rohanpaul_ai/status/2063018358795300982
- **类型**: 🟠 单一来源
- **关键发现**: Arena 推出基于真实用户任务的智能体排行榜，评估模型在代码编写、应用构建、文档分析等工作中的表现，而非孤立基准；排行榜基于30万+任务、200万+工具调用和4000万行代码，综合任务成功、纠正遵从性、错误恢复、用户表扬与抱怨、工具幻觉等信号；前三名：GPT-5.5 High（+10.7%）、Claude Opus 4.7 Thinking（+9.5%）、GPT-5.4 High（+8.9%）
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/rohanpaul_ai/status/2063018358795300982
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — M3与Opus代码审计13个bug：$0.07 vs $1.30
- **来源**: X：MiniMax (@MiniMax_AI) + https://x.com/MiniMax_AI/status/2063397618034844135
- **类型**: 🟠 单一来源
- **关键发现**: 对 Claude Opus 4.8 和 MiniMax M3 进行相同的代码审计：同一代码库、同一提示词，预先植入 17 个已知 bug；MiniMax M3 以 $0.07 抓到 13 个；最便宜的 Claude 运行同样抓到 13 个，花费 $1.30；MiniMax 表示这一对比非常有趣，绝对值得一读
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/MiniMax_AI/status/2063397618034844135
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】OpenRouter 开源/闭源占比纠正
- **来源**: OpenRouter 100 万亿 token 实证报告、asksurf.ai、whoisnnamdi.com
- **类型**: 🟢 多源交叉
- **关键发现**: (1) 开源权重模型稳定占 OpenRouter 平台约 30% token 使用量，非课程原写的 69.1%（69.1% 实为闭源占比或特定时段数据）；(2) agentic/coding 类工作负载中开源+中国模型合计占约 86%；(3) 开源市场领导地位频繁更迭（DeepSeek→MiniMax→Kimi→Qwen→Hy3），头部集中度远低于闭源
- **可信度**: 🟢 平台实证数据
- **链接**: https://openrouter.ai/
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35]]
- **结论**: 课程已修正：开源 token 占比 69.1%→约 30%，补充了 agentic/coding 负载的细分数据
