# 概念02 -- 三种学习范式: 监督/无监督/强化学习 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/01_AI全景定位.md|概念1]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]

---

## 查询记录

> 日报中多为"RL 训练过的模型"类条目，较少直接讨论学习范式本身。以下为有一定教学价值的条目。

### 2026-05-02 -- 强化学习双刃剑效应：已知领域提升性能，未知领域易致模型幻觉
- **来源**: X：Francois Chollet (@fchollet) + https://x.com/fchollet/status/2050300365942493547
- **类型**: 🏛 官方一手（Keras 创始人，ARC 基准作者）
- **关键发现**: (1) RL 在已知领域提升性能，但在未知领域模型可能产生幻觉——误以为在执行训练过的其他任务；(2) GPT-5.5 在 ARC AGI 3 得分仅 0.43%，与 Claude 4.6、Gemini 3.1 相近；(3) 失败原因：局部效应正确但世界模型错误、抽象层级不当
- **可信度**: 🟢 领域权威一手分析
- **链接**: https://x.com/fchollet/status/2050300365942493547
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20]] [[learning/AI工程师/concepts/22_温度与幻觉.md|概念22]]
- **结论**: 教学中用这个案例讲解 RL 的本质局限——RL 优化的是"在训练分布上的奖励"，不保证分布外泛化。这是监督/无监督/强化学习三者区别的最佳切入案例

### 2026-05-09 -- 物理 AGI 路线图：视频世界模型作为第二预训练范式
- **来源**: X：Jim Fan (@DrJimFan) + https://x.com/DrJimFan/status/2052758642781487237
- **类型**: 🏛 官方一手（NVIDIA 具身智能负责人）
- **关键发现**: (1) 提出 LLM 成功路径的直接类比：视频世界模型作为"第二预训练范式"(自监督学习)；(2) 物理强化学习"bridging the last mile"；(3) 预测物理 AGI 的实现比预期更近
- **可信度**: 🟢 领域权威一手观点
- **链接**: https://x.com/DrJimFan/status/2052758642781487237
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|概念20]] [[learning/AI工程师/concepts/26_视频生成.md|概念26]]
- **结论**: Jim Fan 将三种范式映射到机器人学习：自监督预训练(视频世界模型) + 监督微调(行为克隆) + 强化学习(last mile)。这是三种范式在具身智能中的实战映射

### 2026-04-25 -- 能动世界建模：能力层级 x 法则体系
- **来源**: HuggingFace Daily Papers + https://arxiv.org/abs/2604.22748
- **类型**: 🟡 权威二手（论文综述）
- **关键发现**: (1) 提出二维分类框架——能力层级(L1预测器/L2模拟器/L3演化器) x 法则体系(物理/数字/社会/科学)；(2) 综合分析 400+ 工作和 100+ 系统，涉及基于模型的 RL、视频生成、网络智能体；(3) 从被动预测到模拟再到重塑环境的演进路径
- **可信度**: 🟡 学术综述，覆盖面广
- **链接**: https://arxiv.org/abs/2604.22748
- **关联**: [[learning/AI工程师/concepts/03_为什么AI爆发.md|概念3]] [[learning/AI工程师/concepts/26_视频生成.md|概念26]]
- **结论**: 这篇综述展示了 RL 的学习范式如何从简单预测进化到复杂世界建模——教学中可用"L1->L2->L3"讲清楚 RL 的能力梯度

---

### 2026-06-04 — 超越聊天机器人的直接偏好优化
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/Dharma-AI/direct-preference-optimization-beyond-chatbots
- **类型**: 🏛 官方一手
- **关键发现**: Dharma-AI 在 Hugging Face 博客发文，探讨直接偏好优化（Direct Preference Optimization，DPO）在聊天机器人之外的更广泛应用场景
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/Dharma-AI/direct-preference-optimization-beyond-chatbots
- **关联**: [[learning/AI工程师/concepts/20_训练流水线.md|concept-20-training-pipeline]]
- **结论**: 教学中用于概念与行业实践连接
