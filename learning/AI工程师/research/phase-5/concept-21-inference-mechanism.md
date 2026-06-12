# 概念21 -- 推理时模型在做什么: forward pass、decoding、速度 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/10_注意力机制.md|概念10]] [[learning/AI工程师/concepts/12_自回归生成.md|概念12]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]

---

## 查询记录

### 2026-04-30 -- FlashQLA: 前向传播 2-3 倍加速，反向传播 2 倍加速
- **来源**: X：通义千问 / Qwen (@Alibaba_Qwen) + https://x.com/Alibaba_Qwen/status/2049462758211772663
- **类型**: 🏛 官方一手
- **关键发现**: (1) 基于 TileLang 的高性能线性注意力内核——前向传播 2-3 倍加速、反向传播 2 倍加速；(2) 核心技术：门控驱动片上计算与通信重叠、硬件友好代数重构；(3) 在个人设备上提升 Agent AI 性能——边缘推理场景优化
- **可信度**: 🟢 Qwen 官方技术分享
- **链接**: https://x.com/Alibaba_Qwen/status/2049462758211772663
- **关联**: [[learning/AI工程师/concepts/06_训练即调参数.md|概念6]] [[learning/AI工程师/concepts/10_注意力机制.md|概念10]]
- **结论**: 教学中用 FlashQLA 讲"forward pass 和 backward pass 分别做了什么"——forward = 输入流过网络产生输出（推理），backward = 从输出往回传梯度更新参数（训练）

### 2026-04-29 -- LMSYS P2P 权重传输: 万亿参数模型权重更新从 53 秒降到 7.2 秒
- **来源**: LMSYS：Blog + https://www.lmsys.org/blog/2026-04-29-p2p-update
- **类型**: 🏛 官方一手
- **关键发现**: (1) 基于 RDMA 的点对点权重更新机制——1T 参数 Kimi-K2 模型权重传输从 53 秒缩短至 7.2 秒（7 倍提速）；(2) 代价：每个训练等级需额外 32G CPU 内存副本；(3) 兼容所有主流开源模型
- **可信度**: 🟢 LMSYS 官方工程分享
- **链接**: https://www.lmsys.org/blog/2026-04-29-p2p-update
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|概念5]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]
- **结论**: 教学中用这个案例讲"推理服务器也需要更新权重"——模型权重不是只存一次。RL 训练中每次权重更新后推理服务器需要重新加载，1T 参数的传输本身就是工程瓶颈

### 2026-05-10 -- Redis 创始人用 C 语言引擎将 DeepSeek V4 装进个人电脑: 27 tok/s
- **来源**: X：阿易 AI Notes (@AYi_AInotes) + https://x.com/AYi_AInotes/status/2053121974734291359
- **类型**: 🟠 单一来源（社区项目）
- **关键发现**: (1) ds4 引擎仅用几千行 C 代码在 128GB MacBook Pro 上运行 DeepSeek V4 Flash（1M 上下文）；(2) 三项核心技术：非对称 2-bit 量化、KV Cache 移至高速 SSD、Apple Silicon Metal 原生优化；(3) 实测 27 tok/s——将依赖云端 GPU 集群的前沿 AI 能力 democratize 至个人设备
- **可信度**: 🟠 社区项目，但技术细节清晰可验证
- **链接**: https://x.com/AYi_AInotes/status/2053121974734291359
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24]]
- **结论**: 教学中用 ds4 讲"推理到底消耗什么"——量化降低精度需求、KV Cache 用 SSD 替代 GPU 显存、Metal 用 GPU 加速计算。推理的瓶颈依次是：显存 > 计算 > 带宽

### 2026-05-02 -- Apple 强化智能体: 推理时反馈嵌入工具调用循环
- **来源**: Apple Machine Learning Research + https://machinelearning.apple.com/research/reinforced-agent-inference-feedback
- **类型**: 🏛 官方一手（ACL 2026 接收）
- **关键发现**: (1) 评审员 Agent 在推理时对主 Agent 决策轨迹进行即时评估——不是训练时调整，而是推理时实时干预；(2) 突破了传统"训练固定、推理执行"的二分法——推理时也可以做优化
- **可信度**: 🟢 Apple 官方研究
- **链接**: https://machinelearning.apple.com/research/reinforced-agent-inference-feedback
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|概念18]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]
- **结论**: 教学中用这个案例讨论"推理时还能做什么"——传统观点认为推理就是固定的 forward pass，但现代 Agent 系统中推理时可以动态调整策略、调用外部评审者、甚至自我纠正。推理不再是"只读"的

---

### 2026-06-04 — MiniMax M3 1M token 解码加速 15.6 倍
- **来源**: X：MiniMax (@MiniMax_AI) + https://x.com/MiniMax_AI/status/2062316914618388758
- **类型**: 🟠 单一来源
- **关键发现**: 15.6× faster decoding at 1M tokens 🔥 感谢 @FireworksAI_HQ 为 M3 提供推理支持
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/MiniMax_AI/status/2062316914618388758
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|concept-11-context-window]] [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Miso One 开源语音模型：8B 参数、110ms 延迟、一次语音克隆
- **来源**: X：Kim (@kimmonismus) + https://x.com/kimmonismus/status/2062210845308780639
- **类型**: 🟠 单一来源
- **关键发现**: Miso One 正式发布，一个 8B 参数的开源权重语音模型（TTS），旨在模拟真实人类朗读的温暖与节奏；它支持一次语音克隆（只需短样本），推理延迟仅 110ms；模型权重已开源至 GitHub，无需 API 即可自托管，音频数据不离开本地；演示已上线，可先试听再克隆仓库
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/kimmonismus/status/2062210845308780639
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|concept-05-parameters]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — NVIDIA Nemotron 3 Ultra 为长时间运行的智能体带来更快、更高效的推理能力
- **来源**: NVIDIA Technical Blog（开发者技术博客 · RSS） + https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA 发布 Nemotron 3 Ultra 模型，专为长时间运行的 AI 智能体设计；该模型能够在多轮对话中保持上下文、调用工具、调用子智能体，并高效处理复杂工作流；随着多智能体协作导致模型 token 数量快速增长，Nemotron 3 Ultra 通过优化推理流程显著提升速度并降低计算成本，使长期运行的智能体任务更加可行
- **可信度**: 🟢 + 官方博客
- **链接**: https://developer.nvidia.com/blog/nvidia-nemotron-3-ultra-powers-faster-more-efficient-reasoning-for-long-running-agents
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — OpenCV 5 发布：升级全新 DNN 引擎、原生支持大模型
- **来源**: IT之家（RSS） + https://www.ithome.com/0/960/969.htm
- **类型**: 🟡 权威二手
- **关键发现**: OpenCV 5 正式发布，采用基于图的 DNN 引擎，ONNX 算子覆盖率从 4.x 的不到 23% 提升至超 80%，原生支持 Transformer、视觉语言模型（VLM）和大语言模型（LLM）；其他更新包括：更好的 Python 集成与命名参数、更紧凑核心代码、清晰硬件加速层、原生 FP16/BF16、规范化 0D/1D 张量、扩展 3D 视觉及现代化文档；该库 GitHub 拥有超 86,000 stars，每日安装量超一百万次
- **可信度**: 🟡 + 知名科技媒体
- **链接**: https://www.ithome.com/0/960/969.htm
- **关联**: [[learning/AI工程师/concepts/04_神经网络直觉.md|concept-04-neural-networks]] [[learning/AI工程师/concepts/10_注意力机制.md|concept-10-attention-mechanism]]
- **结论**: 教学中用于概念与行业实践连接
