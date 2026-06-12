---
title: "OpenAI Codex"
type: entity
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-Kimi]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告kimi.md]]"
confidence: medium
summary: "OpenAI 在 2025 年底推出的 AI 编程工具套件，包括 CLI/Cloud/App 三种形态，从设计之初就原生支持完整 Loop Engineering 工作流"
tags:
  - 工具
  - AI编程
  - OpenAI
  - Loop Engineering
---

# OpenAI Codex

**类型**：AI 编程工具套件（CLI + Cloud + App）
**所属公司**：OpenAI
**基座模型**：GPT-5.3-Codex
**关联概念**：[[wiki/concepts/Loop Engineering]]

## 产品形态

Codex 提供三种产品形态，覆盖不同使用场景：

| 形态 | 用途 |
|------|------|
| **Codex CLI** | 命令行 Agent，开源，仓库级代码操作 |
| **Codex Cloud** | 云端执行环境，支持 Automations tab |
| **Codex App** | 桌面应用，完整 Loop Engineering 工作流 |

与 Claude Code 不同，Codex 从设计之初就被定位为 Loop Engineering 的"原生居民"——其 CLI、Cloud、App 三形态覆盖了从终端自动化到桌面交互的完整场景。

## Loop Engineering 能力

- 支持完整的 Automations 功能（定时任务面板）
- Cloud 环境原生支持 Worktrees 和并行 Agent
- 与 ChatGPT 和 Atlas 浏览器整合为"超级应用"
- MCP 协议支持

## 市场表现

- 周活 160 万+（2026 年初公布，后被报道达 300 万）
- CLI 开源，GitHub 65K Star
- 在 Claude Code"降智"争议期间使用量"两周暴涨 10 倍"
- ChatGPT+ 订阅 $20/月，API 按量计费

## 短板

- 成本高，工作流纪律要求高
- 作为相对较新的产品，企业成熟度待验证
- 与 OpenAI 其他产品的整合仍在进行中
- 长期口碑有待观察（相比 Claude Code，社区讨论度较低）

## 与竞品关系

Codex 和 [[wiki/entities/Anthropic Claude Code]] 是 Loop Engineering 领域的两大主要实现平台。两者在形态上互补——Codex 的 App 形态降低了使用门槛，Claude Code 的纯终端形态做深了专业场景。2026 年中，两者的竞争在向"超级应用"（Codex + ChatGPT + Atlas）和"双产品矩阵"（Claude Code + Claude Cowork）两个方向分化。
