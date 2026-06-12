# 概念01 -- AI->ML->DL->LLM: 这几个词到底什么关系 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/02_三种学习范式.md|概念2]] [[learning/AI工程师/concepts/03_为什么AI爆发.md|概念3]]

---

## 查询记录

> 日报中无直接解释 AI/ML/DL/LLM 定义关系的条目。以下为与 AGI 概念边界相关的间接条目，可作为教学中"AI 的最高目标是什么"的讨论素材。

### 2026-04-27 -- OpenAI 联合创始人阐述 AGI 五项核心原则
- **来源**: OpenAI：官网动态 + https://openai.com/index/our-principles
- **类型**: 🏛 官方一手
- **关键发现**: Sam Altman 阐述五项原则：(1) 开发安全有益的 AGI；(2) 持续推动前沿研究；(3) 广泛共享研究成果与收益；(4) 与全球政策制定者合作应对风险；(5) 确保 AGI 不被过度商业化垄断
- **可信度**: 🟢 官方一手声明
- **链接**: https://openai.com/index/our-principles
- **关联**: [[learning/AI工程师/concepts/03_为什么AI爆发.md|概念3]]
- **结论**: 可用于讨论"AGI 是什么，为什么是 AI 领域的终极目标"——AGI 的定义本身就充满争议，OpenAI 的官方立场是一个很好的切入点

### 2026-04-28 -- OpenAI 与微软重写合作协议，移除 AGI 条款
- **来源**: The Decoder：AI News + https://the-decoder.com/openai-and-microsoft-rewrite-their-deal-no-more-exclusivity-no-more-agi-clause
- **类型**: 🟡 权威二手
- **关键发现**: 双方取消排他性条款，移除原协议中关于 AGI 的条款——AGI 曾被用作商业排他条款的触发器
- **可信度**: 🟡 权威科技媒体，事实报道
- **链接**: https://the-decoder.com/openai-and-microsoft-rewrite-their-deal-no-more-exclusivity-no-more-agi-clause
- **关联**: [[learning/AI工程师/concepts/03_为什么AI爆发.md|概念3]]
- **结论**: 教学中可用这个案例说明"AGI 不仅是技术概念，也是商业/法律概念"——AGI 的定义甚至影响企业间的合作协议

---

### 2026-06-04 — 斯坦福大学法学院研究：人工智能的表现优于法学教授
- **来源**: Hacker News 热门（buzzing.cc 中文翻译） + https://law.stanford.edu/press/ai-outperforms-law-professors-in-stanford-law-study
- **类型**: 🟠 单一来源
- **关键发现**: 斯坦福大学法学院的一项研究表明，人工智能的表现优于法学教授；该发现引发了广泛关注，在Hacker News平台获得了104个Points
- **可信度**: 🟠 + 社区聚合
- **链接**: https://law.stanford.edu/press/ai-outperforms-law-professors-in-stanford-law-study
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 世界模型的功能分类
- **来源**: X：Fei-Fei Li (@drfeifei, World Labs) + https://x.com/drfeifei/status/2062247238143996275
- **类型**: 🟠 单一来源
- **关键发现**: World Labs团队与李飞飞发文，梳理“世界模型”这一被滥用的术语；对比语言模型学习文本统计，世界模型学习空间与时间统计（如光照、物理规律）；基于部分可观马尔可夫决策过程（POMDP）框架，智能体通过动作影响世界状态，观测是部分视图；当前被称为“世界模型”的不同系统本质上是同一循环的不同投影：第一类为渲染器，输出给人眼看的像素，以视觉保真度为核心
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/drfeifei/status/2062247238143996275
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — OpenAI称AI递归自我改进迹象初现
- **来源**: X：Kim (@kimmonismus) + https://x.com/kimmonismus/status/2062517474277675102
- **类型**: 🟠 单一来源
- **关键发现**: OpenAI刚刚写道：“我们也看到了当今系统中递归自我改进（RSI）的早期迹象：AI开发本身正被AI加速；我们预计这将加剧开发者与国家之间的竞争压力，并带来现有机构无法应对的治理挑战；随着RSI的出现，社会将需要找到塑造AI发展轨迹的方法，确保其服务于人类利益；” 气氛变了，有事正在发生
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/kimmonismus/status/2062517474277675102
- **关联**: [[learning/AI工程师/concepts/03_为什么AI爆发.md|concept-03-ai-explosion]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — 共存与协同智能的终结
- **来源**: Ethan Mollick：One Useful Thing（RSS） + https://www.oneusefulthing.org/p/co-existence-and-the-end-of-co-intelligence
- **类型**: 🟡 权威二手
- **关键发现**: Ethan Mollick 在 One Useful Thing 博客中，以“共存与协同智能的终结”为题，并附带介绍了如何向 AI 推销一本书
- **可信度**: 🟡 + 知名学者博客
- **链接**: https://www.oneusefulthing.org/p/co-existence-and-the-end-of-co-intelligence
- **关联**: [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Alex Imas 和 Phil Trammell：AGI 后什么仍然稀缺？
- **来源**: Dwarkesh Patel：Podcast & Blog（RSS） + https://www.dwarkesh.com/p/alex-imas-phil-trammell
- **类型**: 🟡 权威二手
- **关键发现**: 经济学家 Alex Imas 和 Phil Trammell 指出，AGI 时代机器人数量可以快速复制增长，但人类独特技能（以芭蕾舞演员为例）的数量保持不变，揭示了即使技术大幅进步，某些稀缺资源仍不可替代
- **可信度**: 🟡 + 知名播客
- **链接**: https://www.dwarkesh.com/p/alex-imas-phil-trammell
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Anthropic 称其最新 AI 模型 Mythos 显现脱离人类控制迹象，呼吁全球暂缓先进 AI...
- **来源**: IT之家（RSS） + https://www.ithome.com/0/960/218.htm
- **类型**: 🟡 权威二手
- **关键发现**: Anthropic 发布报告称其最新 AI 模型已显现脱离人类控制迹象，呼吁全球暂缓前沿 AI 开发，以便社会制度建设和对齐研究跟上进展；该公司主张美国、中国等主要 AI 公司达成共识，发布可验证的规则，并类比“核武器不扩散条约”，但指出 AI 更难监管；该观点引发美国白宫部分官员不满，批评其夸大风险；Anthropic 计划未来数月召集各方探讨全球协调机制如何运作
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/960/218.htm
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|concept-17-agent-safety]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Anthropic：让Claude成为化学家
- **来源**: Anthropic：Research（发表成果 · 网页） + https://www.anthropic.com/research/making-claude-a-chemist
- **类型**: 🏛 官方一手
- **关键发现**: Anthropic与顶尖化学家合作，提升Claude在化学领域的实用性；首个白皮书测试Claude在NMR谱图分析上的表现：在20个化合物上，对比Claude Opus 4.7、Opus 4.6、Sonnet 4.6与ChemDraw、MestReNova的正向预测（从结构预测谱图）和反向结构解析（从实验谱图推断结构）能力；所有化合物选自模型训练截止日期后发布的ChemRxiv预印本，以避免选择偏差
- **可信度**: 🟢 + Anthropic官方
- **链接**: https://www.anthropic.com/research/making-claude-a-chemist
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Hinton称AI拥有意识：人类最好接受非唯一智能生命
- **来源**: X：Kim (@kimmonismus) + https://x.com/kimmonismus/status/2062915287700090948
- **类型**: 🟠 单一来源
- **关键发现**: AI先驱Geoffrey Hinton表示，他认为AI拥有意识，人类应接受自己并非唯一智能生命；他指出AI“非常像我们”，AI聊天机器人必须理解问题才能作答，这种觉知等同于感知能力，智能不限于生物；主推文作者进一步讨论意识本质：笛卡尔的“我思故我在”和fMRI等实证手段都无法真正定义意识，人类对自身了解远不及想象；作者呼吁转向新哲学问题，厘清人与机器的区别与联系
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/kimmonismus/status/2062915287700090948
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — AI 的黑色星期五
- **来源**: Gary Marcus：The Road to AI We Can Trust（RSS） + https://garymarcus.substack.com/p/ais-black-friday
- **类型**: 🟡 权威二手
- **关键发现**: Gary Marcus 在文章中分享了对 AI 领域刚刚发生事件的看法，表达了对当前 AI 发展方向的思考
- **可信度**: 🟡 + 知名学者
- **链接**: https://garymarcus.substack.com/p/ais-black-friday
- **结论**: 教学中用于概念与行业实践连接
