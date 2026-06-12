# 概念20 — 训练流水线 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/21_推理机制.md|概念21 微调与对齐]] [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]] [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]

---

## 查询记录

### 2026-06-04 — Token Superposition Training：2-3倍预训练加速
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI)
- **类型**: 🟠 单一来源（X 转发）
- **关键发现**: NousResearch 发布 TST 方法，在不改变架构/优化器/分词器/数据的前提下实现 2-3 倍训练时间加速。核心：前 1/3 训练阶段让模型预测连续 token 包（输入嵌入平均 + 改进交叉熵损失），剩余时间正常训练。论文已公开。
- **可信度**: 🟡 方法有论文支撑，但仅有 X 转发，未直接验证
- **链接**: https://x.com/SiliconFlowAI/status/2054755824309076359
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]]
- **结论**: 预训练加速的实用案例。教学中用于说明「不改变模型架构也能大幅降本」——与 ERNIE 5.1 的 6% 成本形成互补论据。

### 2026-06-04 — ERNIE 5.1 预训练成本仅为对标模型的 6%
- **来源**: X：百度 Baidu (@Baidu_Inc)
- **类型**: 🏛 官方一手（百度官方 X）
- **关键发现**: ERNIE 5.1 总参数量压缩至前代约 1/3、激活参数约 1/2，预训练成本仅需对标模型约 6%，同时保持领先基础性能。Text Arena 全球排名第 13，中国实验室第一，法律领域排名第一。采用更轻量高效的架构。
- **可信度**: 🟡 官方自述，缺少第三方验证和详细技术报告
- **链接**: https://x.com/Baidu_Inc/status/2053009538769735774
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: 反常识数据点——「6% 成本达到同等性能」。教学中作为「训练效率存在数量级优化空间」的核心论据。

### 2026-06-04 — SenseNova-U1：六阶段训练方案全披露
- **来源**: X：商汤 SenseTime (@SenseTime_AI)
- **类型**: 🏛 官方一手（商汤官方 X）
- **关键发现**: 技术报告完整披露前沿原生多模态模型构建方法：原生多模态统一建模、无损视觉接口、联合自回归与像素空间流匹配训练、原生 MoE 骨干网络。提供六阶段训练方案 + RL 后训练 + 蒸馏的完整实践指南。开源版本 SenseNova-U1-A3B-MoT 仅激活 3B 参数。模型权重、代码、演示全开放。
- **可信度**: 🟢 技术报告 + 开源代码 + 模型权重三件套
- **链接**: https://x.com/SenseTime_AI/status/2054446490420924558
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]] [[learning/AI工程师/concepts/25_图像生成.md|概念25 图像视频生成]]
- **结论**: 训练流水线的完整教学案例——从预训练到 RL 后训练到蒸馏的全部阶段都有对应章节。可作为「一篇文章看懂完整训练流程」的推荐阅读。

### 2026-06-04 — EMO：端到端预训练涌现模块化 MoE
- **来源**: Hugging Face Blog（Allen AI）
- **类型**: 🏛 官方一手（HF 博客 + 研究机构）
- **关键发现**: 新型 MoE 通过端到端预训练让模块化结构从数据中自发涌现，无需人类先验定义。仅用 12.5% 专家子集即可保持接近全模型性能（8/128 experts）。1B 活跃参数、14B 总参数、1T tokens 训练。文档级路由约束鼓励专家自然形成领域专业化。
- **可信度**: 🟢 研究论文 + Hugging Face 官方博客
- **链接**: https://huggingface.co/blog/allenai/emo
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24 MoE]]
- **结论**: 反直觉发现——专家分工可以不靠人工设计，靠数据驱动自然涌现。教学中用于说明 MoE 训练的两种范式（预定义路由 vs 涌现路由）。

### 2026-06-04 — MiniCPM5-1B：端侧训练的极致效率
- **来源**: IT之家
- **类型**: 🟡 权威二手（科技媒体）
- **关键发现**: 面壁智能 1B 参数模型在 AA-Index 超越所有 2B 以下模型，比 3 个月前 Qwen3.5-2B 更优且参数减半。INT4 量化后权重仅 0.5GB，手机和浏览器可运行。Base Model 由自研训练框架 ForgeTrain 预训练完成。模型权重、训练数据集、部署方案全面开源。
- **可信度**: 🟡 媒体转述，但有开源验证
- **链接**: https://www.ithome.com/0/955/267.htm
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: 中文语境下的小模型训练案例。教学中用于说明「小模型可以通过更好的训练数据和框架超越大模型」——参数量不是唯一变量。

### 2026-06-04 — BitCPM-CANN：首个基于华为昇腾 NPU 全栈训练的 1.58-bit 模型
- **来源**: X：Rohan Paul (@rohanpaul_ai)
- **类型**: 🟠 单一来源（X 转发）
- **关键发现**: 全球首个完全基于华为昇腾 910B NPU 训练的开源 1.58 比特三元大模型。仅含三种权重状态（-1, 0, +1），内存占用比 BF16 降低约 6 倍。训练全栈（量化算子→框架）均在昇腾上原生构建，非简单移植。由 ModelBest、清华、OpenBMB 联合发布，覆盖 0.5B-7B 多个尺寸。
- **可信度**: 🟡 X 转发，但项目有具体开源仓库可查证
- **链接**: https://x.com/rohanpaul_ai/status/2057833050692800926
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: 中文语境 + 极端量化训练 + 国产硬件适配的三重案例。教学中用于说明「非 CUDA 生态下的训练可能性」和「量化不是推理专用，训练阶段也可用」。

### 2026-06-04 — RoundPipe：消费级多 GPU 训练流水线
- **来源**: HuggingFace Daily Papers (arXiv)
- **类型**: 🟡 权威二手（论文）
- **关键发现**: 在 8 块 RTX 4090 的消费级服务器上，对 1.7B-32B 模型的微调速度比最优基线快 1.48-2.16 倍。通过轮询式动态分配计算阶段打破权重绑定，实现接近零气泡的流水线。集成了优先级感知传输调度、细粒度事件同步与自动分层划分算法。
- **可信度**: 🟢 arXiv 论文
- **链接**: https://arxiv.org/abs/2604.27085
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: 消费级硬件做训练的生产力工具。教学中用于回答「没有 A100/H100 能不能做模型训练」——能，且有专门的优化方案。

### 2026-06-04 — UltraData：迄今最大开源中文预训练数据集
- **来源**: X：面壁智能 OpenBMB (@OpenBMB)
- **类型**: 🏛 官方一手（OpenBMB 官方 X）
- **关键发现**: 两个数据集：Ultra-FineWeb-L3（600B+ tokens，超 400B 英文 + 200B+ 中文，最大开源中文预训练合成数据）和 UltraData-SFT-2605（15M+ 样本，中国首个含思考与非思考标注的大规模 SFT 数据集）。基于 UltraData 训练了多款 SOTA 小模型并在 HuggingFace 趋势榜登顶。
- **可信度**: 🟢 数据集已开源可查
- **链接**: https://x.com/OpenBMB/status/2061432928492810535
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|概念21 微调与对齐]]
- **结论**: 数据工程在训练流水线中的关键地位——「数据质量比模型架构更重要」的具体例证。教学中用于讨论预训练数据 vs SFT 数据的区别和各自规模要求。

### 2026-06-04 — NVIDIA Research 在 CVPR 2026 发表三篇论文：规模化训练实现抓取、自动驾驶与...
- **来源**: NVIDIA AI Blog + https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training
- **类型**: 🏛 官方一手
- **关键发现**: NVIDIA Research 在 CVPR 2026 上发表三篇论文，展示规模化训练带来的泛化能力；GraspGen-X 是首个零样本抓取基础模型，基于 20 亿次模拟抓取训练，可为任意末端执行器生成抓取姿态；LCDrive 用紧凑潜在表示替代文本推理，让自动驾驶在嵌入式硬件上更快推理；NitroGen 基于 Isaac GR00T 架构，在大量虚拟环境中训练具身智能体
- **可信度**: 🟢 + 官方博客
- **链接**: https://blogs.nvidia.com/blog/cvpr-research-grasping-driving-agent-training
- **关联**: [[learning/AI工程师/concepts/04_神经网络直觉.md|concept-04-neural-networks]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — 超越聊天机器人的直接偏好优化
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/Dharma-AI/direct-preference-optimization-beyond-chatbots
- **类型**: 🏛 官方一手
- **关键发现**: Dharma-AI 在 Hugging Face 博客发文，探讨直接偏好优化（Direct Preference Optimization，DPO）在聊天机器人之外的更广泛应用场景
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/Dharma-AI/direct-preference-optimization-beyond-chatbots
- **关联**: [[learning/AI工程师/concepts/02_三种学习范式.md|concept-02-learning-paradigms]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Nemotron 预训练的任务种子合成问答生成
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/nvidia/task-seeded-sdg
- **类型**: 🏛 官方一手
- **关键发现**: 在 Nemotron-3 Nano 模型的 100B token 续训练实验中，任务种子合成数据生成（Task-Seeded SDG）使 MMLU-Pro 提升 1.8 分，平均代码提升 1.9 分，常识理解提升 1.6 分，GPQA 提升 11.1 分，数学；该流程利用 lm-eval-harness 中约 70 个公开任务（约 700 子任务）的训练集作为种子，生成新示例并补充推理和上下文，经过格式校验、去重和答案验证后得到精选合成数据集，用于 Nemotron Ultra 和 Super 训练
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/nvidia/task-seeded-sdg
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — Job Searcher
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/job-search-blog
- **类型**: 🏛 官方一手
- **关键发现**: Hugging Face 发布 Job Searcher，一个基于 AI 的求职搜索工具；用户上传简历并设定偏好后，系统使用教师模型 DeepSeek V4 Pro 生成 LinkedIn 搜索查询，通过 JobSpy 抓取职位，再对学生模型 Qwen3-8B（8B 参数）进行 LoRA 微调，对每个职位从技能匹配、经验相关性、教育背景、行业领域契；训练在 Modal 平台单张 A100 上完成；推理部署于 Hugging Face ZeroGPU Space，使用 llama.cpp 实现流式输出
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/job-search-blog
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13-embedding-retrieval]] [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]]
- **结论**: 教学中用于概念与行业实践连接
