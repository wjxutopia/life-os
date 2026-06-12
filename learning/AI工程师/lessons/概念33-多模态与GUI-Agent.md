---
aliases:
  - "多模态与GUI-Agent"
---
# 概念 33 — 原生多模态 + GUI Agent

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：反常识/认知冲突** ✅ 默认

传统多模态：先训练一个图像模型（如 CLIP 图像编码器），再训练一个文本模型（如 LLM），然后用一个"适配器"把两者连起来。三个组件独立训练，适配器负责翻译。

原生多模态：同一个 Transformer 同时处理文本 token 和图像 patch——同一套注意力机制在文本和图像之间自由操作。文本的"猫"和图像的"猫"在同一个向量空间中。

本质差异：传统多模态 = 两个模型 + 翻译层；原生多模态 = 一个模型，多语言（文本语、图像语、音频语）。

> 故事方向：用"同声传译 vs 母语对话"类比——传统多模态需要翻译器在两种模态之间转换，原生多模态像一个人同时会说多种语言，在语言之间自由切换。

**选项 B：数据震撼**

GUI Agent / Computer Use：API Agent（毫秒级执行但需要系统开放 API）vs Computer Use Agent（零集成成本可操作任何 GUI，但受 UI 变化影响）。Anthropic 2026 年 3 月 Claude Computer Use 桌面版——通过截图理解屏幕、自主操作鼠标键盘。

端侧方案 Mano-P：58.2% OSWorld 全球第一——屏幕截图完全不出设备，本地推理。

> 故事方向：API Agent vs Computer Use Agent 的全面对比——速度/可靠性/兼容性/安全性四个维度。

**选项 C：哲学争议**

港大黄超 2026 年判断：CLI 可能才是真正 AI 原生的 Computer Use 方式——不是让 AI 适应人类工具（GUI），而是让数字世界说 AI 的语言（CLI/API）。

这个观点动摇了整个 GUI Agent 方向的前提——我们是在教 AI 用人类的软件，还是应该为 AI 重新设计软件？

> 故事方向：CLI vs GUI 的哲学辩论——双方论据、各自的适用场景、对 AI 工程师就业的意味。

---

## 一句话总结

原生多模态 = 同一个 Transformer 同时处理文本/图像/音频——共享表征空间，同一套注意力机制。GUI Agent = 通过视觉感知直接操作图形界面的 Agent——截图→理解→动作序列→执行→观察。哲学争议：CLI 可能才是真正 AI 原生的交互方式——不是教 AI 用 GUI，是为 AI 设计 CLI。

---

## 核心概念

### 传统多模态 vs 原生多模态

**传统多模态**：图像编码器（如 ViT）+ 文本编码器（如 LLM）+ 适配器。图像和文本在通过适配器之前活在各自的向量空间里。"翻译"过程可能丢失语义。

**原生多模态**：同一套参数同时处理所有模态。图像被切成 patch，像文本 token 一样输入 Transformer。文本 token 和图像 patch 在同一个注意力计算中自由交互——"猫"这个 token 可以直接关注"猫的图片 patch"。

核心优势：跨模态推理不需要"翻译"→模态之间的信息传递没有损耗→模型可以捕捉更细微的跨模态关联。

### GUI Agent / Computer Use

两个方向：

**API Agent**：通过目标系统开放的 API 操作。毫秒级执行、权限边界清晰、不依赖 UI 稳定性。缺点：需要系统配合——没 API 的系统无法操作。

**Computer Use Agent**：截图→视觉理解（识别按钮/输入框/菜单）→结构化动作序列（点击/键入/拖拽）→执行→观察结果→调整。零集成成本，任何有 GUI 的软件都能操作（包括遗留系统）。缺点：受 UI 变化影响、速度慢（取决于视觉推理速度）。

能力链：`截图 → 视觉理解 → 动作规划 → 执行 → 结果验证 → 调整`

### 三大生产级 Computer Use 模型（来自 AI Engineering Phase 14.21）

2026 年三个产品化 Computer Use 模型，全部基于视觉，全部执行不可信输入合约：

| | Claude Computer Use | OpenAI CUA/Operator | Gemini 2.5 Computer Use |
|---|---|---|---|
| 发布时间 | 2024-10 | 2025-01（2025-07并入 ChatGPT Agent mode） | 2025-10 |
| 技术路线 | 视觉输入→键盘/鼠标输出。不依赖 OS 无障碍 API——Claude 通过像素计数定位，坐标分辨率无关 | GPT-4o variant + GUI 交互 RL 训练 | 仅浏览器（13 种操作） |
| 基准 | — | OSWorld 38.1%, WebArena 58.1%, WebVoyager 87% | ~70% Online-Mind2Web |
| 延迟 | 中等 | 中等 | 三者最低 |
| 安全 | 文档显式声明：仅用户直接指令算权限 | 同 | **每步安全服务**：执行前评估每个动作，拒绝不安全的 |
| 适用 | 最强桌面支持，Ubuntu/Linux 自动化 | ChatGPT 集成，消费者面容易部署 | 仅浏览器，延迟最低 |

**共享合约**：三个模型都将截图/DOM文本/工具输出/PDF/任何检索内容视为**不可信**。防御模式已收敛：每步安全分类器 → 导航白名单 → 敏感操作 HITL 确认 → 内容捕获到外部存储。

### 选型决策

- Claude Computer Use — 最丰富的桌面支持，Ubuntu/Linux 自动化首选
- OpenAI CUA — ChatGPT 集成路径，消费者应用最快上线
- Gemini 2.5 Computer Use — 浏览器限定 + 最低延迟 + 每步安全内置

### CLI 才是 AI 原生的交互方式？

"不是让 AI 适应人类工具，而是让数字世界说 AI 的语言"——这个观点正在影响 Agent 工具链的设计方向：

- 与其教 Agent 操作复杂的 Web 后台 → 给 Agent 一个 CLI
- 与其教 Agent 在 Excel 里拖拽 → 给 Agent 一个 DataFrame API
- 与其教 Agent 理解 GUI 布局 → 让 GUI 暴露结构化的交互描述（如 WebMCP）

这个趋势对 AI 工程师的意味：未来不仅需要"为人类设计界面"的技能，还需要"为 Agent 设计接口"的技能——API-first、CLI-first 的设计哲学。

---

## 故事锚点

2023 年，GPT-4V 发布——人们第一次看到 LLM"看懂了图片"。但它是传统多模态：一个图像编码器把图片转成特征，LLM 读取这些特征并生成回答。两个模型，中间有个"翻译层"。

2024 年，Gemini 发布——Google 声称它是"原生多模态"。文本、图像、音频、视频——同一个模型从零开始训练，不使用独立的编码器。跨模态能力明显更强。

2025-2026 年，GUI Agent 成为原生多模态的关键落地场景。Anthropic 的 Computer Use 让 Claude 能操作任何桌面软件——截图分析屏幕、规划鼠标键盘操作、执行并观察结果。端侧方案 Mano-P 更进一步——在本地设备上完成所有推理，截图不出设备。

也是 2026 年，港大黄超提出了一个"不合时宜"的观点：我们可能走错了方向。CLI，不是 GUI，才是 AI 原生的交互方式。让 AI 适应人类工具（GUI、鼠标、按钮）就像让人类学习机器语言——本末倒置了。应该反过来，为 AI 重新设计接口。 [来源: dive-into-llms Ch9 + 研究缓存 concept-33]

---

## 常识纠正

- **"原生多模态 = 能看图片的 LLM"** → 区别在架构——是"两个模型+适配器"还是"一个模型同时训所有模态"。后者在跨模态推理上优势明显。
- **"GUI Agent 会取代 API"** → GUI Agent 是 API 不可用时的备选方案。如果系统有 API，API 永远更快更可靠。
- **"CLI 是退步"** → 对 AI 来说 CLI 是更自然的交互方式——文本是 AI 的原生语言。为 AI 设计的接口应优先考虑 CLI/API，GUI 是给人类用的。

---

## 回连

- 概念 8（Token 与嵌入空间）— 原生多模态中图像 patch 和文本 token 共享向量空间
- 概念 10（注意力机制）— 同一套注意力在文本和图像之间自由操作
- 概念 29（AI 编程 Agent）— CLI vs GUI 的设计哲学贯穿 AI 编程工具和 GUI Agent

---

## 来源

- dive-into-llms Ch9 "多模态"
- AI Engineering Phase 14.21 "Computer Use" — Claude/OpenAI CUA/Gemini 三模型对比、共享不可信输入合约
- 研究缓存 concept-33-multimodal-gui.md（9 条，2026-06-07）
- agentic-design-patterns 附录 B "AI Agentic Interactions"

## 关联概念
- [[learning/AI工程师/lessons/概念33-多模态与GUI-Agent.md|多模态与GUI-Agent]]
