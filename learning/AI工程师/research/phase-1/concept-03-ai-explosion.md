# 概念03 -- 为什么 AI 在过去几年突然爆发 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/01_AI全景定位.md|概念1]] [[learning/AI工程师/concepts/04_神经网络直觉.md|概念4]] [[learning/AI工程师/concepts/05_参数是什么.md|概念5]]

---

## 查询记录

> 日报中无直接解释"AI 为什么爆发"的条目。以下为涉及 scaling law、算力基础设施、训练效率的间接相关条目。

### 2026-05-01 -- ERNIE 5.1 Preview: 仅 6% 预训练成本达到领先性能
- **来源**: X：百度 Baidu (@Baidu_Inc) + https://x.com/Baidu_Inc/status/2049682555809788282
- **类型**: 🏛 官方一手
- **关键发现**: (1) 总参数量压缩至前代约 1/3、激活参数量约 1/2；(2) 仅消耗可比模型约 6% 的预训练成本；(3) Text Arena 全球总排名第 13，中国实验室第一
- **可信度**: 🟢 官方一手数据
- **链接**: https://x.com/Baidu_Inc/status/2049682555809788282
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|概念5]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]
- **结论**: 教学中用这个案例讨论"算法效率提升如何降低训练成本"——从"大力出奇迹"到"巧力出奇迹"，这是算力+算法协同突破的缩影

### 2026-04-30 -- OpenAI 扩展 Stargate 计算基础设施支撑 AGI 发展
- **来源**: OpenAI：官网动态 + https://openai.com/index/building-the-compute-infrastructure-for-the-intelligence-age
- **类型**: 🏛 官方一手
- **关键发现**: (1) Stargate 项目增加新数据中心容量；(2) 应对全球持续增长的 AI 算力需求；(3) 为未来 AGI 系统所需的巨大计算资源打硬件基础
- **可信度**: 🟢 官方一手声明
- **链接**: https://openai.com/index/building-the-compute-infrastructure-for-the-intelligence-age
- **关联**: [[learning/AI工程师/concepts/01_AI全景定位.md|概念1]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]
- **结论**: 教学中用"Stargate"作为算力推动 AI 爆发的典型案例——类似当年曼哈顿计划的集中资源投入模式

### 2026-04-27 -- Runway 的 GPU 利用率管理：Kueue 提升 20%+
- **来源**: Runway：News + https://runwayml.com/news/no-idle-gpus-managing-research-compute-at-runway
- **类型**: 🏛 官方一手（工程实践分享）
- **关键发现**: (1) 通过 Kueue Kubernetes 准入控制器将 GPU 利用率提升超 20%；(2) 关键工作预留配额 + 共享队列借用闲置容量；(3) 支持多节点训练的拓扑感知调度
- **可信度**: 🟢 官方工程实践分享
- **链接**: https://runwayml.com/news/no-idle-gpus-managing-research-compute-at-runway
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中说明"数据+算力+算法"三角中算力的工程管理维度——不是有 GPU 就行，怎么高效用 GPU 本身就是工程挑战

---

### 2026-06-04 — 欧盟公布全面技术主权计划，推动芯片与AI自主发展
- **来源**: Bloomberg：Technology（RSS） + https://www.bloomberg.com/news/articles/2026-06-03/europe-unveils-sweeping-tech-sovereignty-plan-to-boost-chips-ai
- **类型**: 🟡 权威二手
- **关键发现**: 欧盟公布一项全面技术主权计划，旨在扩大本土半导体、人工智能和云计算供应链，以减少对美国和亚洲的依赖；该计划覆盖芯片制造、AI基础设施及云计算服务等多个关键领域，目标是增强欧洲在核心技术上的自主能力
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.bloomberg.com/news/articles/2026-06-03/europe-unveils-sweeping-tech-sovereignty-plan-to-boost-chips-ai
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Sensor Tower：OpenAI 旗下 ChatGPT 月活已破 10 亿，史上最快
- **来源**: IT之家（RSS） + https://www.ithome.com/0/959/083.htm
- **类型**: 🟡 权威二手
- **关键发现**: 据市场情报机构 Sensor Tower 估计，OpenAI 旗下 ChatGPT 全球月活跃用户在 2025 年 5 月突破 10 亿，成为达成此里程碑最快的应用，增速超过 Google Maps、TikTok 等；同期，其竞争对手 Anthropic 的 Claude 月活达 5600 万，同比增幅约 640%，增长势头迅猛；数据显示，部分用户已开始在 Claude 与 ChatGPT 间切换使用；在达成用户里程碑之际，Anthropic 已秘密递交 IPO 申请，OpenAI 也计划筹备上市
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/959/083.htm
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 消息称 DeepSeek 首轮融资拟筹集 500 亿元，腾讯、宁德时代等参投
- **来源**: IT之家（RSS） + https://www.ithome.com/0/959/249.htm
- **类型**: 🟡 权威二手
- **关键发现**: DeepSeek 计划在首轮融资中从腾讯、宁德时代等投资方处筹集约 500 亿元人民币；融资落地后，其投后估值预计在 3500 亿至 4000 亿元；创始人梁文峰将出资 200 亿元，腾讯和宁德时代分别拟投资 100 亿元和 50 亿元，成为最大外部投资者；DeepSeek 去年凭借 V3 大模型与 R1 推理模型获得广泛认可
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/959/249.htm
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Suno完成4亿美元D轮融资
- **来源**: X：Suno (@suno) + https://x.com/suno/status/2062183524887675243
- **类型**: 🟠 单一来源
- **关键发现**: 我们激动地宣布Suno的新篇章：4亿美元D轮融资，估值54亿美元！🚀 我们的使命一直很简单：让更多人能体验制作音乐的乐趣；非常感谢我们不可思议的社区和投资者与我们共同建设；点击此处阅读Mikey的博客：https://suno.com/blog/series-d-announcement
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/suno/status/2062183524887675243
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — 台积电难以跟上AI需求：“我们只能支持这么多”
- **来源**: The Verge：订阅版科技（RSS） + https://www.theverge.com/tech/943066/tsmc-ai-demand-struggles
- **类型**: 🟡 权威二手
- **关键发现**: 全球最大芯片制造商台积电表示，通过美国本土生产满足客户需求可能需要“非常长的时间”，凸显AI需求带来的产能压力
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.theverge.com/tech/943066/tsmc-ai-demand-struggles
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Cloudflare Radar：机器人流量首次超过人类占比57.5%
- **来源**: X：小互 (@xiaohu) + https://x.com/xiaohu/status/2062367357868355622
- **类型**: 🟠 单一来源
- **关键发现**: Cloudflare Radar 实时统计显示，过去一周（5月28日至6月4日）全球所有 HTML 网页请求流量中，57.5% 来自机器人（爬虫、AI 抓取、自动化脚本），仅42.5%来自真人浏览器，机器人流量首次超过人类；按所有 HTTP 流量返回内容分类，JSON（API 机器通信）占33.1%居首，HTML 仅12%；互联网流量主体已从人类浏览网页转向机器间通信和机器人抓取
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/xiaohu/status/2062367357868355622
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — 联合国报告：2030年AI数据中心水电消耗将翻倍
- **来源**: IT之家（RSS） + https://www.ithome.com/0/959/607.htm
- **类型**: 🟡 权威二手
- **关键发现**: 联合国大学水、环境与健康研究所报告指出，受AI需求驱动，去年全球数据中心耗电448太瓦时（AI占五分之一），耗水4.5万亿升，碳排放1.89亿吨；预计到2030年，年耗电量将翻倍至945太瓦时（AI占40%），耗水增至9.3万亿升，碳排放升至3.99亿吨，占地面积从6900平方公里扩展至14500平方公里；报告警告若忽视环境成本，AI落地还将加剧土地紧张与电子废弃物问题
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/959/607.htm
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — OpenAI称AI递归自我改进迹象初现
- **来源**: X：Kim (@kimmonismus) + https://x.com/kimmonismus/status/2062517474277675102
- **类型**: 🟠 单一来源
- **关键发现**: OpenAI刚刚写道：“我们也看到了当今系统中递归自我改进（RSI）的早期迹象：AI开发本身正被AI加速；我们预计这将加剧开发者与国家之间的竞争压力，并带来现有机构无法应对的治理挑战；随着RSI的出现，社会将需要找到塑造AI发展轨迹的方法，确保其服务于人类利益；” 气氛变了，有事正在发生
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/kimmonismus/status/2062517474277675102
- **关联**: [[learning/AI工程师/concepts/01_AI全景定位.md|concept-01-ai-ml-dl-llm]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Apollo 敲定 350 亿美元债务融资，为 Anthropic 采购 AI 芯片
- **来源**: Bloomberg：Technology（RSS） + https://www.bloomberg.com/news/articles/2026-06-05/apollo-wraps-up-35-billion-debt-to-buy-ai-chips-for-anthropic
- **类型**: 🟡 权威二手
- **关键发现**: Apollo Global Management 和 Blackstone 已为 Anthropic 敲定 350 亿美元融资方案，用于扩充其 AI 基础设施；这是人工智能竞赛中最新的一笔巨额交易
- **可信度**: 🟡 + 权威科技媒体
- **链接**: https://www.bloomberg.com/news/articles/2026-06-05/apollo-wraps-up-35-billion-debt-to-buy-ai-chips-for-anthropic
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — SpaceX与Google达成云计算新协议
- **来源**: X：Rohan Paul (@rohanpaul_ai) + https://x.com/rohanpaul_ai/status/2063000834045313314
- **类型**: 🟠 单一来源
- **关键发现**: SpaceX 刚刚披露了一份与 Google 的新云服务协议；Google 将每月向 SpaceX 支付 9.2 亿美元（约合每年 110 亿美元），用于 xAI 数据中心的计算能力；这再次表明，AI 算力正成为一种战略性商品，就像发射能力或能源一样，而那些能够为庞大的 GPU 集群提供资金、电力、冷却和运营的公司，可能会在其原有业务之外获得巨大的杠杆优势
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/rohanpaul_ai/status/2063000834045313314
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — AI热推高美国计算基建GDP占比翻倍
- **来源**: X：Epoch AI (@EpochAIResearch) + https://x.com/EpochAIResearch/status/2062933470373146828
- **类型**: 🟠 单一来源
- **关键发现**: AI 热潮使计算基础设施占美国 GDP 比重翻倍；2026 年第一季度，与 AI 相关的数据中心建设、计算硬件和网络设备投资约占美国 GDP 的 0.8%，推动整个计算基础设施占 GDP 比重达到约 1.5%
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/EpochAIResearch/status/2062933470373146828
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 谷歌将每月向SpaceX支付9.2亿美元，以获取xAI数据中心的计算能力
- **来源**: Hacker News 热门（buzzing.cc 中文翻译） + https://www.cnbc.com/2026/06/05/google-to-pay-spacex-920-million-a-month-for-xai-compute-capacity.html
- **类型**: 🟠 单一来源
- **关键发现**: - **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】GPT-3/BERT/AlexNet 训练规格精确数据
- **来源**: Epoch AI、AI Index 2023、原始论文 (arXiv:1810.04805, NIPS 2012)
- **类型**: 🟢 多源交叉
- **关键发现**: (1) GPT-3 纯计算 $4.6M-$12M，非"数亿美元"；(2) BERT-large: 16 块 Cloud TPU v3 训练 4 天，非 64 块；论文 2018.10，非 2019；(3) AlexNet 精确: Top-5 error 15.3%、第二名 26.2%、2×GTX 580 3GB、60M 参数、5 卷积+3 全连接、作者 Krizhevsky/Sutskever/Hinton
- **可信度**: 🟢 原始论文 + 权威研究机构
- **链接**: https://arxiv.org/abs/1810.04805, https://epochai.org
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|概念5]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]
- **结论**: 课程已修正三处: LLaMA-13B 1.4T→1.0T、BERT 年份+TPU数、GPT-3 成本"数亿美元"→"约1200万美元"
