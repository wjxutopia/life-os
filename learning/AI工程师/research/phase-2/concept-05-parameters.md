# 概念05 -- 参数是什么: 70B 参数意味着什么 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/04_神经网络直觉.md|概念4]] [[learning/AI工程师/concepts/06_训练即调参数.md|概念6]] [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24]]

---

## 查询记录

### 2026-05-01 -- AntLingAGI 开源 Ling-2.6-1T: 万亿参数 MoE 模型
- **来源**: X：蚂蚁百灵 (@AntLingAGI) + https://x.com/AntLingAGI/status/2049910420782371163
- **类型**: 🏛 官方一手
- **关键发现**: (1) 总参数 1 万亿、激活参数 630 亿——MoE 架构下总参数量和激活参数量是两个完全不同的数字；(2) 核心优化方向为"令牌效率"；(3) 低令牌开销、可靠多步执行、生产就绪部署
- **可信度**: 🟢 官方一手数据
- **链接**: https://x.com/AntLingAGI/status/2049910420782371163
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24]]
- **结论**: 教学中用这个案例讲解"总参数 vs 激活参数"——1T 总参数但每次只激活 63B，这就是 MoE（概念 24）的核心：不是所有参数都同时工作

### 2026-04-25 -- DeepSeek V4 Pro: 1.6 万亿总参数，490 亿活跃参数
- **来源**: X：Artificial Analysis (@ArtificialAnlys) + https://x.com/ArtificialAnlys/status/2047547434809880611
- **类型**: 🟡 权威二手（第三方评测机构）
- **关键发现**: (1) 1.6 万亿总参数、490 亿活跃参数——迄今最大的开源权重模型；(2) 混合专家架构，上下文窗口 100 万 token；(3) 性能接近 GPT-5.4 等前沿闭源模型
- **可信度**: 🟡 第三方评测，数据可交叉验证
- **链接**: https://x.com/ArtificialAnlys/status/2047547434809880611
- **关联**: [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/24_MoE混合专家.md|概念24]]
- **结论**: DeepSeek V4 是讲解"参数规模"的最佳案例——1.6T vs 490B 的对比直观展示"大不等于全激活"

### 2026-05-13 -- Step Image Edit 2: 35 亿参数超越 5-6 倍大小的模型
- **来源**: X：阶跃星辰 StepFun (@StepFun_ai) + https://x.com/StepFun_ai/status/2054282965652471918
- **类型**: 🏛 官方一手
- **关键发现**: (1) 35 亿参数图像模型，在 KRIS-Bench 综合/事实/概念类别均排第一；(2) 性能超越参数量为其 5-6 倍的模型；(3) 说明参数数量不等于性能——架构设计、训练质量同样关键
- **可信度**: 🟢 官方一手数据
- **链接**: https://x.com/StepFun_ai/status/2054282965652471918
- **关联**: [[learning/AI工程师/concepts/04_神经网络直觉.md|概念4]]
- **结论**: 教学中用这个案例讲"参数多不等于能力强"——小模型通过更好的训练和架构可以超越大模型，破除"参数量崇拜"

---

### 2026-06-04 — Miso One 开源语音模型：8B 参数、110ms 延迟、一次语音克隆
- **来源**: X：Kim (@kimmonismus) + https://x.com/kimmonismus/status/2062210845308780639
- **类型**: 🟠 单一来源
- **关键发现**: Miso One 正式发布，一个 8B 参数的开源权重语音模型（TTS），旨在模拟真实人类朗读的温暖与节奏；它支持一次语音克隆（只需短样本），推理延迟仅 110ms；模型权重已开源至 GitHub，无需 API 即可自托管，音频数据不离开本地；演示已上线，可先试听再克隆仓库
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/kimmonismus/status/2062210845308780639
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-05 — Nex-N2-Pro 发布：基于 Qwen3.5 的 397B MoE 推理模型，性能达 GPT-5...
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2062549952266723493
- **类型**: 🟠 单一来源
- **关键发现**: neolab 推出 - **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】DeepSeek V4 Pro 精确架构规格
- **来源**: DeepSeek API Docs、NVIDIA NIM、HuggingFace
- **类型**: 🟢 多源交叉
- **关键发现**: 精确规格: 1.6T 总参数/49B 激活、384 个 routed experts（每 token 选 6 个）、61 层、7168 hidden size、128 attention heads、MIT 开源；V4 Pro Max SWE-bench Verified 80.6%
- **可信度**: 🟢 官方 API 可验证
- **链接**: https://api-docs.deepseek.com/
- **关联**: [[learning/AI工程师/concepts/24_MoE混合专家.md|concept-24-moe]]
- **结论**: 课程中参数已正确，此条目补充架构细节供后续备课
