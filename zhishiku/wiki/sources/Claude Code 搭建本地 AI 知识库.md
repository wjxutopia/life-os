---
title: "Claude Code 搭建本地 AI 知识库"
type: source
created: 2026-06-07
updated: 2026-06-07
sources:
    raw: "[[raw/videos/2026-06-07-手把手教你用Claude Code和Obsidian搭建本地AI知识库！.md]]"
confidence: high
summary: "B 站博主我是阿众的 Claude Code + Obsidian 环境搭建教程，含离线本地模型方案"
tags:
  - Claude Code
  - Obsidian
  - 环境搭建
  - 本地模型
---

## 工具链

| 工具 | 作用 |
|------|------|
| Claude Code | LLM agent，执行 wiki 维护 |
| Obsidian | Markdown 笔记应用，作为 wiki 的"IDE" |
| LM Studio（可选） | 下载并运行开源本地模型，实现完全离线 |
| Obsidian Web Clipper | 一键剪藏网页内容到 raw/ |
| Claudian 插件 | 将 Claude Code 嵌入 Obsidian 侧边栏 |

## 核心操作

将 Karpathy 的 LLM Wiki 文章扔给 Claude Code，让它自动：
1. 生成 CLAUDE.md（Schema，"员工手册"）
2. 初始化目录结构（raw/ wiki/ index.md log.md）

之后的工作流：Web Clipper 剪藏 → raw/ 文件夹 → 告诉 Claude Code 处理 → AI 编译为结构化 wiki → 更新索引和日志。

## 离线方案

用 LM Studio 下载开源模型（如 Qwen 30B），通过 localhost API 连接 Claude Code。硬件要求：
- 至少 32GB 内存，16GB+ 显存
- 或统一内存架构（如 AMD Ryzen AI Max+ 395），分配 48GB 给 GPU
- 公式：模型文件大小 + KV Cache  + 运行时开销 < 可用显存

## 关键认知

- CLAUDE.md 是 LLM 的"员工手册"——不是一次写成，而是人机共同维护
- 传统 RAG 的弱点：每次问答从头检索，无积累。LLM Wiki 的编译式——知识一次编译、持续更新、每次对话都在增长
- 这个流程不是在"读"资料，而是在"编译"资料——把原始源编译为结构化的 wiki
