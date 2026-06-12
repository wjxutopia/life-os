---
aliases:
  - "Harness工程"
---
# 概念 28 — Harness Engineering（驾驭工程）

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：反常识/认知冲突** ✅ 默认

Prompt Engineering（2023）→ Context Engineering（2025）→ Harness Engineering（2026）。三次跃迁的底层逻辑是同一个：AI 工程的控制点从"单次输入优化"→"信息环境管理"→"运行时行为治理"。

Harness Engineering 不是 Prompt Engineering 的升级版——是范式的转移。它回答的问题不是"怎么写 prompt 让模型输出更好"，是"当 Agent 作为持续运行的系统时，怎么确保它不失控"。

> 故事方向：用三次跃迁展开——每次跃迁回答什么新问题、解决上一代的什么局限。这是概念最核心的叙事。

**选项 B：数据震撼**

Mitchell Hashimoto（HashiCorp 创始人）2026 年提出的核心理念：**每当 Agent 犯错，就构建工程化方案确保它不再重蹈覆辙**。这不是 prompt 的事——是约束层、反馈回路、工作流控制的系统工程。

Gartner 2026 Agent 自治分级 L1-L4：观察者→建议者→审批执行者→自主执行者。每级对应不同的 Harness 需求——L1 只需输出审计，L4 需要实时监控+异常熔断+快速回滚。

> 故事方向：Hashimoto 原则 + Gartner L1-L4 分级展开。展示"同一原则在不同自治级别的不同实现"。

**选项 C：结果前置**

Harness Engineering = 约束层 + 反馈回路 + 工作流控制 + 持续改进循环。四个组件构成一个闭环：约束层在事前拦住危险操作→反馈回路在事后发现错误模式→工作流控制编排多步任务的检查点和回滚→持续改进循环把每次错误提炼为新的约束规则。

> 故事方向：四组件闭环展开——用一个真实案例展示一个错误如何触发全部四个组件的协同。

---

## 一句话总结

Harness Engineering 管理 Agent 作为持续运行系统的全部行为边界——通过约束层、反馈回路、工作流控制和持续改进循环，确保 Agent 不失控。它是从 Prompt Engineering→Context Engineering→Harness Engineering 进化链的最新环节。核心理念：每当 Agent 犯错就构建工程方案让它不再重蹈覆辙。

---

## 核心概念

### 三次跃迁

| 代际 | 时期 | 核心问题 | 优化对象 |
|------|------|---------|---------|
| Prompt Engineering | 2023 | "怎么让模型这次输出好" | 单次输入的表达 |
| Context Engineering | 2025 | "怎么管理模型的信息环境" | 每次调用的信息排布 |
| Harness Engineering | 2026 | "怎么确保 Agent 不失控" | Agent 运行时行为 |

每次跃迁解决的是同一问题的不同层次——不是淘汰前代，是叠加。Harness Engineering 仍然需要 Prompt Engineering 和 Context Engineering，但加上了运行时治理层。

### Agent 自治分级（Gartner 2026）

| 级别 | 名称 | Agent 能做什么 | 治理要点 |
|------|------|--------------|---------|
| L1 | 观察者 | 只读数据、做总结 | 数据隔离、输出审计 |
| L2 | 建议者 | 生成方案、起草文档 | 人工决策、建议记录 |
| L3 | 审批执行者 | 能执行但每步需确认 | 审批流设计、异常拦截 |
| L4 | 自主执行者 | 限定边界内独立完成 | 实时监控、异常熔断、快速回滚 |

核心理念：不是"给不给 Agent 自由"的二元选择，是"什么场景给什么级别"的分级授权。

### HITL（Human-in-the-Loop）：架构基础，不是安全补丁

五眼联盟（CISA/NSA/NCSC 等六机构）2026 年联合发布全球首个 AI Agent 安全部署指南，将 HITL 定为核心原则。不是在 Agent 做完后由人来"检查一下"——是把人的审批节点嵌入 Agent 的执行流程中。

L3 级 HITL：Agent 执行每步前必须获得人工批准。适合金融交易、生产环境部署。
L4 级 HITL：Agent 自主执行但人工可以随时介入和熔断。适合限定边界内的批量操作。

### 核心组件四层

1. **约束层**：规则引擎（硬性阻止特定操作）、输出验证（检查输出是否合法）、权限控制（Agent 的权限半径）。在 Agent 执行前拦住危险操作
2. **反馈回路**：自动检测输出质量→标记错误模式→更新约束规则。从"每次出错人工处理"到"出错后自动更新防线"
3. **工作流控制**：多步任务的编排、检查点（完成 N 步后验证）和回滚（检测到错误后自动回退到上一个安全状态）
4. **持续改进循环**：从每次错误中自动提炼规则——类似 Hermes Agent 的 SKILL.md 模式。Agent 完成任务后自动抽取可复用的推理模式，持久化为新的约束

### Harness 中的工具系统设计（来自 hello-agents Ch7）

一个反复出现的 Harness 设计模式：**"万物皆为工具"**——将 Memory、RAG、RL、MCP 等所有扩展能力统一抽象为"工具"。Agent 核心循环只需知道"我有工具列表→我调工具→工具返回结果"，不关心每个工具内部怎么实现。

三个工程收益：
- **接口统一**：所有扩展通过同一 `Tool.run(parameters) → str` 接口执行，Agent 调用逻辑不需要为每个能力类型写分支
- **发现机制标准化**：`ToolRegistry.get_tools_description()` 生成的工具描述直接注入 system prompt，Agent 自动知道有什么工具可用
- **OpenAI function calling 对齐**：工具描述可转换为 OpenAI schema 格式（name + description + parameters JSON Schema），原生 function calling Agent 无需改造

**工具链（Tool Chain）**：顺序编排多个工具，前一步输出通过模板变量注入下一步输入。`搜索→基于搜索结果计算→基于计算结果生成最终回答`——每次工具执行的结果存为命名变量（`search_result`/`calculation_result`），后续步骤通过 `{search_result}` 引用。工具链管理器让 Harness 有了"多步工作流"的原语。

**异步执行器**：当 Agent 需要并行调用多个独立工具（如同时搜索三个不同的数据源），线程池并行执行所有调用后收集结果。这对应 Anthropic Workflow Patterns 中的 Parallelization 模式——Harness 层的具体实现。

**Vibe Coding（2024-25）**：自然语言描述→AI 生成代码。零门槛但代码质量停留在 Demo 级，超过 10,000 行后架构腐化速度远超人工。

**SDD/Spec-Driven Development（2025-26）**：规格是第一公民。先用结构化格式定义"做什么"，AI 在规格约束下生成代码。解决的是"让 AI 写对代码"。

**Harness Engineering**：SDD 的基础上再加运行时约束、验证、纠错、自治分级。解决的是"让 AI 持续写对代码"。

三个阶段不互斥——Harness Engineering 实践者仍然写 prompt、仍然做 SDD，只是在之上构建了运行时治理层。

---

### 从 learn-claude-code 看 Harness 的具体实现

**s01 — 30 行 Agent Loop**（来自 learn-claude-code s01）：
```python
def agent_loop(query):
    messages = [{"role": "user", "content": query}]
    while True:
        response = client.messages.create(model=MODEL, system=SYSTEM,
                                          messages=messages, tools=TOOLS)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use": return
        for block in response.content:
            if block.type == "tool_use":
                output = run_bash(block.input["command"])
                messages.append({"role": "user", "content": [{
                    "type": "tool_result", "tool_use_id": block.id,
                    "content": output}]})
```

核心循环不到 30 行。整个课程的其余部分全部叠加在这 30 行之上——不改变循环。

**s07 — 任务图**：从内存 checklist 升级到磁盘持久化 DAG。每个任务是 JSON 文件（status + blockedBy）。三个问题随时可答：什么就绪？什么被阻塞？什么已完成？这是 s08 之后所有多 Agent 协作的协调骨架。

**s11 — 自主 Agent 生命周期**：
```
WORK phase → tools → LLM
    ↓ stop_reason != tool_use
IDLE phase → 每5秒轮询收件箱 → 扫描.tasks/未认领任务
    ↓ 60秒超时 → SHUTDOWN
```
身份再注入：上下文压缩后如果 messages ≤ 3 → 插入身份块 "You are '{name}', role: {role}. Continue your work."

---

## 故事锚点

2026 年 2 月，Mitchell Hashimoto（HashiCorp 创始人，Vagrant/Terraform 的作者）发了一条推特。他说："过去两个月，我在写一个 AI Agent。每当它犯错，我就写一段工程代码确保它不会重蹈覆辙——不是改 prompt，是加约束、加验证、加检查点。"

这条推特点出了 Harness Engineering 的核心理念：把它从"prompt 优化"的框架里解放出来，用工程方法解决 Agent 的行为问题。

同一个月，OpenAI 发布报告——3 人团队用 Codex 在 Harness Engineering 方法论下 5 个月生成 100 万行生产级代码、合并约 1500 个 PR，零行人类手写。关键不是"AI 变强了"——是人类把工程约束写进了 Harness，AI 在约束下工作。

2026 年 4 月，中国信通院启动 Harness Engineering 研究报告编制。一个新学科正在成形。 [来源: 研究缓存 concept-28-harness-engineering.md + learn-claude-code]

---

## 常识纠正

- **"Harness Engineering = 加强版 Prompt Engineering"** → 完全不同的层次。Prompt Engineering 优化输入文本；Harness Engineering 管理运行时行为——约束、验证、回滚、分级授权。
- **"HITL 让 Agent 变慢就没用了"** → HITL 的分级设计让它在不同自治级别有不同强度的介入。L1-L2 零延迟（人不在执行路径中），L3 有人工确认延迟，L4 人只做异步监控。

---

## 回连

- 概念 27（Agent 基础循环）— Harness 是 Agent 三层中"管怎么跑"的那层
- 概念 29（AI 编程 Agent）— Claude Code 的 51.2 万行代码是 Harness Engineering 的最佳案例
- 概念 35（Agent 经济性与护栏）— 护栏是 Harness Engineering 的安全维度

---

## 来源

- learn-claude-code s01 "Agent Loop" — 30行 while-loop，整个课程叠加其上
- learn-claude-code s07 "Task System" — 文件持久化 DAG，多Agent 协调骨架
- learn-claude-code s11 "Autonomous Agents" — WORK/IDLE 生命周期、身份再注入
- hello-agents Ch7 "构建你的Agent框架" — "万物皆为工具"设计哲学、工具链机制、异步执行器、工具基类与注册机制
- Mitchell Hashimoto 核心理念（2026-02）
- Gartner Agent 自治分级 L1-L4（2026）
- 五眼联盟 AI Agent 安全部署指南（2026）
- OpenAI 3 人 100 万行代码报告（2026-02）
- 研究缓存 concept-28-harness-engineering.md（13 条，2026-06-07）

## 关联概念
- [[learning/AI工程师/lessons/概念28-Harness工程.md|Harness工程]]
