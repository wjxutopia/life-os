---
aliases:
  - "多Agent协作"
---
# 概念 30 — 多 Agent 协作

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：结果前置** ✅ 默认

不是所有多步骤任务都需要多 Agent。很多场景下单一 Agent + Workflow 就够了——预定义代码路径编排，流程固定可预测。Agent 以延迟和成本换取灵活性——多 Agent 更贵更复杂，只在单一 Agent 不够时才值得。

判断框架：单一 Agent 的上下文窗口被稀释→多 Agent 分工。跨领域专业需要不同工具链→多 Agent 各领域专用。单点故障风险不可接受→多 Agent 冗余。

> 故事方向：以"要不要多 Agent"为决策主线——从单一 Agent 的局限出发，逐一判断三个条件（上下文/专业化/冗余），在每个条件满足时引入多 Agent 架构。

**选项 B：数据震撼**

2026 年生产部署统计：Orchestrator-Worker 模式占 ~70% 的多 Agent 系统部署。KPMG 2026 Q1：54% 组织已部署 AI Agent，73% 尝试跨部门 Agent 自动化。Deloitte 预测：2026 年底超过 50% 大型企业将部署自主 AI Agent 管理多步工作流。Gartner 将多 Agent 系统列为 2026 年十大战略技术趋势之一。

单体 Agent 的局限：上下文窗口有限、跨领域专业稀释（通用模型在垂直领域比专用模型低 27% 成功率）、单点故障风险。

> 故事方向：三类生产数据 + 三个局限展开。

**选项 C：悬念揭秘**

多 Agent 在工程落地时，最大的问题不是"Agent 怎么协作"——是消息基础设施。Agent A 崩溃后 Agent B 没了上下文；一个 Agent 超时拖垮整个协作链；多个 Agent 同时请求同一资源引发死锁。

Apache RocketMQ 2026 年 6 月专门为 AI Agent 发布了消息引擎——Lite-Topics（动态通信频道，无需事先声明）、有序消息（同一任务按顺序投递）、智能流量整形（检测到下游过载自动降速）。这些不是"用消息队列就能解决"的——传统 MQ 为微服务设计，Agent 场景需要动态拓扑和不确定延迟。

> 故事方向：从三个基础设施故障案例展开——状态丢失、级联故障、突发负载——展示为什么 Agent 协作需要专用的消息基础设施。

---

## 一句话总结

多 Agent 协作 = 多个 Agent 分工、通信、协调完成单一 Agent 无法胜任的复杂任务。五种架构模式：Orchestrator-Worker（~70% 生产部署）、Pipeline、Hierarchical、Swarm、Market-based。前置决策：不是所有任务都需要多 Agent——Workflow 经常就够了。关键基础设施：Agent 专用消息引擎（动态拓扑、有序消息、流量整形）。

---

## 核心概念

### 前置决策：Workflow vs Agent

来自 Anthropic *Building Effective Agents* 的核心框架：

**Workflow**：LLM 和工具通过预定义代码路径编排。A→B→C 顺序固定。优点：可预测、低延迟、低成本。缺点：不能应对意外。

**Agent**：LLM 动态指导自身流程。自己决定下一个工具是什么、什么时候停。优点：灵活、能应对意外。缺点：延迟高、成本高、可能失控。

工程原则：**从最简单的方案开始，仅在必要时增加复杂性。** Agent 以成本和延迟换取灵活性——先问"这值得吗"。

五个标准 Workflow 模式（不需要 Agent 也能用）：
- Prompt Chaining：A 的输出作为 B 的输入
- Routing：分类 → 分发到不同处理器
- Parallelization：同时跑多个子任务 → 合并
- Orchestrator-Worker：一个调度器分配任务
- Evaluator-Optimizer：生成→评估→改进循环

### 五种多 Agent 架构模式

| 模式 | 占比 | 结构 | 适用场景 |
|------|------|------|---------|
| Orchestrator-Worker | ~70% | 一个调度器拆任务→分配给专业 Worker→汇总 | 结构化任务分解 |
| Pipeline | ~10% | A→B→C 顺序流转 | 流程固定的内容创作/代码审查 |
| Hierarchical | ~8% | CEO→Manager→Executor 层层委托 | 复杂组织级任务 |
| Swarm/Choreography | ~7% | 去中心化，Agent 直接通信 | 动态探索性任务 |
| Market-based | ~5% | Agent 竞标任务，系统选最优 | 资源优化场景 |

### 通信协议的三层体系（来自 hello-agents Ch10）

多 Agent 协作依赖三个层次的通信协议：

**MCP（工具层）**：智能体↔工具。Anthropic 提出。核心设计哲学：上下文共享——MCP Server 不仅提供工具调用，还提供代码结构、依赖关系、提交历史等上下文，让 Agent 做出更智能的决策。标准化接口让不同开发者写的工具可以无缝集成——写一个 MCP Server，所有 Agent 都能用。

**A2A（协作层）**：智能体↔智能体。Google 提出。核心设计哲学：对等通信——每个 Agent 既是服务提供者也是服务消费者，避免中心化协调器瓶颈。Agent 主动发起请求，也可以响应其他 Agent 的请求。

**ANP（网络层）**：大规模智能体网络。开源社区维护。核心设计哲学：去中心化服务发现——成百上千个 Agent 的网络中，如何让 Agent 找到需要的服务？服务注册/发现/路由机制让 Agent 动态发现网络服务，无需预配置所有连接。

三层关系：MCP 解决"怎么连工具"→ A2A 解决"怎么跟别的 Agent 对话"→ ANP 解决"怎么在 Agent 海里找到对的 Agent"。

Apache RocketMQ AI 专用消息引擎解决三个 Agent 协作特有问题：

**状态丢失**：Agent A 崩溃→Agent B 失去上下文。传统 MQ 不保存"Agent 间的对话状态"。Lite-Topics 让恢复不仅是"重发消息"还有"重建对话上下文"。

**级联故障**：Agent A 超时→Agent B 等待→Agent C 等待→整条链超时。有序消息+超时传播——下游 Agent 能区分"上游超时了（值得等）"和"上游挂了（不必等）"。

**突发负载**：10 个 Agent 同时请求同一个数据库。智能流量整形检测到下游过载→自动降速→避免雪崩。

---

## 故事锚点

2025 年，大多数 AI Agent 部署还是"单体"——一个 Agent 处理所有事。

2026 年 Q1，KPMG 的调查数字出来了：54% 的组织已部署 AI Agent，73% 尝试跨部门自动化。单 Agent 的局限开始暴露——一个 Agent 的上下文窗口装不下跨部门的业务知识，通用模型在垂直领域的成功率比专用模型低 27%。

2026 年中，Orchestrator-Worker 成为事实标准——70% 的多 Agent 系统用这个模式。一个调度器拆解任务，多个专业 Worker 各管一摊，调度器汇总。阿里云的 RocketMQ 团队发现，Agent 协作和微服务协作看似相似实则不同——Agent 需要动态拓扑（Agent 间的关系随任务变化）、长时间会话（一个任务可能持续数小时）、不确定延迟（LLM 推理时间不可预测）。他们专门为 Agent 设计了新的消息引擎。

多 Agent 不再是"前沿实验"——它是大规模 Agent 部署的标配。 [来源: 研究缓存 concept-30-multi-agent.md + hello-agents Ch10]

---

## 常识纠正

- **"多 Agent 比单 Agent 好"** → 多 Agent 的通信开销和协调复杂度是单 Agent 的数倍。只在单 Agent 不够时才用多 Agent。
- **"Agent 之间用 HTTP 通信就行"** → 点对点 HTTP 在 Agent 崩溃时上下文全丢。需要支持状态保持和会话恢复的消息基础设施。
- **"Orchestrator 是中心化瓶颈"** → 大多数场景下 Orchestrator 不是瓶颈——LLM 推理延迟远大于调度延迟。但在极端高频场景下可能需要去中心化方案（Swarm）。

---

## 回连

- 概念 19（MCP 协议）— A2A 是 Agent 间协作的通信标准
- 概念 27（Agent 基础循环）— 多 Agent = 多个 Agent 三层系统通过消息基础设施协作
- 概念 31（Agent 记忆）— 多 Agent 共享记忆是协作的基础——没有共享记忆就没有上下文传递

---

## 来源

- 研究缓存 concept-30-multi-agent.md（18 条，2026-06-07）
- hello-agents Ch10 "智能体通信协议" — MCP/A2A/ANP 三种协议设计理念对比、通信协议核心价值
- agentic-design-patterns Ch7 "Multi-Agent"、Ch15 "A2A"
- Apache RocketMQ AI 消息引擎（2026-06）

## 关联概念
- [[learning/AI工程师/lessons/概念30-多Agent协作.md|多Agent协作]]
