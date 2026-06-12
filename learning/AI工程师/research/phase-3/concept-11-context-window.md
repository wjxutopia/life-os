# 概念11 -- 上下文窗口: 为什么有长度限制、为什么会忘 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/10_注意力机制.md|概念10]] [[learning/AI工程师/concepts/12_自回归生成.md|概念12]] [[learning/AI工程师/concepts/15_Context工程.md|概念15]]

---

## 查询记录

### 2026-04-25 -- DeepSeek V4 开启百万上下文普惠时代: 1M token 上下文窗口
- **来源**: IT之家 + https://www.ithome.com/0/942/955.htm
- **类型**: 🟡 权威二手
- **关键发现**: (1) DeepSeek V4 支持 100 万 token 超长上下文；(2) 采用新注意力机制降低计算和显存需求——长上下文不再是"能做但用不起"；(3) V4-Flash 以更低价格提供接近的推理能力
- **可信度**: 🟡 科技媒体报道
- **链接**: https://www.ithome.com/0/942/955.htm
- **关联**: [[learning/AI工程师/concepts/10_注意力机制.md|概念10]] [[learning/AI工程师/concepts/23_模型经济.md|概念23]]
- **结论**: 教学中用 DeepSeek V4 讨论"上下文窗口为什么曾经是瓶颈"——标准注意力的 O(n^2) 复杂度让长上下文计算代价高昂。从 128K 到 200K 到 1M，窗口扩展的背后是注意力机制的工程创新

### 2026-04-28 -- SpikingBrain2.0: 4M 上下文长度，10.13 倍加速，支持超千万 token
- **来源**: arXiv：cs.LG + https://arxiv.org/abs/2604.22575
- **类型**: 🟡 权威二手（学术论文）
- **关键发现**: (1) 4M 上下文长度下首次 token 生成加速 10.13 倍；(2) 支持超 1000 万 token 长序列；(3) 类脑脉冲架构的稀疏性天然适配长上下文——只有少量神经元同时激活
- **可信度**: 🟡 学术论文
- **链接**: https://arxiv.org/abs/2604.22575
- **关联**: [[learning/AI工程师/concepts/10_注意力机制.md|概念10]] [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用 SpikingBrain2.0 说明"上下文窗口可以非常大"——但代价是架构必须专门设计。脉冲神经网络的稀疏激活特性天然适合长序列，这是生物启发式计算的优势

### 2026-04-22 -- Sessa: 长上下文中的幂律记忆衰减
- **来源**: HuggingFace Daily Papers + https://arxiv.org/abs/2604.18580
- **类型**: 🟡 权威二手
- **关键发现**: (1) Sessa 实现幂律记忆衰减 O(l^{-beta})，衰减速度慢于 Transformer 与 Mamba 基线——意味着"忘得更慢"；(2) 灵活的选择性信息检索，包括影响力不随距离衰减的模式；(3) 在长上下文基准测试中最强性能
- **可信度**: 🟡 学术论文
- **链接**: https://arxiv.org/abs/2604.18580
- **关联**: [[learning/AI工程师/concepts/10_注意力机制.md|概念10]]
- **结论**: 教学中用 Sessa 的"记忆衰减"概念直观解释"为什么长上下文会忘"——Transformer 的注意力随距离衰减很快，Sessa 通过新架构减缓了这种衰减。这是概念 11 核心问题的直接解答

---

### 2026-06-04 — MiniMax M3 1M token 解码加速 15.6 倍
- **来源**: X：MiniMax (@MiniMax_AI) + https://x.com/MiniMax_AI/status/2062316914618388758
- **类型**: 🟠 单一来源
- **关键发现**: 15.6× faster decoding at 1M tokens 🔥 感谢 @FireworksAI_HQ 为 M3 提供推理支持
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/MiniMax_AI/status/2062316914618388758
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]] [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】Claude 4 上下文窗口精确型号与日期
- **来源**: Anthropic 官方、Morph、aimultiple.com
- **类型**: 🟢 多源交叉
- **关键发现**: (1) Claude Opus 4.6 和 Sonnet 4.6 1M token 上下文于 2026 年 3 月 13 日 GA；(2) Opus 4.6 MRCR v2 评分 76%，Sonnet 4.6 78.3%；(3) 竞品对标：GPT-4.1 1M 默认、Gemini 2.5 Pro 1M、Llama 4 Scout 10M（声称）、Magic LTM-2-Mini 100M
- **可信度**: 🟢 官方 + 多源验证
- **链接**: https://www.anthropic.com/
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|concept-21]]
- **结论**: 课程中"Claude 4 1M"表述正确但笼统，精确型号和 GA 日期可用于故事锚点细节增强