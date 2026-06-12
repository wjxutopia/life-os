---
aliases:
  - "Function-calling"
---
# 概念 18 — Function Calling：让 AI 调用外部工具

**状态**: 初稿 | **可信度**: 🟢 多源交叉 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：反常识/认知冲突** ✅ 默认

LLM 是纯文本进、纯文本出。它不能查数据库、不能调 API、不能发邮件——除非你给它工具。Function calling 是给 LLM 装上"手"的机制——不是让模型直接执行操作，是让模型"表达执行操作的意图"，然后由外部系统真正执行。

关键区分：Function calling 是一次性的工具调用，Agent 是多轮循环的工具调用 + 自主决策。理解了 Function calling 是 Agent 的"原子操作"，你才能理解 Agent 是"组合原子操作的决策循环"。

> 故事方向：从"纯文本 LLM 的局限"展开——“最好的翻译模型也不能帮你订机票"。引出 Function calling 的桥接角色：让 LLM 从"能说"变成"能做"。展示一个完整的 function call 流程：用户问题 → LLM 输出 JSON 格式的函数调用 → 外部执行 → 结果返回 LLM → LLM 生成最终回复。

**选项 B：结果前置**

Function calling 有两种风格：JSON mode（让 LLM 按 JSON schema 输出，软约束）和 tool use（用 tool definition 定义函数签名，硬约束）。前者适合一次性格式化输出（如"把这篇新闻总结成 JSON"），后者适合让 LLM 决定调用哪个工具、传什么参数。

选错了风格，要么输出格式不稳定（JSON mode 用于 API 场景），要么徒增 token 消耗（tool use 用于简单格式化）。

> 故事方向：两种风格的对比 + 各自的适用场景——用一个表格列出 JSON mode vs tool use 在约束力、可靠性、token 消耗、适用场景上的差异。

**选项 C：痛点直击**

你在用 Function calling 做数据提取——让 LLM 读取邮件并提取关键信息为结构化数据。但 LLM 偶尔不按你的 JSON schema 输出——多了一个字段、少了一个字段、字段类型错了。你的下游代码崩了。

问题不在 LLM，在你不理解 Function calling 的约束机制——JSON Schema 是硬约束（API 层面强制），Prompt 中的格式描述是软约束（模型"尽量"遵守）。

> 故事方向：从"Function calling 调试的三类失败"展开——格式不对（schema 约束问题）、工具选错（description 不够清晰）、参数填错（schema description 不足以指导参数选择）。

---

## 一句话总结

Function calling 让 LLM 输出结构化的函数调用请求——指定调用哪个函数、传什么参数——然后由外部系统实际执行。它把 LLM 从"纯文本生成器"升级为"工具编排器"。与 Agent 的关系：Function calling 是原子操作，Agent 是组合这些原子的多轮循环。

---

## 核心概念

### Function Calling 的工作流

```
1. 定义工具：告诉 LLM 有哪些函数可用
{
  "name": "get_weather",
  "description": "获取指定城市的当前天气",
  "parameters": {
    "city": {"type": "string", "description": "城市名称，如 Beijing"}
  }
}

2. 用户输入："北京现在天气怎么样？"

3. LLM 输出（不是自然语言，是函数调用）：
{
  "function": "get_weather",
  "parameters": {"city": "Beijing"}
}

4. 你的代码执行 get_weather("Beijing") → 拿到结果 "25°C，晴"

5. 把结果返回给 LLM → LLM 生成最终回复："北京现在是晴天，25°C。"
```

核心机制：LLM 不执行函数，它只"表达意图"——输出一个结构化的 JSON 告诉外部系统"我想调用这个函数，参数是这个"。外部系统实际执行后，把结果反馈给 LLM，LLM 基于结果生成自然语言回复。

### JSON Mode vs Tool Use

| | JSON Mode | Tool Use |
|---|---|---|
| 机制 | Prompt 描述格式 + API 参数约束 | Tool definition + JSON Schema |
| 约束力 | 软约束——模型遵循但可能出错 | 硬约束——API 层面强制 schema |
| 使用方式 | 单次调用——"把这篇新闻转成 JSON" | 决策调用——"根据用户问题决定用哪个工具" |
| Token 消耗 | 低（不需要 tool definitions 在上下文中） | 高（tool definitions 占用上下文 token） |
| 适合场景 | 格式化输出、数据提取 | 工具调用、API 编排 |

关键建议：如果只需要结构化输出（如提取、分类、格式化），用 JSON mode 就够了，不需要 tool use。只有在 LLM 需要"选择调用哪个工具"时才用 tool use——避免无意义的 token 消耗。

### 工具定义的工程实践

工具定义的质量直接影响 function calling 的效果：

1. **函数名要精确**：`get_customer_by_id` 不是 `get_cust`——名称是 LLM 判断"用哪个工具"的主要依据
2. **描述要包含"什么时候用"**：不只是"获取天气"，是"当用户询问某个城市的当前天气或未来天气预报时使用此函数"
3. **参数的 description 要具体**：不只是"城市名"，是"城市名称，使用英文全称，如 Beijing 而非 BJ"
4. **区分相似工具**：如果有 `search_by_keyword` 和 `search_by_semantic`——描述中要说明各自的适用场景

### 主流 Provider Function Calling 对比（来自 AI Engineering Phase 11.09）

| Provider | API 参数 | 工具调用格式 | 并行调用 | 强制调用 |
|----------|---------|------------|---------|---------|
| OpenAI (GPT-5, o4) | `tools` | `tool_calls[].function` | ✓（每轮多个） | `tool_choice="required"` |
| Anthropic (Claude Opus 4 / Sonnet 4) | `tools` | `content[].type="tool_use"` | ✓（多个 block） | `tool_choice={"type":"any"}` |
| Google (Gemini 3) | `function_declarations` | `functionCall` | ✓ | `function_calling_config` |
| 开源（Llama 4/Qwen3/DS-V3） | Llama 4 原生 `tools`；其他用 Hermes 格式 | 模型依赖 | 模型依赖 | prompt 级或 `tool_choice` |

2026 年三家闭源厂商的格式已收敛到几乎相同的 JSON-Schema 标准。开源模型倾向跟随 OpenAI 格式（Llama 4 已对齐），或使用 NousResearch Hermes 格式。

### 并行调用

GPT-4o 和 Claude 支持单轮同时调用多个函数——"查一下东京和纽约的天气" → 模型一轮输出两个 `get_weather` 调用 → 代码并发执行 → 结果一次返回 → 模型生成一个综合回复。对需要 5-10 次工具调用的问题，并行能减少 60-80% 延迟。

### 五条不可协商的安全规则

1. **不直接把模型生成的 SQL 传给数据库**：模型能且会生成 DROP TABLE、UNION 注入。永远参数化、永远验证、永远用操作白名单
2. **白名单工具**：模型只能调用你显式定义的函数。永远不要构建"按名称调用任意函数"的通用执行器。你有 50 个内部函数，只暴露用户需要的 5 个
3. **验证参数**：模型可能传入 `city = "'; DROP TABLE users; --"`。验证每个参数的类型、范围、格式
4. **清洗工具返回值**：返回中的 API Key/PII/内部错误，过滤后再还给模型。模型会在回复中原样包含工具结果
5. **限制调用频率**：循环中的模型可以无限调用工具。设硬上限（10-20 次/对话），打破死循环

### Function Calling vs Agent

Function calling 是一次性的：用户提问 → LLM 输出一个函数调用 → 执行 → 返回结果 → LLM 回复。Agent 是多轮的：用户提问 → LLM 输出函数调用 → 执行 → LLM 看到结果 → 判断"够不够" → 不够再调用另一个函数 → ... → 判断"可以了" → 回复用户。

也就是说 Agent = Function calling + 循环决策。Function calling 是 Agent 的"原子操作"，Agent 是"用多个原子操作完成任务的决策循环"。

这个区分是理解概念 27（Agent 基础循环）的前置知识——不要一上来就跳进 Agent 框架，先从理解单次 function calling 开始。

### Function Calling 的自我纠正

Apple 2026 年的研究（ACL 2026 接收）展示了 function calling 的一次升级：**运行时评审机制**。评审员 Agent 在推理时对主 Agent 的工具调用决策轨迹进行即时评估和反馈——主 Agent 在单次运行中动态调整工具选择和参数，不需要重训练也不需要改 prompt。

这意味着 function calling 不再只是"调一次函数"——它可以在执行过程中自我纠正。写错的参数？评审员指出→主 Agent 修正→重新调用。选错了工具？评审员建议→换工具重试。

这超越了传统的"后验评估"（事情做完了再检查哪里错了），进入了"实时纠错"——就像有人在你写代码时盯着屏幕说"这个参数不对"。8B 小模型通过这种机制 + 工程化的错误处理（Forge, 2026），可以将复杂多步工具调用任务的成功率从 53% 推到 99%。

---

## 故事锚点

2023 年 6 月，OpenAI 在 GPT-4 API 中发布了 function calling。这是第一次，LLM 不只是"说"，还能"做"——通过输出标准化的函数调用 JSON，让外部系统去执行。

之前如果你想让 GPT 帮你查天气，你需要让它"假装"知道天气——结果可能是幻觉。Function calling 之后，你真的可以让它调天气 API，拿到真实数据后再回答。

同一个月，社区开始尝试把 function calling 放进循环——LLM 输出函数调用 → 执行 → 结果回来 → LLM 判断"还需要更多信息吗"→ 需要就再调一个函数 → ......这就是最早的 Agent 模式。

从 2023 年 6 月的 function calling API 到 2026 年复杂多 Agent 系统的产业部署，只用了三年。Function calling 提供的不是"一个功能"，而是一个抽象——让 LLM 从纯文本世界进入了"操作真实世界"的接口。 [来源: AI Engineering Phase 11.09 + AI Engineering Phase 14.06]

---

## 常识纠正

- **"Function calling 让模型执行代码"** → 模型不执行任何代码。它只输出 JSON。是外部系统读取 JSON、执行函数、返回结果。模型是"指挥官"，不是"执行者"。
- **"Function calling = Agent"** → Function calling 是 Agent 的原子操作，不是 Agent 本身。Agent 需要循环决策、状态管理、错误恢复——这些都在 function calling 之上。

---

## 回连

- 概念 14（Prompt 工程）— Function calling 的 JSON Schema 是"硬约束"格式，Prompt 中的格式要求是"软约束"
- 概念 19（MCP）— MCP 是 Function calling 的标准化——把工具定义和通信协议标准化，使工具可跨 Agent 复用
- 概念 27（Agent 基础循环）— Agent = 多轮 Function calling + 循环决策

---

## 练习题

**来自 AI Engineering Phase 11.09**：
1. 为"查询航班信息"设计一个 tool definition：函数名、描述、参数 schema。说明为什么这样设计。
2. 在什么情况下应该用 JSON mode 而不是 tool use？给出一个具体场景。

---

## 来源

- AI Engineering Phase 11.09 "Function Calling & Tool Use" — 五步调用循环、JSON Schema 契约、四 provider 对比、并行调用、五条安全规则
- AI Engineering Phase 14.06 — Function calling 到 Agent 的演进
- 研究缓存 concept-18-function-calling.md — Function calling 生态与工具集成（8 条，2026-06-07）

## 关联概念
- [[learning/AI工程师/concepts/18_Function calling.md|Function calling]]
