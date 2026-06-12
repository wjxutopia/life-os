---
aliases:
  - "Agent基础循环"
---
# 概念 27 — AI Agent 基础循环

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：反常识/认知冲突** ✅ 默认

AI 行业最爱说"Agent"——但 2026 年的 Agent 和 2023 年的 Agent 含义已经完全不同。2023 年，"Agent"就是"能调用工具的 LLM"。2026 年精确定义：**Agent = Model + Scaffolding + Harness**。

Model 是裸 LLM——文本进文本出，没有记忆、不会主动做任何事。Scaffolding 管"怎么想"——系统提示词、工具描述、记忆注入。Harness 管"怎么跑"——调用循环、工具执行、错误恢复、停止条件。

Agent 不是"更聪明的 LLM"。它是 LLM + 运行时系统。日常说 Agent = Model + Harness 可以接受，但调试时必须拆开——Agent 犯错时，改 Scaffolding（调提示词/换工具描述）和改 Harness（加验证/改停止条件）是两个完全不同的调试方向。

> 故事方向：用 2023 vs 2026 Agent 定义的演变展开——从"能调工具的 LLM"到 Model+Scaffolding+Harness 的三层架构。用真实调试案例展示两个方向：改提示词（Scaffolding）vs 加验证步骤（Harness）。

**选项 B：结果前置**

Agent 的核心循环就四步：思考（模型接收当前状态，输出下一步动作）→ 行动（Harness 执行动作——调工具或回复用户）→ 观察（把执行结果注入上下文）→ 重复。这就是 ReAct 循环——不是"Agent 在思考"，是"模型→工具→模型→工具"的交替进行。

> 故事方向：ReAct 循环的四步展开——用一个具体例子追踪一个 Agent 处理"帮我查天气并订机票"的完整过程。

**选项 C：悬念揭秘**

Claude Code 51.2 万行源码揭示了一个反直觉架构：核心 while-loop 不到 100 行。95% 的代码在循环之外——五层上下文压缩管线、七模式权限系统、append-only 会话存储。

任何生产级 Agent 系统都需要这个比例：核心逻辑极简，基础设施极厚。这是 Agent 和后端框架（LangChain/LangGraph）在架构哲学上的根本差异。

> 故事方向：从 100 行 while-loop vs 50 万行基础设施展开——揭示"核心简单 + 外围厚重"是生产级 Agent 的架构铁律。

---

## 一句话总结

Agent = Model + Scaffolding + Harness。Model 是裸 LLM（文本进文本出），Scaffolding 管"怎么想"（prompt/工具描述/记忆注入），Harness 管"怎么跑"（调用循环/工具执行/错误恢复/停止条件）。核心机制是 ReAct 循环——思考→行动→观察→重复。

---

## 核心概念

### 三层架构拆解

**Model（裸 LLM）**：文本进文本出。没有循环，没有记忆，不会主动做任何事。它可以"表达"调用工具的意图，但不能真正执行——执行是 Harness 的事。

**Scaffolding（管"怎么想"）**：
- 系统提示词——设定行为边界和角色
- 工具描述/定义——告诉模型有哪些工具可用
- 输出格式约束——JSON Schema、结构化输出
- 记忆注入——什么时候注入什么长期记忆

**Harness（管"怎么跑"）**：
- 调用循环——while-loop 持续到停止条件
- 工具执行——模型输出了函数调用 → Harness 真正执行
- 结果处理——工具返回的结果如何格式化后注入上下文
- 停止条件——什么时候算"完成任务"
- 错误恢复——工具调用失败时怎么办
- 沙箱隔离——限制 Agent 的运行环境

### Agent 思想的三大源头（来自 hello-agents Ch2）

LLM Agent 不是凭空出现的——它背后有半个多世纪的三大思想流派交织：

**符号主义（1950s-80s）**：智能 = 符号操作 + 逻辑推理。纽厄尔与西蒙提出物理符号系统假说（PSSH, 1976）：任何物理符号系统都具备产生通用智能的充分手段。MYCIN 专家系统用 600 条 if-then 规则辅助诊断血液感染——在专项上超越非专业医生。SHRDLU 首次将语言理解、推理规划、行动记忆集成于一个系统——"感知-思考-行动"的闭环设计奠定了现代 Agent 的基础。但符号主义撞上了知识获取瓶颈（人类专家知识难以穷举编码）和框架问题（真实世界变化的组合爆炸）。

**联结主义（1980s-2010s）**：智能 = 分布式权重 + 从数据中学习。知识不再以符号规则显式编码，而是以连接权重的形式分布于大量简单神经元之间。反向传播 + GPU + 海量数据在 2012 年引爆深度学习。LLM 本身是联结主义的产物——通过预训练从互联网文本中学会语言规律和世界知识。

**明斯基的心智社会（1986）**：智能 = 大量简单 Agent 的协作涌现。"智能没有魔法——它的力量来自我们的多样性，而非单一完美原则。" 不存在中央控制器，复杂行为从简单局部交互中自发产生。这个思想直接启发了去中心化多 Agent 系统——蚁群算法、粒子群优化、现代多 Agent 协调。

1990s-2000s 的强化学习（AlphaGo 自我对弈数百万局）证明了智能可以从"试错+奖励信号"中自动学习决策策略。2017 年 Transformer 出现，2018-2023 年预训练范式（GPT/BERT/Claude）用互联网级数据教会模型语言+推理+世界知识——解决了符号主义时代最棘手的"知识获取瓶颈"。

LLM Agent = 符号主义（逻辑推理框架）+ 联结主义（预训练涌现能力）+ 行为主义（RL 试错学习）——三大流派的历史性融合。

### 传统 Agent 的演进阶梯（来自 hello-agents Ch1）

在 LLM Agent 之前，AI 研究者已经对 Agent 做了数十年探索。理解这条演进线，才能理解 LLM Agent 为什么是质变：

1. **简单反射 Agent**：if-then 规则。恒温器——温度高于设定值→启动制冷。只能基于当前感知做反应，无记忆
2. **基于模型的反射 Agent**：维护内部世界模型（"世界现在什么样"）。自动驾驶在隧道中仍追踪前方车辆位置——即使摄像头暂时看不到
3. **基于目标的 Agent**：搜索达成目标的行动序列。"怎么从 A 到 B"——GPS 导航规划路径
4. **基于效用的 Agent**：多个目标冲突时，选效用最高的。"不仅到公司，还要最短时间+最省油"
5. **学习型 Agent**：从经验中改进。AlphaGo Zero——数百万局自我对弈，发现超越人类的棋路

LLM Agent 的质变：传统 Agent 的能力由工程师显式编程决定（规则、模型、效用函数）。LLM Agent 的能力来自预训练涌现——不需要手写规则，用自然语言描述目标即可。但核心循环（感知→决策→行动→观察）没变。

### 三种经典 Agent 范式（来自 hello-agents Ch4）

**ReAct（Reasoning + Acting）**：思考→行动→观察交替。最主流范式。

```
用户: "帮我查一下北京天气，如果下雨就提醒我带伞"

```
用户: "帮我查一下北京天气，如果下雨就提醒我带伞"

Step 1 — 思考: 模型看到用户请求 + 可用工具(get_weather)
        行动: 调用 get_weather("北京")

Step 2 — 观察: get_weather 返回 "北京，晴，25°C"
        思考: 不下雨，不需要提醒带伞
        行动: 回复用户 "北京今天晴天25°C，不需要带伞"

循环结束
```

### Agent 设计模式体系（来自 AI Engineering Phase 14.12）

Anthropic *Building Effective Agents*（Schluntz & Zhang, Dec 2024）的核心框架——最常被引用的 Agent 设计原则：

**Workflow vs Agent**：
- Workflow：LLM 和工具通过**预定义代码路径**编排。工程师拥有控制流
- Agent：LLM **动态指导自身流程**。模型拥有控制流

五个标准 Workflow 模式（每个~10-15 行代码实现）：
1. **Prompt Chaining**：A的输出→B的输入。适用线性分解任务。可选程序化门禁
2. **Routing**：分类器→分发到不同处理器。适用不同类型输入需不同处理
3. **Parallelization**：N个LLM并行，结果聚合。两种形态：分片（不同chunk）和投票（同prompt跑N次）
4. **Orchestrator-Workers**：调度器动态决定子任务→分配给Worker→合成
5. **Evaluator-Optimizer**：一个LLM提议→另一个LLM评估→迭代直到通过

核心理念：**从最简单的开始，仅在必要时增加复杂性。** Workflow 更便宜、更快、更易调试。Agent 解锁开放问题，但失败模式更难推理。

Google Agentic Design Patterns 的 21 个模式可按同样逻辑分层——基础层到高级层。

**Plan-and-Solve**：先做完整计划，再严格执行。三思而后行——"我要查天气→如果要下雨就提醒带伞→生成最终回复"。优点：全局最优、步骤清晰。缺点：计划写死、无法适应中途变化。

**Reflection**：让 Agent 执行完一轮后自我批判。"刚才的回答有没有遗漏？有没有更简洁的表达？"→基于反思重新生成。优点：输出质量显著提升。缺点：增加 2-3 倍推理成本。

三种范式不是互斥——实际使用中常叠加：ReAct 做执行循环 + Reflection 做质量把关。

### Agent vs Function Calling

| | Function Calling | Agent |
|---|---|---|
| 调用次数 | 1 次 | 多轮循环 |
| 决策 | 无——LLM 输出调用，系统执行 | 有——判断结果够不够、要不要再调 |
| 状态 | 无状态 | 有状态——历史操作和结果在上下文中 |
| 错误处理 | 调用方负责 | Harness 负责（重试/回退/换工具） |

Function calling 是 Agent 的原子操作——Agent 通过多轮 function calling + 中间决策实现复杂任务的自主完成。

---

## 故事锚点

2023 年 3 月，AutoGPT 在 GitHub 上爆火——数周内突破 10 万星，成为当时 GitHub 增长最快的仓库。它的核心是一个 while-loop：LLM 输出一个动作 → 执行 → 结果回来 → LLM 看到结果判断下一步 → 重复。大家说这是"自主 AI Agent"。

但 AutoGPT 有个致命问题——它经常跑偏，停不下来，执行 50 轮后发现偏离了最初的目标十万八千里。问题不在 LLM，在 while-loop 的控制逻辑——没有足够的 Scaffolding（工具描述不精确、记忆管理缺失）和 Harness（停止条件太宽松、没有错误恢复）。

2024-2025 年，社区从 AutoGPT 的失败中学到了"Agent 不只是 while-loop"——Cursor/Claude Code/Codex 等生产级 Agent 都把 95% 的工程精力放在基础设施层：上下文压缩、权限控制、错误恢复、沙箱隔离。核心循环还是那 100 行 while-loop——但外面包裹了 50 万行让它稳定运行的工程代码。

这就是 Agent 工程的本质教训：核心逻辑永远简单，让它不失控的工程才是难点。[来源: hello-agents Ch1/Ch4 + learn-claude-code + agentic-design-patterns Ch1-6]

---

## 常识纠正

- **"Agent = 能调工具的 LLM"** → 这只是 2023 年的定义。2026 年的 Agent 是 Model + Scaffolding + Harness 的完整系统——工具调用只是 Harness 的一个组件。
- **"AI Agent 会自己思考"** → Agent 不会思考。它是 LLM 输出指令 → Harness 执行 → 结果注入上下文 → LLM 看到新上下文输出新指令的交替循环。"智能"来自 LLM，"可控"来自 Harness。
- **"所有任务都需要 Agent"** → 如果流程是固定的（如每日汇总邮件），用 Workflow（预定义代码路径）更可靠、更便宜。Agent 以延迟和成本换取灵活性——只在流程不确定时才值得。

---

## 回连

- 概念 18（Function calling）— Function calling 是 Agent 循环的原子操作
- 概念 28（Harness Engineering）— Harness Engineering 是 Agent 三层的"Harness"层的系统化
- 概念 30（多 Agent 协作）— 多 Agent = 多个这样的三层系统协作

---

## 来源

- hello-agents Ch1 "初识智能体" — 传统Agent演进五阶梯、LLM Agent 范式转移
- hello-agents Ch2 "智能体发展史" — PSSH 假说、MYCIN/SHRDLU/ELIZA、明斯基心智社会、三大流派融合
- hello-agents Ch4 "智能体经典范式构建" — ReAct/Plan-Solve/Reflection 从零实现
- AI Engineering Phase 14.12 — Anthropic Workflow Patterns（5个标准模式 + Workflow vs Agent 决策框架）
- learn-claude-code s01 "Agent Loop"
- agentic-design-patterns Ch1-6 — Agent 设计模式基础层到高级层
- 研究缓存 concept-27-agent-loop.md — Agent 循环定义与最新实践：HuggingFace Agent Glossary、美团 Agent"小美"、NVIDIA Nemotron 3 Ultra、OpenJarvis 本地 Agent 框架、Agent Arena 排行榜（15 条，2026-06-07）
- 研究缓存 concept-28-harness-engineering.md — Harness 最新实践

## 关联概念
- [[learning/AI工程师/lessons/概念27-Agent基础循环.md|Agent基础循环]]
