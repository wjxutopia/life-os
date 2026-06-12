# 概念04 -- 神经网络的直觉: 不是大脑，是函数拟合器 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/05_参数是什么.md|概念5]] [[learning/AI工程师/concepts/06_训练即调参数.md|概念6]] [[learning/AI工程师/concepts/07_损失函数.md|概念7]]

---

## 查询记录

> 神经网络直觉属于基础概念，日报中几乎无直接讨论。以下为涉及架构组件（激活函数、归一化、注意力头配置）的条目，可作为"什么是神经网络的层和组件"的教学案例。

### 2026-05-07 -- Stanford CS336: 2026 年开源 LLM 默认架构模板，90% 设计已收敛
- **来源**: X：Berry Xia (@berryxia) + https://x.com/berryxia/status/2052046098966220980
- **类型**: 🟡 权威二手（Stanford 课程内容转载）
- **关键发现**: (1) 架构普遍采用 pre-norm、RMS Norm、无偏置、SwiGLU/GeGLU 激活函数、RoPE 位置编码；(2) FFN 维度比例、注意力头配置、模型纵横比等超参数已成惯例；(3) GQA 成为推理部署标配，局部与全局 attention 交替处理长上下文；(4) Z-loss、QK norm 保障训练稳定
- **可信度**: 🟡 Stanford 课程内容，事实性高
- **链接**: https://x.com/berryxia/status/2052046098966220980
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|概念5]] [[learning/AI工程师/concepts/10_注意力机制.md|概念10]] [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]]
- **结论**: 教学中用这份"默认模板"说明神经网络设计的工程化成熟度——从"神秘的黑箱"到"有标准配方可套用"，直观展示激活函数、归一化层、注意力头等组件如何组合成完整网络

---

### 2026-06-04 — NVIDIA Research 在 CVPR 2026 发表三篇论文：规模化训练实现抓取、自动驾驶与...
- **来源**: NVIDIA AI Blog + https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA Research 在 CVPR 2026 上发表三篇论文，展示规模化训练带来的泛化能力；GraspGen-X 是首个零样本抓取基础模型，基于 20 亿次模拟抓取训练，可为任意末端执行器生成抓取姿态；LCDrive 用紧凑潜在表示替代文本推理，让自动驾驶在嵌入式硬件上更快推理；NitroGen 基于 Isaac GR00T 架构，在大量虚拟环境中训练具身智能体
- **可信度**: 🟢 + 官方博客
- **链接**: https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|concept-20-training-pipeline]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — OpenCV 5 发布：升级全新 DNN 引擎、原生支持大模型
- **来源**: IT之家（RSS） + https://www.ithome.com/0/960/969.htm
- **类型**: 🟡 权威二手
- **关键发现**: OpenCV 5 正式发布，采用基于图的 DNN 引擎，ONNX 算子覆盖率从 4.x 的不到 23% 提升至超 80%，原生支持 Transformer、视觉语言模型（VLM）和大语言模型（LLM）；其他更新包括：更好的 Python 集成与命名参数、更紧凑核心代码、清晰硬件加速层、原生 FP16/BF16、规范化 0D/1D 张量、扩展 3D 视觉及现代化文档；该库 GitHub 拥有超 86,000 stars，每日安装量超一百万次
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/960/969.htm
- **关联**: [[learning/AI工程师/concepts/10_注意力机制.md|concept-10-attention-mechanism]] [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 阶跃首席科学家张祥雨合著论文 ResNet 获 CVPR 2026 「时间检验奖」
- **来源**: 公众号：阶跃星辰（Step） + https://mp.weixin.qq.com/s?__biz=MzkyNTYxNzg5Mg%3D%3D&mid=2247487873&idx=1&sn=48534d3e883573c603a58e114cbe8709
- **类型**: 🟠 单一来源
- **关键发现**: 阶跃首席科学家张祥雨合著论文 ResNet 获 CVPR 2026 「时间检验奖」
- **可信度**: 🟠 + 企业公众号
- **链接**: https://mp.weixin.qq.com/s?__biz=MzkyNTYxNzg5Mg%3D%3D&mid=2247487873&idx=1&sn=48534d3e883573c603a58e114cbe8709
- **结论**: 教学中用于概念与行业实践连接
