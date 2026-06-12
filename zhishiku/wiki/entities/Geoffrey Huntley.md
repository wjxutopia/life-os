---
title: "Geoffrey Huntley"
type: entity
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-DeepSeek]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告DeepSeek.md]]"
confidence: low
summary: "澳大利亚开发者，Ralph Loop 创始人，用一行 Bash 无限循环驱动 AI 自主编程，被认为是 Loop Engineering 运动的草根起点"
tags:
  - 人物
  - AI工程化
  - 开源
---

# Geoffrey Huntley

**角色**：开发者 / 草根创新者
**国籍**：澳大利亚
**关联概念**：[[wiki/concepts/Ralph Loop]] | [[wiki/concepts/Loop Engineering]]

## 核心贡献

### Ralph Loop（2024 年底 - 2025 年）

Huntley 在深夜实验中创建了 Ralph Loop——一行 Bash 代码的无限循环：

```bash
while :; do cat PROMPT.md | agent; done
```

核心理念：
1. **状态持久化在代码库中而非模型上下文中**——agent 重启不丢失信息
2. **完成条件由外部工具（测试、lint）决定**——模型自述不算，测试通过才算

这两个原则后来成为 Loop Engineering 的基石。详见 [[wiki/concepts/Ralph Loop]]。

### Cursed 编程语言（2025 年 9 月）

Huntley 用 Ralph Loop 从头构建了完整的编程语言 Cursed——所有关键字使用 Gen Z 俚语（`slay` 代替 `func`，`sus` 代替 `var`），包含自举编译器。整个项目从语言设计到词法/语法分析到代码生成，全部由 Ralph Loop 自主完成，Huntley 只写了初始 prompt 和验证标准。

这证明了 agent 自主循环可以处理从零构建复杂系统的任务，而不仅是代码补全级别的辅助。

## 历史地位

Huntley 的历史角色特殊：他不是大厂研究员，没有学术论文，用的技术极其简单（Bash + Claude API）。但他的工作触发了一条"草根实践 → 社区裂变 → 理论回收 → 大厂产品化"的创新路径——Loop Engineering 在 2026 年 6 月成为全球技术热点，起点就是 Huntley 的深夜实验。

---

> ⚠️ **confidence: low**。Huntley 的背景信息来自 AI 生成的二级源转述，未经过独立事实核查。Huntley 的博客、GitHub 和公开演讲录像应作为一级溯源目标。
