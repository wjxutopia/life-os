# 概念07 -- 损失函数: 模型怎么知道自己错了 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/06_训练即调参数.md|概念6]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]

---

## 查询记录

> 损失函数属于基础概念，日报中几乎无直接讨论。以下为涉及交叉熵损失改进的唯一条目。

### 2026-05-15 -- Token Superposition Training: 改进的交叉熵损失用于 token 包预测
- **来源**: X：硅基流动 SiliconFlow (@SiliconFlowAI) + https://x.com/SiliconFlowAI/status/2054755824309076359
- **类型**: 🟡 权威二手（论文解读）
- **关键发现**: (1) TST 对输入嵌入做平均后使用改进的交叉熵损失预测下一个 token 包；(2) 后 2/3 训练恢复标准 next-token 预测和标准交叉熵损失；(3) 说明损失函数不是固定不变的——可以根据训练策略调整
- **可信度**: 🟡 NousResearch 论文，方法论清晰
- **链接**: https://x.com/SiliconFlowAI/status/2054755824309076359
- **关联**: [[learning/AI工程师/concepts/06_训练即调参数.md|概念6]] [[learning/AI工程师/concepts/09_分词算法BPE.md|概念9]] [[learning/AI工程师/concepts/20_训练流水线.md|概念20]]
- **结论**: 教学中用 TST 的"改进交叉熵损失"作为案例讨论：损失函数定义了"什么叫对、什么叫错"——当训练目标从"预测下一个 token"变为"预测下一个 token 包"时，损失函数也需要相应调整。这是概念 7（MSE/交叉熵）在实战中的变体

---
