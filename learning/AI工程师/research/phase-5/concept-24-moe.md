# 概念24 — 混合专家模型 (MoE) · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20 训练流水线]] [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]] [[learning/AI工程师/concepts/25_图像生成.md|概念25 图像视频生成]]

---

## 查询记录

### 2026-06-04 — EMO：端到端预训练让专家模块化从数据中涌现
- **来源**: Hugging Face Blog（Allen AI）
- **类型**: 🏛 官方一手（研究机构 + HF 博客）
- **关键发现**: 核心创新是不依赖人类定义的路由先验，128 个专家通过文档级路由约束在预训练中自然形成领域专业化。仅需 12.5% 专家子集即可在特定任务上接近全模型性能。1B 活跃参数 / 14B 总参数 / 1T tokens 训练。与标准 MoE 的关键差异：文档级路由让同一文档的所有 token 走相同专家路径，鼓励专家学习连贯的领域知识，而非 token 级碎片化路由。
- **可信度**: 🟢 研究论文 + Hugging Face 官方博客
- **链接**: https://huggingface.co/blog/allenai/emo
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20 训练流水线]]
- **结论**: MoE 领域的方法论创新——从「人工设计专家分工」到「让数据决定专家分工」。教学中用于对比标准 MoE（token 级路由）和涌现式 MoE（文档级路由）的设计哲学差异。

### 2026-06-04 — DeepSeek V4 Pro：1.6T 总参 / 49B 活跃参数的 MoE 旗舰
- **来源**: Simon Willison 博客 + DeepSeek 官方 X（多源交叉）
- **类型**: 🏛 官方一手（模型已开源 + API 上线）
- **关键发现**: 1.6T 总参数 / 49B 活跃参数，是目前最大的开源权重 MoE 模型。Flash 版 284B 总参 / 13B 活跃参。采用混合稀疏注意力、流形约束超连接、FP4 专家权重等新架构特性。性能对标 GPT-5.4 和 Claude Opus 4.6。1M 上下文窗口。
- **可信度**: 🟢 开源模型 + 多源交叉验证
- **链接**: https://simonwillison.net/2026/Apr/24/deepseek-v4
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: MoE 在 2026 年的旗舰代表。教学中用于说明 MoE 的核心参数关系——总参数量大（1.6T）但每次推理实际计算量由活跃参数（49B）决定，这是 MoE 经济性的根源。

### 2026-06-04 — Step 3.7 Flash：196B MoE，KV-cache 仅为 DeepSeek 的 22%
- **来源**: X：阶跃星辰 StepFun (@StepFun_ai)
- **类型**: 🏛 官方一手
- **关键发现**: 196B MoE 架构，专为推理效率设计。核心创新：多矩阵分解注意力机制使 KV-cache 成本仅为 DeepSeek 同类模型的约 22%；注意力与 FFN 解耦技术实现硬件优化服务。Apache 2.0 许可，已通过 Fireworks AI 提供服务。
- **可信度**: 🟢 官方发布 + 第三方平台可用
- **链接**: https://x.com/StepFun_ai/status/2061655529731342402
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: MoE 推理优化的前沿——KV-cache 是长上下文推理的主要内存瓶颈，多矩阵分解注意力是解决这个问题的工程创新。教学中用于讨论 MoE 推理成本的实际约束。

### 2026-06-04 — KPop：用自适应 KL 散度掩码稳定 MoE 的强化学习训练
- **来源**: X：蚂蚁百灵 (@AntLingAGI)
- **类型**: 🟠 单一来源（X 发布）
- **关键发现**: 针对大规模 MoE 模型 RL 训练中的训练-推理不匹配问题，用二元 KL 散度自适应掩码替代固定比例掩码。无需修改基础设施或路由重放，纯 RL 训练使 Ring-2.6-1T 在 SWE-bench Verified 达 76+ 分。
- **可信度**: 🟡 X 发布，方法有论文级描述但未见正式论文
- **链接**: https://x.com/AntLingAGI/status/2059292063032918422
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20 训练流水线]]
- **结论**: MoE 训练的特有挑战——专家负载不均导致 RL 训练不稳定。KPop 提供了一个具体的解法，教学中用于说明「MoE 不是训完就完了，RL 阶段有独特的技术挑战」。

### 2026-06-04 — SenseNova-U1：A3B MoE + 完整训练代码开源
- **来源**: X：商汤 SenseTime (@SenseTime_AI)
- **类型**: 🏛 官方一手
- **关键发现**: 开源 A3B MoE 架构（约 3B 活跃参数）的完整训练代码，支持文本生成图像、图像编辑、交错生成、视觉理解等多模态任务统一训练。工程上支持混合并行、流式可恢复数据管线、环境变量配置、1x8 GPU 到多节点集群扩展。
- **可信度**: 🟢 开源代码可直接验证
- **链接**: https://x.com/SenseTime_AI/status/2059288013994406013
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20 训练流水线]] [[learning/AI工程师/concepts/25_图像生成.md|概念25 图像视频生成]]
- **结论**: MoE 训练工程化的最佳开源参考。教学中用于说明「训练一个 MoE 多模态模型需要什么工程基础设施」。

### 2026-06-04 — ds4：将 MoE 大模型装入个人电脑的 C 语言引擎
- **来源**: X：阿易 AI Notes (@AYi_AInotes)
- **类型**: 🟠 单一来源（X 转发）
- **关键发现**: Redis 创始人 Antirez 用几千行 C 代码为 DeepSeek V4 Flash 构建原生推理引擎。三项关键技术：MoE 专家不对称 2-bit 量化、KV Cache 移至高速 SSD、Apple Silicon Metal 原生优化。在 128GB MacBook Pro 上以 27 tok/s 流畅运行 1M 上下文模型。
- **可信度**: 🟡 X 转发，但 ds4 项目已开源可查
- **链接**: https://x.com/AYi_AInotes/status/2053121974734291359
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: MoE 部署的极端优化案例——不对称量化利用了 MoE 不同专家激活频率不同的特性。教学中用于说明 MoE 在推理端的优化空间远大于 Dense 模型。

### 2026-06-04 — Ling-2.6-1T：1 万亿参数的生产级 MoE
- **来源**: X：蚂蚁百灵 (@AntLingAGI)
- **类型**: 🏛 官方一手
- **关键发现**: 总参数 1T / 活跃参数 63B 的 MoE 模型，核心优化方向为「令牌效率」——无需冗长推理链即可保持强大智能。强调可靠的多步执行、低 token 开销、生产就绪的部署特性。通过 Novita Labs 提供官方推理体验。
- **可信度**: 🟢 模型已开源到 HuggingFace
- **链接**: https://x.com/AntLingAGI/status/2049910420782371163
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: 1T 参数级别 MoE 的生产级案例。教学中用于说明 MoE 的「总参数量 vs 推理成本」权衡——总参数可以很大，但活跃参数控制推理成本。

### 2026-06-04 — 腾讯混元 Hy3：快慢思维融合的 MoE 架构
- **来源**: X：腾讯混元 (@TencentHunyuan)
- **类型**: 🏛 官方一手
- **关键发现**: 融合快慢思维机制的 MoE 架构（Fast-Slow Thinking MoE），256K 上下文，专注于复杂智能体任务而非单纯追求基准分数。基于重建的预训练和 RL 基础设施，面向大规模应用的高成本效益设计。预览版免费期内 OpenRouter 多项指标第一。
- **可信度**: 🟢 官方发布 + 模型已上线
- **链接**: https://x.com/TencentHunyuan/status/2053771684482851255
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济]]
- **结论**: MoE 在架构设计上的新思路——不是所有专家都是同质的，可以把快思维专家和慢思维专家分开，让路由根据任务复杂度决定。教学中用于讨论 MoE 的专家异构化趋势。

### 2026-06-05 — Nex-N2-Pro 发布：基于 Qwen3.5 的 397B MoE 推理模型，性能达 GPT-5...
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2062549952266723493
- **类型**: 🟠 单一来源
- **关键发现**: neolab 推出 Nex-N2-Pro，基于 Qwen3.5-397B-A17B，总参数 397B 的 MoE 推理模型，支持 262K 上下文与多模态（VLM），性能达到 GPT-5.5 和 Claude Opus 4.7 级别；模型可自动调节推理深度，减少 30-50% 思考 token 且无性能折损，在 Terminal Bench 2.1、GDPVal、SWE-Verified 上取得 SOTA；擅长智能体编码、深度搜索和工具使用，兼容 Claude Code、Cursor 等工具；硅基流动已提供 T+0 支持，前两周免费使用
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/SiliconFlowAI/status/2062549952266723493
- **关联**: [[learning/AI工程师/concepts/05_参数是什么.md|concept-05-parameters]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]]
- **结论**: 教学中用于概念与行业实践连接
