# 概念10 -- 注意力机制: Q/K/V 三角色 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/08_Token与嵌入空间.md|概念8]] [[learning/AI工程师/concepts/09_分词算法BPE.md|概念9]] [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/12_自回归生成.md|概念12]]

---

## 查询记录

### 2026-05-07 -- Stanford CS336: GQA 成为推理部署标配，局部与全局 attention 交替
- **来源**: X：Berry Xia (@berryxia) + https://x.com/berryxia/status/2052046098966220980
- **类型**: 🟡 权威二手
- **关键发现**: (1) GQA（Grouped Query Attention）已成为推理部署标配——相比 MHA 减少 KV cache 内存；(2) 局部与全局 attention 交替是处理长上下文的新趋势——全局 attention 保证理解，局部 attention 控制计算量；(3) QK norm 等技术被广泛使用以保障训练稳定
- **可信度**: 🟡 Stanford 课程内容，事实性高
- **链接**: https://x.com/berryxia/status/2052046098966220980
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|概念5]] [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用 GQA 讲解 Q/K/V 的工程优化——GQA 的核心思想是"多个 Q 头共享一组 K/V 头"，这是 Q/K/V 框架的直接应用。从 MHA 到 MQA 到 GQA 的演进，是用 Q/K/V 框架做工程取舍的完整案例

### 2026-04-22 -- Sessa: 将注意力机制置于循环反馈路径内
- **来源**: HuggingFace Daily Papers + https://arxiv.org/abs/2604.18580
- **类型**: 🟡 权威二手（学术论文）
- **关键发现**: (1) 提出新解码器架构，将注意力机制置于循环反馈路径内，构建多条基于注意力的历史信息传递路径；(2) 可实现幂律记忆衰减 O(l^{-beta})，衰减慢于 Transformer 与 Mamba 基线；(3) 在长上下文基准测试中最强性能，短上下文任务保持竞争力
- **可信度**: 🟡 学术论文
- **链接**: https://arxiv.org/abs/2604.18580
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]]
- **结论**: 教学中用 Sessa 讨论"注意力不只是 Transformer 的专利"——注意力机制可以和 SSM（Mamba）架构结合，产生新的混合架构。核心仍是 Q/K/V，但组织方式不同

### 2026-04-25 -- DeepSeek V4 采用全新注意力机制，显著降低计算和显存需求
- **来源**: IT之家 + https://www.ithome.com/0/942/955.htm
- **类型**: 🟡 权威二手（科技媒体）
- **关键发现**: (1) DeepSeek V4 采用全新的注意力机制——混合稀疏注意力；(2) 显著降低对计算和显存的需求；(3) 支持 100 万 token 上下文
- **可信度**: 🟡 科技媒体报道，细节有限
- **链接**: https://www.ithome.com/0/942/955.htm
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24]]
- **结论**: DeepSeek V4 是注意力机制工程化演进的实例——为了支持 1M 上下文，必须改进注意力机制的计算效率。标准的 QK^T 在 1M 长度下计算量不可接受

### 2026-04-28 -- SpikingBrain2.0: 双空间稀疏注意力，融合 Softmax 与线性注意力
- **来源**: arXiv：cs.LG + https://arxiv.org/abs/2604.22575
- **类型**: 🟡 权威二手（学术论文）
- **关键发现**: (1) 双空间稀疏注意力机制融合稀疏 Softmax 与线性注意力，优化长上下文效能平衡；(2) 4M 上下文长度下实现 10.13 倍首次 token 生成加速；(3) 支持超 1000 万 token 长序列
- **可信度**: 🟡 学术论文，实验可复现
- **链接**: https://arxiv.org/abs/2604.22575
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用 SpikingBrain2.0 讨论注意力的计算复杂度——标准注意力 O(n^2)，线性注意力 O(n)，而稀疏注意力在两者之间取平衡

---

### 2026-06-07 — OpenCV 5 发布：升级全新 DNN 引擎、原生支持大模型
- **来源**: IT之家（RSS） + https://www.ithome.com/0/960/969.htm
- **类型**: 🟡 权威二手
- **关键发现**: OpenCV 5 正式发布，采用基于图的 DNN 引擎，ONNX 算子覆盖率从 4.x 的不到 23% 提升至超 80%，原生支持 Transformer、视觉语言模型（VLM）和大语言模型（LLM）；其他更新包括：更好的 Python 集成与命名参数、更紧凑核心代码、清晰硬件加速层、原生 FP16/BF16、规范化 0D/1D 张量、扩展 3D 视觉及现代化文档；该库 GitHub 拥有超 86,000 stars，每日安装量超一百万次
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/960/969.htm
- **关联**: [[learning/AI工程师/concepts/04_神经网络直觉.md|concept-04-neural-networks]] [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]]
- **结论**: 教学中用于概念与行业实践连接
