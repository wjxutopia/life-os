---
aliases:
  - "Agent-Skills"
---
# 概念 34 — Agent Skills 编写与管理

**状态**: 初稿 | **可信度**: 🟡 缓存+课程 | **最后更新**: 2026-06-07

---

## 钩子（3 选 1，默认 **A**）

**选项 A：反常识/认知冲突** ✅ 默认

Tool 管"能做什么"（调 API、读文件、发邮件）。Skill 管"怎么做好"（完整工作流+领域经验+输出标准）。

Tool 是无状态的原子操作——`search_web(query)` 返回搜索结果。Skill 是有状态的多步流程——"当用户说'最近 AI 有什么'，先判断要日报还是精选→选正确的 API 端点→把'过去 24 小时'转成 ISO 时间→调用→把返回的 ISO 时间戳转成'2 小时前'"。

Skill 封装了领域专家的完整方法论，不只是"调用哪个工具"。理解了 Skills 和 Tools 的边界，你才能设计出好的 Agent 扩展。

> 故事方向：用"AIHOT 日报 Skill"的完整设计过程展开——从用户说"今天 AI 圈有什么"到最终输出的每一步。展示 Skill 封装的是什么：不是"调什么 API"，是"这个领域的问题怎么做"。

**选项 B：数据震撼**

SKILL.md 格式正在成为跨 Claude Code / Codex CLI / Cursor / OpenCode / OpenClaw 的通用 Agent 扩展标准。微软 SkillOpt（上线一周 3.3k stars）：将 SKILL.md 当作可训练状态来优化——用 epoch/batch/validation gate 的训练范式迭代 skill 文档。52 个评测单元全部最佳或并列最佳，GPT-5.5 平均提升 +23.5 分。

社区出现"书籍→Skill"管线：Claude Opus 4.8 把一本书提炼为可调用的 AI Skill——45 分钟、约 30 万 token、成本不到 20 元人民币。保留原书框架命名和思维模式。

> 故事方向：Skills 从"人工手写"到"AI 自动生成"到"训练范式优化"的演进——当前所处的位置是 2.5 代（AI 生成+人工调优）。

**选项 C：结果前置**

Skill 的核心构成：触发条件（什么时候加载）→ 工作流（遇到这类问题怎么做）→ 领域知识（这类问题特有的术语/约束/陷阱）→ 输出格式（面向用户的最终呈现）。

四个组件对应四个设计问题：① 用户会说什么来触发这个 Skill？② 解决这类问题的标准步骤是什么？③ 这个领域有哪些新手不知道但专家烂熟于心的坑？④ 用户期望看到什么样的最终产出？

> 故事方向：四个设计问题逐一展开——每个用一个具体的 Skill 设计案例说明。

---

## 一句话总结

Skills 是结构化的领域知识注入——封装了"怎么做好"的完整方法论（触发条件+工作流+领域知识+输出格式）。与 Tools 的区分：Tool 管"能做什么"（无状态原子操作），Skill 管"怎么做好"（有状态多步流程）。SKILL.md 正在成为跨 Agent 的通用扩展标准。Skill Distillation + SkillOpt 代表了 Skills 从"手写"到"训练"的演进方向。

---

## 核心概念

### Skills vs Tools vs MCP vs Subagents

| | Tool | Skill | MCP | Subagent |
|---|---|---|---|---|
| 管什么 | 能做什么 | 怎么做好 | 能连什么 | 谁来做 |
| 粒度 | 原子操作 | 多步流程 | 通信协议 | 独立 Agent |
| 状态 | 无状态 | 有状态 | 协议层 | 有状态 |
| 例子 | `read_file()` | "当用户要分析财报时..." | MCP Server 提供数据库连接 | 并行代码审查子 Agent |

### 渐进式披露机制（来自 agent-skills-with-anthropic Ch2）

Skills 不会全部加载到上下文——按需分层：

- **YAML 元数据**：**总是加载**。Agent 扫一眼就知道这个 Skill 干什么、什么时候触发。只占几十 token
- **Markdown 指令正文**：**触发时加载**。Agent 判断用户意图匹配 Skill 描述时才加载完整工作流。占几百到几千 token
- **脚本+资源**：**按需加载**。工作流执行到需要时才读取

这个机制解决了关键问题——Agent 维护 50 个 Skills，每次对话只加载其中 1-3 个的完整内容，不挤爆上下文。

### 具体结构：分析营销活动 Skill（来自 agent-skills-with-anthropic Ch2）

```
analyzing-marketing-campaign/
├── SKILL.md             # 主流程：任务描述、输入输出、公式、流程
└── references/
    └── budget_relocation_rules.md  # 参考规则按需加载

SKILL.md 核心内容：
---
name: analyzing-marketing-campaign
description: 分析多渠道数字营销数据，计算转化漏斗、效率指标，给出预算调整建议
---
## 任务流程
1. 读取数据 → 2. 计算 CTR/CVR → 3. 计算 ROAS/CPA → 4. 输出对比表格+预算建议
## 公式
CTR% = Clicks/Impressions*100, CVR% = Conversions/Clicks*100, ROAS = Revenue/Spend
```

这个例子展示 Skill 封装了什么：不是"让 Agent 读 Excel"（Tool），而是"做营销分析的完整方法论"——指标计算、对比维度、输出格式。整套方法论封装在一个文件夹里，任何 Agent 加载后都能执行。

### Skill Distillation（技能提炼）

2026 年 5 月新概念：不同于知识蒸馏（压缩模型权重）或 RAG（检索事实），技能提炼是第三种知识转移——前沿大模型（Opus 4.7/GPT-5.1）负责撰写标准化 SKILL.md，本地小模型（Qwen 35B/Gemma 26B）执行这些文件。

本质：提取并转移操作流程——大模型当教师（设计流程），小模型当执行者（跑流程）。回连概念 20（端云协同）——Skills 是端云协同的具象化：云侧大模型设计流程，端侧小模型执行流程。

### SkillOpt：Skills 的训练范式

微软 2026 年 5 月开源（上线一周即获 3.3k stars，后续增长至 ~4.3k）。核心思想：将 SKILL.md 当作可训练状态——用 ML 训练的 epoch/batch/validation gate 范式迭代 skill 文档，而非靠人工手写或一次性生成。

流程：Optimizer 模型分析 rollout 轨迹→生成增/删/改编辑→仅在验证集上严格提升时才接受修改。产出物：300-2000 token 的 `best_skill.md`。部署时零额外推理开销。

结果：6 个基准×7 个模型×3 种 harness = 52 个评测单元全部最佳或并列最佳。GPT-5.5 平均提升 +23.5 分。

### Voyager：技能库的原型架构（来自 AI Engineering Phase 14.10）

2026 年所有技能系统的理论基础来自 Voyager（Wang et al., TMLR 2024, arXiv:2305.16291）。Voyager 将可执行代码视为技能，首次系统化定义了三个核心组件：

**1. 自动课程（Automatic Curriculum）**：好奇心驱动的任务提案器，基于 Agent 当前技能集和环境状态选择下一个任务——总是在"最近发展区"（当前能力略上方）探索。对生产环境：定期运行"缺失检查"——给定当前技能库和领域描述，哪些技能还没覆盖？

**2. 技能库（Skill Library）**：每个技能 = 命名代码块 + 描述 + 嵌入。新技能在任务成功后写入。检索：任务描述嵌入 → top-k 相似技能 → 从检索到的原语组合新技能。这直接对应 Claude Agent SDK 的 2026 技能架构——按需加载、按相似度检索。

**3. 迭代提示机制（Iterative Prompting）**：失败时 Agent 收到执行错误 + 环境反馈 + 自我验证输出 → 精炼技能。等价于 Self-Refine 模式应用于代码生成，以环境为验证器。

三个容易踩坑的地方：
- **技能库腐烂**：同一个技能以稍有不同的描述写入 10 次。修复：写入时去重，检索只返回一个
- **组合技能漂移**：父技能依赖的子技能被精炼了。修复：版本化（parent 钉到 v1，不自动拿到 v3）
- **检索退化**：技能库超过几百个后向量检索质量下降。修复：补充标签过滤 + 硬约束（"只查 category=tooling"）

Voyager 之后，技能从"prompt engineering"变成了一等工程对象——可注册、可检索、可组合、可版本化、可从失败中精炼。

---

## 故事锚点

2025 年，Agent Skills 还只是"给 Agent 写一段提示词告诉它怎么做"。

2025 年底到 2026 年初，Claude Code 的 Skills 系统让社区看到了一个新范式——把"怎么做好一件事"封装为 SKILL.md。格式开始标准化：触发条件/工作流/领域知识/输出格式。

2026 年 3 月，社区发现了更惊人的用法——"书籍→Skill"。拿 Claude Opus 4.8，把一整本书的知识提炼为一个可调用的 Skill。45 分钟、约 30 万 token、成本不到 20 元人民币。

2026 年 5 月，两个里程碑事件：Anthropic 提出 Skill Distillation 概念——大模型设计 Skill、小模型执行。微软开源 SkillOpt——用 ML 训练的方法优化 SKILL.md，在 52 个评测单元上全部最佳。

Skills 从一个"写提示词"的任务变成了一个"训练工程"的学科。 [来源: agent-skills-with-anthropic Ch1-6 + 研究缓存 concept-34]

---

## 常识纠正

- **"Skill = 一段 prompt"** → Skill 包含触发条件/工作流/领域知识/输出格式四个组件，prompt 只是工作流的一部分。
- **"写 Skill 是门手艺"** → SkillOpt 证明了 Skills 可以用 ML 方法优化——不再纯靠"写得好"。
- **"Skills 是 Claude Code 特有功能"** → SKILL.md 正在成为跨 Agent 的通用格式——Codex CLI/Cursor/OpenCode/OpenClaw 都在跟进。

---

## 回连

- 概念 18（Function calling）— Tool 是函数调用，Skill 封装了"什么时候调哪个函数、怎么处理结果"
- 概念 20（训练流水线）— SkillOpt 复用了 ML 训练的 epoch/验证集/学习率衰减等概念
- 概念 29（AI 编程 Agent）— Skills 是四层扩展体系的第一层

---

## 来源

- agent-skills-with-anthropic Ch2 "Why Use Skills 1" — Skill 定义、渐进式披露机制、SKILL.md 目录结构、营销分析案例
- agent-skills-with-anthropic Ch4 "Skills vs Tools, MCP, and Subagents" — 四者边界对比
- agent-skills-with-anthropic Ch6 "Creating Custom Skills" — 自定义 Skill 编写实践
- AI Engineering Phase 14.10 "Skill Libraries (Voyager)" — 技能库三组件架构、action-space-as-code、迭代精炼、常见失败模式
- 研究缓存 concept-34-agent-skills.md（16 条，2026-06-07）
- 微软 SkillOpt 论文+代码（2026-05）
- Wang et al., "Voyager" (TMLR 2024, arXiv:2305.16291)

## 关联概念
- [[learning/AI工程师/lessons/概念34-Agent-Skills.md|Agent-Skills]]
