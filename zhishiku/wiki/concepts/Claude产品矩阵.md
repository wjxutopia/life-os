---
title: "Claude 产品矩阵"
type: concept
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/The Founders Playbook]]"
    raw: "[[raw/articles/The founder's playbook Building an AI-native startup.md]]"
confidence: high
summary: "Anthropic 三种 Claude 产品界面（Chat/Cowork/Code）的选择标准和使用场景"
tags:
  - Claude
  - Anthropic
  - 产品
  - 工具选择
---

# Claude 产品矩阵

Anthropic 提供三种 Claude 界面，底层模型相同，区别在工作空间和集成深度。

## 三种界面

| 界面 | 定位 | 何时用 | 特征 |
|------|------|--------|------|
| **Chat** | 快速交互 | 问题、改写、快速脑暴 | 对话式、无需设置、app 内直接用 |
| **Claude Cowork** | 知识工作自动化 | 研究分析、成品文档、从文件和系统中构建 | 文件夹访问、connectors、Skills、定时运行 |
| **Claude Code** | Agentic 编程 | 写代码、测试、部署 | 代码库访问、diffs、git、开发环境 |

## 选择决策树

```
问题/改写/脑暴 → Chat
研究/分析/从多源生成文档 → Claude Cowork
写代码/测试/发布软件 → Claude Code
```

## 三者如何配合

三个工具不是替代关系，而是互相输入输出：

- Claude Code 构建产品 → Claude Cowork 构建公司运营
- Claude Cowork 的运营数据 → Claude 分析和决策
- Claude 的战略分析 → Claude Code 的构建方向

**效果**：小三团队能以 n 倍体量的方式运作。

## 与 [[wiki/concepts/脚本-Skill-Agent三层金字塔]] 的关系

| 三层金字塔 | Claude 产品 | 对应原因 |
|-----------|------------|---------|
| 脚本级 | Chat（快速单次） | 固定流程、低不确定性 |
| Skill 级 | Claude Cowork | 封装能力、定时执行、不需动态决策 |
| Agent 级 | Claude Code | 动态规划、多步推理、根据中间结果调整 |

两套框架从不同角度（工具选择原则 vs 产品功能设计）指向同一结论：**按任务不确定性和复杂度选择合适的层级，能下沉就下沉。**
