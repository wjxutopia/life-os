# 概念09 -- 分词算法 BPE: Token 怎么来的 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/08_Token与嵌入空间.md|概念8]] [[learning/AI工程师/concepts/10_注意力机制.md|概念10]]

---

## 查询记录

### 2026-05-28 -- Perplexity 开源 Unigram 分词器，CPU 占用降低 5-6 倍
- **来源**: X：Perplexity (@perplexity_ai) + https://x.com/perplexity_ai/status/2059664738087469511
- **类型**: 🏛 官方一手
- **关键发现**: (1) 重新构建的 Unigram 分词器将 CPU 占用降低 5-6 倍；(2) 原因：小型重排序器和嵌入模型在 GPU 上运行时间仅个位数毫秒，CPU 分词成为总延迟的主要瓶颈；(3) 说明分词器性能直接影响推理延迟
- **可信度**: 🟢 官方开源发布
- **链接**: https://x.com/perplexity_ai/status/2059664738087469511
- **关联**: [[learning/AI工程师/concepts/08_Token与嵌入空间.md|概念8]] [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用这个案例说明"分词不是免费的"——BPE/Unigram 分词在文本预处理中发生在 CPU 上，当模型推理本身很快时，分词可能成为瓶颈。也引入 Unigram 作为 BPE 之外的另一种重要分词算法

### 2026-04-29 -- Opus 4.7 分词器分析: 成本普遍上涨 12-27%，短提示反而更便宜
- **来源**: X：OpenRouter (@OpenRouter) + https://x.com/OpenRouter/announcements/opus-47-tokenizer-analysis
- **类型**: 🟡 权威二手（API 网关方分析）
- **关键发现**: (1) Opus 4.7 的分词器变化导致成本增加 12-27%（长提示），但短提示成本效益更高；(2) 分词器直接影响 API 计费——同样的文本，不同分词器产生的 token 数量不同；(3) 说明了分词器选择的经济含义
- **可信度**: 🟡 OpenRouter 运营方一手数据分析
- **链接**: https://openrouter.ai/announcements/opus-47-tokenizer-analysis
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23]]
- **结论**: 教学中用这个案例直观说明"为什么分词器重要"——同样一段话，分词器 A 切成 100 个 token，分词器 B 切成 130 个 token，使用 API 时直接意味着 30% 的成本差异

### 2026-05-15 -- Token Superposition Training: 不改分词器，训练加速 2-3 倍
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2054755824309076359
- **类型**: 🟡 权威二手
- **关键发现**: (1) TST 明确"无需改变分词器"即可加速训练——说明分词器是独立的组件，可以被替换或保留；(2) 通过 token 打包策略在分词之后的嵌入层面做优化，而非改动分词本身
- **可信度**: 🟡 论文解读
- **链接**: https://x.com/SiliconFlowAI/status/2054755824309076359
- **关联**: [[learning/AI工程师/concepts/06_训练即调参数.md|概念6]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]
- **结论**: 教学中用 TST 讲清楚分词器在 pipeline 中的位置——文本 -> 分词器 -> tokens -> 嵌入 -> 模型训练。TST 在"嵌入"层做优化，分词器可以保持不变

---
