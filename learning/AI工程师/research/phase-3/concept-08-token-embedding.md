# 概念08 -- Token 与嵌入空间: 语言的最小单位 + 语义空间直觉 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/09_分词算法BPE.md|概念9]] [[learning/AI工程师/concepts/13_Embedding与向量检索.md|概念13]]

---

## 查询记录

> Token 与嵌入空间的基础概念在日报中罕有直接讨论。以下为涉及统一嵌入空间的唯一条目。

### 2026-04-30 -- Gemini Embedding 2: 文本/图像/视频/音频映射到同一语义空间
- **来源**: Google Developers Blog + https://developers.googleblog.com/building-with-gemini-embedding-2
- **类型**: 🏛 官方一手
- **关键发现**: (1) 统一嵌入模型将文本、图像、视频、音频和文档映射到同一语义空间——不同模态的数据在向量空间中可以直接比较；(2) 支持超 100 种语言；(3) 提供任务特定前缀和 Matryoshka 降维等特性
- **可信度**: 🟢 官方产品发布
- **链接**: https://developers.googleblog.com/building-with-gemini-embedding-2
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|概念13]] [[learning/AI工程师/concepts/16_RAG.md|概念16]]
- **结论**: 教学中用 Gemini Embedding 2 直观展示"语义空间"——文本的"狗"和图片的"狗"在向量空间中距离很近，与"猫"稍远，与"股市暴跌"极远。这是概念 8 嵌入空间直觉的最佳可视化案例

---
