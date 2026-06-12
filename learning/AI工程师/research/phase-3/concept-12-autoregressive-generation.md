# 概念12 -- 自回归生成: 一个字一个字往外蹦的原理 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/10_注意力机制.md|概念10]] [[learning/AI工程师/concepts/11_上下文窗口.md|概念11]] [[learning/AI工程师/concepts/14_Prompt工程.md|概念14]] [[learning/AI工程师/concepts/21_推理机制.md|概念21]]

---

## 查询记录

### 2026-05-04 -- UCSD/Google DFlash: 扩散式推测解码突破自回归串行瓶颈
- **来源**: Google Developers Blog + https://developers.googleblog.com/supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion-style-speculative-decoding
- **类型**: 🏛 官方一手（Google 研究）
- **关键发现**: (1) DFlash 突破传统自回归草稿生成的序列性瓶颈——不逐个预测 token，而通过单次前向传播并行"绘制"整个候选 token 块；(2) TPU 上平均 3.13 倍推理加速，峰值接近 EAGLE-3 的两倍；(3) 已集成至 vLLM 生态系统
- **可信度**: 🟢 Google 官方研究发布
- **链接**: https://developers.googleblog.com/supercharging-llm-inference-on-google-tpus-achieving-3x-speedups-with-diffusion-style-speculative-decoding
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用 DFlash 对比"自回归 vs 扩散"——自回归 = 逐个写下一个字（串行），扩散 = 一次性画整段再精修（并行）。这是理解自回归生成局限性的最佳反例

### 2026-04-29 -- Apple LaDiR: 潜在扩散模型增强 LLM 文本推理，突破自回归限制
- **来源**: Apple Machine Learning Research + https://machinelearning.apple.com/research/ladir
- **类型**: 🏛 官方一手
- **关键发现**: (1) LaDiR 突破传统自回归解码的整体优化和多样化探索限制；(2) 通过扩散过程对潜在状态进行迭代细化，使模型能全局性重新审视和修正推理路径中的早期内容；(3) 自回归的固有问题：前面的 token 一旦生成就不可修改，后续 token 只能在此基础上继续
- **可信度**: 🟢 Apple 官方研究
- **链接**: https://machinelearning.apple.com/research/ladir
- **关联**: [[learning/AI工程师/concepts/22_温度与幻觉.md|概念22]] [[learning/AI工程师/concepts/32_推理模型.md|概念32]]
- **结论**: 教学中用 LaDiR 讲自回归的核心限制——"说出去的话泼出去的水"，前面的 token 一旦生成就无法回头修改。扩散模型可以"反复修改草稿"，这是两种生成范式的根本区别

### 2026-05-14 -- SenseNova-U1: 联合自回归与像素空间流匹配训练
- **来源**: X：商汤 SenseTime (@SenseTime_AI) + https://x.com/SenseTime_AI/status/2054446490420924558
- **类型**: 🏛 官方一手
- **关键发现**: (1) 原生多模态模型采用联合自回归与像素空间流匹配训练——文本用自回归生成，图像用扩散生成，同一模型内混合两种范式；(2) 六阶段训练方案 + RL 后训练 + 蒸馏
- **可信度**: 🟢 官方技术报告
- **链接**: https://x.com/SenseTime_AI/status/2054446490420924558
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33]]
- **结论**: 教学中用 SenseNova-U1 说明"自回归不是唯一选择"——原生多模态模型已经开始混合自回归和扩散两种生成范式，文本走自回归，图像走扩散，取各自之长

### 2026-05-24 -- NVIDIA Nemotron-Labs 扩散语言模型: 文本生成的"非自回归"路线
- **来源**: Hugging Face：Blog + https://huggingface.co/blog/nvidia/nemotron-labs-diffusion
- **类型**: 🟡 权威二手
- **关键发现**: (1) 扩散语言模型架构大幅提升文本生成速度，目标"光速级"生成；(2) 相比传统自回归模型在延迟和吞吐量方面有显著优势；(3) 代表文本生成的另一条技术路线
- **可信度**: 🟡 NVIDIA 官方博客，技术前瞻
- **链接**: https://huggingface.co/blog/nvidia/nemotron-labs-diffusion
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用 Nemotron 讨论"如果文本生成不用自回归会怎样"——扩散语言模型可能成为自回归的替代方案，但目前在质量和可控性上还有差距

---
