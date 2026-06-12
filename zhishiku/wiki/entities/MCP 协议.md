---
title: "MCP 协议"
type: entity
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/Loop Engineering 横纵分析-Kimi]]"
    raw: "[[raw/articles/Loop_Engineering_横纵分析报告kimi.md]]"
confidence: medium
summary: "Model Context Protocol，Anthropic 于 2025 年底提出的开放标准，允许 AI Agent 通过统一协议连接外部工具和数据源"
tags:
  - 协议
  - AI基础设施
  - Anthropic
  - Loop Engineering
---

# MCP 协议 (Model Context Protocol)

**全称**：Model Context Protocol
**提出方**：Anthropic（2025 年底）
**许可证**：开放标准
**关联概念**：[[wiki/concepts/Loop Engineering]]

## 定义

MCP（Model Context Protocol）是 Anthropic 提出的开放标准协议，定义了一套统一的接口规范，允许 AI Agent 连接外部工具、数据源和服务——从 GitHub API 到 Linear 项目管理，从数据库到浏览器。

## 在 Loop Engineering 中的角色

MCP 是 Loop Engineering 六大原语中 **Connectors（连接器）** 的基础设施。没有 MCP（或等价协议），Agent 的能力被限制在文件系统内；有了 MCP，Agent 可以操作整个开发工作流中涉及的所有工具。

Addy Osmani 将 Connectors 列为六大原语之一，正是因为 MCP 让 Agent 的能力边界从"仓库内"扩展到"全栈工具链"。

## 协议意义

MCP 的出现解决了 AI Agent 工具集成中的"N x M"问题——如果不使用统一协议，每个 Agent 需要为每个工具单独开发集成（N 个 Agent x M 个工具 = NxM 套集成代码）。MCP 将复杂度降低到 N+M：Agent 只需实现 MCP 客户端，工具只需提供 MCP 服务端。

## 行业采纳

2026 年初已被 Claude Code、OpenAI Codex 等主流 AI 编程工具采纳。开源社区和第三方工具快速跟进。

## 与相关概念的关系

- 是 [[wiki/concepts/Loop Engineering]] 的 Connectors 原语的技术基础
- 与 [[wiki/entities/Anthropic Claude Code]] 深度整合（Anthropic 自身产品）
- 与 [[wiki/entities/OpenAI Codex]] 也提供 MCP 支持
