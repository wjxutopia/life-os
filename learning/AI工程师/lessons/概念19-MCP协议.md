---
aliases:
  - "MCP协议"
---
# 概念 19 — MCP 与 Agent 协议：Agent 通信的四层体系

**状态**: 初稿 | **可信度**: 🟢 多源交叉 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：类比优先** ✅ 默认

想象给手机充电——以前每种手机有自己的充电口。直到 USB-C 成为标准——一个充电器给所有设备充电。MCP 对 Agent 生态做的事跟 USB-C 对充电生态做的事一样：一个标准接口，所有 Agent 都能用同样的方式接工具。

在 MCP 之前，每个 Agent 要接数据库得写一套代码，接 API 又得写一套。换了 Agent 框架全部重写。MCP 之后——写一个 MCP server，Claude Desktop、Cursor、Codex、自研 Agent 都能用。

> 故事方向：用 USB-C 类比贯穿——从"每种设备自己充电口"（Agent-tool 点对点集成）到"统一接口"（MCP 标准化）。展示 MCP 前和 MCP 后的集成复杂度差异。

**选项 B：数据震撼**

2026 年 5 月，MCP SDK 月下载量超 9700 万次。Google 在 Chrome 149 中以 Origin Trial 形式引入 WebMCP。Anthropic 发布了 20+ 法律行业 MCP 连接器、11 家金融数据商 MCP 连接器、创意软件套件 MCP 连接器（Adobe + Blender + Autodesk）。2025 年 12 月 Linux Foundation Agentic AI Foundation 成立，接管 MCP 治理。

同时，四层 Agent 协议体系已经成形：MCP（工具层）→ A2A（协作层）→ ACP（集成层）→ ANP（网络层）。

一个标准从"Anthropic 的实验性协议"到"Linux 基金会治理的行业标准"只用了不到两年。

> 故事方向：9700 万下载 + Google 原生支持 + 垂直行业全面落地 + Linux 基金会治理——四个层面展示 MCP 不是"又一个协议"，是已成事实标准。

**选项 C：结局前置 — 争议视角**

不是所有人都买 MCP 的账。Perplexity CTO 在 2026 年 3 月公开宣布放弃 MCP，转回 REST API——理由是"多台 MCP 服务器的工具定义消耗了大量 context window"。MCP 的批评者指出：工具定义占 token、JSON-RPC 通信增加延迟、安全性堪忧（公网暴露超 21000 个 MCP 服务）。

MCP 是事实标准，但不是没有问题。理解它的设计取舍，比背诵协议规范更重要。

> 故事方向：双面展开——MCP 的核心优势（标准化、复用、生态网络效应）和核心争议（context 消耗、延迟、安全）。不站队，给读者自己做技术选型的判断框架。

---

## 一句话总结

MCP 是 Agent 与外部工具的标准化通信协议——提供统一的 tool definition、调用接口和权限管理。2026 年 Agent 通信已形成四层协议体系：MCP（工具层）、A2A（协作层）、ACP（集成层）、ANP（网络层）——四者互补，不是竞争。

---

## 核心概念

### MCP 解决的核心问题

在 MCP 之前，每个 Agent 框架有自己的工具集成方式。LangChain 用一套、AutoGPT 用另一套、自研 Agent 又一套。工具无法跨 Agent 复用。

MCP 标准化了三件事：
1. **工具定义格式**：所有工具用统一的 JSON Schema 描述——函数名、参数、描述
2. **通信协议**：Agent 和工具之间的消息格式标准化（JSON-RPC）
3. **传输层**：2026 年升级为 Streamable HTTP（替代旧 SSE），支持双向流

一个 MCP Server 写好 → 所有支持 MCP 的 Agent 都能直接调用。这就是"让 Claude Code 的 MCP 工具也被 Codex 用"成为可能。

### MCP 2026 年重大升级

- **Streamable HTTP**：替代旧 SSE 传输——支持双向流、更好的错误恢复
- **OAuth 2.1 + PKCE + mTLS + DPoP**：企业级安全认证
- **JSON-RPC 批处理**：多个工具调用打包发送，减少网络往返
- **Tool Annotations**：工具可以显式标记风险等级——"此工具会删除数据"、"此工具会发送邮件"——Agent 可以基于这些标记做权限决策

### 四层协议体系

```
┌────────────────────────────────┐
│  ANP（网络层）                  │  Agent↔Agent 去中心化网络
│  Agent Network Protocol         │  基于 W3C DID
├────────────────────────────────┤
│  ACP（集成层）                  │  IDE↔Agent 编辑器集成
│  Agent Communication Protocol   │  类比 LSP
├────────────────────────────────┤
│  A2A（协作层）                  │  Agent↔Agent 任务委托
│  Agent-to-Agent (Google 2025)   │  能力发现、上下文传递
├────────────────────────────────┤
│  MCP（工具层）                  │  Agent↔工具 标准化接口
│  Model Context Protocol         │  月下载量 97M+
└────────────────────────────────┘
```

**MCP（Anthropic 2024）**：Agent 到工具的"最后一厘米"——接数据库、接 API、接文件系统。这是四层中唯一已成事实标准的。

**A2A（Google 2025）**：Agent 之间的"同事对话"——一个 Agent 发现另一个 Agent 的能力、委托子任务、共享上下文。与 MCP 互补：MCP 是 Agent→工具，A2A 是 Agent→Agent。

**ACP（Zed Industries + JetBrains 2025-2026）**：IDE 和 Agent 之间的"编辑器协议"——类比 LSP（Language Server Protocol）将语言服务从编辑器解耦，ACP 将 AI Agent 从编辑器解耦。意味着你用 VS Code 的 Agent 不依赖于 VS Code。

**ANP（开源社区 2024）**：Agent 互联网的"HTTP"——去中心化、基于 W3C DID 的数字身份。定位最宏大但落地最早。

### MCP 的争议

**Context Window 消耗**：每个 MCP 工具的 tool definition 占用上下文 token。接 10 个 MCP Server，每个提供 5 个工具 → 50 个 tool definitions 在 context 中，每次调用都占 token 预算。

**Perplexity 放弃 MCP**：CTO 2026 年 3 月公开宣布转回 REST API——"我们只需要函数调用，不需要协议层"。

**安全攻击面**：截至 2026 年 5 月公网暴露超 21,000 个 MCP 服务，NSA 发布安全设计建议。恶意 MCP 工具可通过名称混淆、虚假错误消息诱导 Agent。

工程决策框架：
- 需要跨 Agent 复用工具 → MCP 是正确选择
- 只有一个 Agent、工具少 → 直接用 API/Function calling 更轻量
- 企业内网、高安全要求 → MCP tunnel + sandbox 组合

---

## 故事锚点

2024 年 11 月，Anthropic 发布了一个叫 MCP 的协议。前六个月，除了 Anthropic 自己的 Claude Desktop，几乎没人用。

2025 年中，转折来了。社区开始大量开发 MCP server——有人在周末写了个 PostgreSQL MCP server，有人写了 GitHub MCP server，有人写了 Slack MCP server。所有 Claude Desktop 用户都可以直接"对话操作数据库"，"对话提交 PR"，"对话发消息"。

2025 年底，Cursor、Codex 等非 Anthropic 的 Agent 也开始支持 MCP——因为社区已经有了几百个 MCP server，不接 MCP 意味着你的 Agent 无法利用这些现成的工具。

2025 年 12 月，Linux Foundation Agentic AI Foundation 成立，接管 MCP 治理。2026 年 6 月，Google 在 Chrome 149 中以 Origin Trial 形式引入 WebMCP。MCP SDK 月下载量超 9700 万。

从 Anthropic 的实验性协议到跨厂商、跨行业的行业标准——18 个月。这个速度在通信协议的历史上几乎没有先例。 [来源: Anthropic MCP 博客系列 + hello-agents Ch10 + agentic-design-patterns Ch10/Ch15]

---

## 常识纠正

- **"MCP 是唯一的 Agent 协议"** → MCP 是工具层协议。A2A（Agent 间协作）和 ACP（IDE 集成）解决的是不同层面的问题。四层协议不是竞争关系。
- **"用 MCP 比直接调 API 好"** → 取决于场景。只有一个 Agent、只有几个工具 → 直接调 API 更简单、token 消耗更低。有多个 Agent、工具多且需要复用 → MCP 的标准化优势才能体现。
- **"MCP 是安全的"** → MCP 是通信协议，不是安全协议。安全性取决于 MCP Server 的实现和部署方式。公网暴露的 MCP 服务是新的攻击面。

---

## 回连

- 概念 18（Function calling）— MCP 是 Function calling 的标准化——把 tool definition 和调用格式统一为协议
- 概念 17（Agent 安全）— MCP 安全是 Agent 安全的最新前线——工具投毒、MCP Server 劫持
- 概念 30（多 Agent 协作）— A2A 是 Agent 间协作的通信基础

---

## 练习题

**来自 hello-agents Ch10**：
1. 设计一个简单的 MCP Server（可以是概念性的）——它提供什么工具、每个工具的参数和返回值是什么？
2. 在什么场景下使用 MCP 比直接调 REST API 更有优势？列出至少 3 个条件。

---

## 来源

- Anthropic MCP 生产级 Agent 构建指南 (2026-04) [来源](https://claude.com/blog/building-agents-that-reach-production-systems-with-mcp)
- Anthropic Managed Agents MCP Tunnel (2026-05) [来源](https://claude.com/blog/claude-managed-agents-updates)
- Google WebMCP + Chrome 149 (2026-05) [来源](https://x.com/GoogleAI/status/2057871583843135978)
- NSA MCP 安全设计建议 (2026-05)
- hello-agents Ch10 — MCP 协议详解
- agentic-design-patterns Ch10, Ch15 — MCP + A2A 协议体系
- 研究缓存 concept-19-mcp-protocol.md — MCP 协议最新动态与生态发展（13 条，2026-06-07）

## 关联概念
- [[learning/AI工程师/lessons/概念19-MCP协议.md|MCP协议]]
