---
aliases:
  - "AI编程Agent生态"
---
# 概念 29 — AI 编程 Agent 架构与生态

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：结果前置** ✅ 默认

四个最具影响力的 AI 编程工具——Claude Code、Codex CLI、Cursor、GitHub Copilot——全部选择终端（TUI）而非图形界面（GUI）作为主交互界面。这不是巧合。

GUI 的结构性限制：上下文碎片化（鼠标点来点去割裂工作流）、鼠标交互税（拖拽比打字慢）、语义间隙（GUI 控件的语义对 AI 不透明）。TUI 是人类意图最接近机器执行的路径——打字即执行，输出即上下文。CLI 可能才是真正 AI 原生的 Computer Use 方式。

> 故事方向：从"为什么四个最强工具都选 TUI"展开——TUI vs GUI 的本质差异不是"美不美观"，是"AI 能不能充分参与"。CLI 让 AI 和人类共享同一个交互语言——文本。

**选项 B：反常识/认知冲突**

Claude Code 和 Codex CLI 看起来像竞品——都是终端 AI 编程助手。但底层安全哲学是两条完全不同的路线：Claude Code = analyze-first（LLM 分类器预审每一步，跨平台一致但可被绕过），Codex CLI = sandbox-first（内核级沙箱——macOS Seatbelt/Linux Landlock+seccomp，确定性隔离但跨平台实现不一致）。

这两条路线不是"谁更好"——是"什么场景适合哪个"。analyze-first 适合人机协同审批场景，sandbox-first 适合高风险自主执行场景。

> 故事方向：两条安全路线的正面对比——用一个 Agent 执行 `rm -rf /` 的场景，展示 analyze-first 如何捕获它（分类器说"太危险"），sandbox-first 如何隔离它（命令在沙箱内执行，不影响真实系统）。

**选项 C：数据震撼**

Claude Code 51.2 万行 TypeScript 源码揭示了通用 Agent 设计模式：四层扩展体系——Skills（管"会什么"）、Hooks（管"什么时候自动做"）、MCP（管"能连什么"）、Subagents（管"谁来做"）。四层叠在一起，Agent 才从一个会话工具变成可扩展的编程代理系统。

2026 Coding Agent 生态已从"基础层"发展出完整的工具矩阵：SDK 嵌入型（Codex Python SDK）、团队协作型（Cursor Teams $96/月）、快速原型型（Replit Agent）、企业平台型（OpenClaw）、训练增强型（NVIDIA Polar）。

> 故事方向：四层扩展体系 + 五类生态工具展开。这是为 AI 工程师做技术选型提供全景地图。

---

## 一句话总结

AI 编程 Agent 是 Agent 工程的最成熟落地场景。TUI 优先是设计哲学共识，analyze-first vs sandbox-first 是两条安全路线，Skills/Hooks/MCP/Subagents 四层扩展体系是通用架构模式。2026 年生态已从基础层发展为五类工具矩阵——选型原则：不是"选哪个"，是"什么时候用什么"。

---

## 核心概念

### TUI 优先的设计哲学

四个最强 AI 编程工具都选 TUI：用户打字 → AI 回应文本 → 用户根据回应继续打字。文本是交互的唯一媒介。

这不是"复古"，是 AI 时代的理性选择：
- **上下文连续性**：TUI 中的所有文本天然构成完整的对话上下文——AI 能"看到"你做过的所有事
- **零语义损耗**：文本对 AI 是原生语言——不像 GUI 需要"翻译"按钮/菜单/面板为语义
- **可自动化**：CLI 可脚本化——同样的文本交互可被编排、被批量执行

### analyze-first vs sandbox-first

| | Analyze-First (Claude Code) | Sandbox-First (Codex CLI) |
|---|---|---|
| 核心机制 | LLM 分类器预审每一步操作 | 内核级沙箱隔离 |
| 实现方式 | 七种权限模式 + ML 分类器 | macOS Seatbelt / Linux Landlock+seccomp |
| 优势 | 跨平台一致、细粒度控制 | 确定性隔离、绕过抗性高 |
| 劣势 | 分类器可能被绕过 | 跨平台实现不一致、对纯数据操作隔离效果有限 |
| 适合场景 | 人机协同审批 | 高风险自主执行 |

实战中两者常叠加：sandbox 隔离执行环境 + analyze 预审操作 = 双重防护。

### 四层扩展体系（Claude Code 架构）

1. **Skills**：管"会什么"。把领域知识封装为标准化的 SKILL.md——"当用户要做 X 时，按这个流程做"。本质是结构化知识注入
2. **Hooks**：管"什么时候自动做"。在 Agent 生命周期特定节点（执行命令前/写文件后/任务结束时）自动触发脚本——不参与决策只做检查
3. **MCP**：管"能连什么"。标准化工具接入——同一个 MCP Server 可被 Claude Desktop/Cursor/Codex/自研 Agent 复用
4. **Subagents**：管"谁来做"。并行任务分发 + Worktree 文件系统隔离——复杂任务拆为子 Agent 各自独立工作目录

### Claude Agent SDK 细节（来自 AI Engineering Phase 14.17）

Claude Agent SDK 是 Claude Code 的库形态——将 Agent loop、工具执行、MCP 连接、hooks、subagent 生成、session 持久化打包为可编程库：

**Subagents 双用途**：① 并行化——"为这 20 个模块各找一个测试文件"→20 个并行子 Agent 任务。② 上下文隔离——子 Agent 使用独立上下文窗口，只有结果返回 orchestrator，preserve orchestrator 的上下文预算。Python SDK 新增 `list_subagents()` 和 `get_subagent_messages()` 读取子 Agent 转录。

**Session Store**：`append(session_id, message)` 写入回合 / `load(session_id)` 恢复对话 / `list_sessions()` 枚举 / `delete(session_id)` 级联删除子 Agent session / `list_subkeys(session_id)` 列子 Agent 键。`--session-mirror` CLI 标志将转录流式镜像到外部文件。

**Hooks 生命周期**：`PreToolUse`/`PostToolUse`（门禁或审计工具调用）、`SessionStart`/`SessionEnd`（设置和拆卸）、`UserPromptSubmit`（用户输入在模型看到前处理）、`PreCompact`（上下文压缩前）、`Stop`（Agent 退出清理）、`Notification`（旁路告警）。

**Claude Managed Agents**：托管版替代方案（beta header `managed-agents-2026-04-01`）。长期运行异步工作，内置 prompt caching 和 compaction。用控制换托管基础设施。

### 2026 Coding Agent 生态全景

| 类型 | 代表 | 核心特点 | 适用场景 |
|------|------|---------|---------|
| TUI Agent | Claude Code, Codex CLI | 深度开发 | 日常编程、代码审查、重构 |
| SDK 嵌入 | Codex Python SDK | 嵌入应用、复用登录态 | 已有产品中加 AI 能力 |
| 团队协作 | Cursor Teams | Composer 独立额度、Premium $96/月 | 团队开发、代码审查协作 |
| 快速原型 | Replit Agent | 单 prompt 构建完整网站+移动+slides | 验证想法、快速 MVP |
| 训练增强 | NVIDIA Polar | 不改 Agent 代码，在 API 边界做 GRPO 训练 | 提升 Agent 在特定任务上的表现 |

选型原则：你大概率会同时用 3-4 个——日常编程用 TUI Agent、快速验证用 Replit、团队协作用 Cursor Teams。不是"选哪个"，是"什么时候用什么"。

---

## 故事锚点

2025 年初，AI 编程还处于"Copilot 帮你写一行代码"的阶段。

2025 年中，Claude Code 和 Codex CLI 相继发布——不是"帮你写代码"，是"帮你写整个项目"。在终端里说一句话，Agent 理解需求、创建文件、写代码、跑测试、修复错误——全部自主完成。

2026 年初，社区发现了一个有趣的反转：四个最强 AI 编程工具全选 TUI，而不是 IDE 插件或独立 GUI。"GUI 是给人类用的，CLI 是给 AI 用的"——这个观点开始流行。港大黄超的判断进一步推进了这个逻辑：CLI 可能才是真正 AI 原生的 Computer Use 方式——不是让 AI 适应人类工具，是让数字世界说 AI 的语言。

2026 年 2 月，OpenAI 发布 Harness Engineering 实验报告——3 人团队用 Codex 5 个月生成 100 万行生产级代码、零行人类手写。2026 年 4 月，VSCode 发布 Agent 伴侣应用和 MCP 桥接功能——MCP 配置跨 Copilot CLI 和 Claude Agent 共享。2026 年 5 月，Anthropic 在 Code w/ Claude SF 上系统展示了 Harness Engineering 的方法论和工具矩阵。 [来源: 研究缓存 concept-29 + learn-claude-code]

---

## 常识纠正

- **"AI 编程就是代码补全"** → 2026 年的 AI 编程 Agent 是完整的自主开发系统——从需求理解到部署，不只是补全下一行。
- **"四层扩展是 Claude Code 特有的"** → 是 Claude Code 最先清晰分层，但 Skills/Hooks/MCP/Subagents 这个结构正在成为通用 Agent 架构模式。
- **"GUI 最终会替代 TUI"** → CLI 是人类和 AI 共享的"母语"——文本对 AI 最易理解、最易生成。新工具会越来越 CLI 化。

---

## 回连

- 概念 27（Agent 基础循环）— Coding Agent 是 Agent 三层的完整实现案例
- 概念 28（Harness Engineering）— 四层扩展体系是 Harness Engineering 的具体实践
- 概念 34（Agent Skills）— Skills 是四层扩展的第一层，2026 年已发展为独立工程品类

---

## 来源

- 研究缓存 concept-29-coding-agent-ecosystem.md（39 条，2026-06-07）
- learn-claude-code s01/s05/s11
- AI Engineering Phase 14.17 "Claude Agent SDK" — Subagents 双用途、Session Store 操作、Hooks 生命周期、W3C Trace Context、Claude Managed Agents
- agentic-design-patterns 附录 G "Coding Agents"

## 关联概念
- [[learning/AI工程师/lessons/概念29-AI编程Agent生态.md|AI编程Agent生态]]
