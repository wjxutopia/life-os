---
title: "AI-Native Startup 四阶段框架"
type: concept
created: 2026-06-10
updated: 2026-06-10
sources:
  - wiki: "[[wiki/sources/The Founders Playbook]]"
    raw: "[[raw/articles/The founder's playbook Building an AI-native startup.md]]"
confidence: high
summary: "Anthropic 提出的 AI 时代创业四阶段：Idea（验证问题）→ MVP（验证方案）→ Launch（建立公司）→ Scale（建立护城河）"
tags:
  - AI-native
  - startup
  - 创业方法论
  - Claude
---

# AI-Native Startup 四阶段框架

Anthropic 在 The Founder's Playbook 中提出的框架，将 AI 时代创业重新映射为四个阶段。每阶段有明确的目标、退出标准和独特挑战。

## Idea 阶段：验证问题

**核心问题**：这值得做吗？（Is this worth building?）

**目标**：收集 solid evidence，证明真实问题存在且方案有效，**先不写一行生产代码**。

**退出标准**：问题-方案匹配（problem-solution fit）—— 能答是三题：
1. 问题是真实且具体的？（能说出谁、多频繁、多严重、当前怎么应对）
2. 方案解决的是验证揭示的真正问题（不一定是最初假设的那个）？
3. 有足够信号 justify building？

**关键练习**：
- 用 Claude 精准化问题假设（"合同审查太慢"→"中市场公司法务部每合同审查耗时3天+，因为红线和版本管理靠邮件线程"）
- 用 Claude 当魔鬼代言人找反面证据
- 竞品地图 + 竞品评论合成找未满足需求
- 设计用户访谈问题 + 审核是否引导性/未来导向性问题
- 每 5 次访谈后合成支持/挑战证据列表
- 最后才用 Claude Code 建轻量原型（仅核心交互，拿去给真实用户碰）

**阶段陷阱**：把"有 prototype"当"验证通过"——42% 失败因为做了没人要的东西，AI 让这个数字只会更高。

## MVP 阶段：验证方案

**核心问题**：到底先做什么？（What exactly should we build first?）

**目标**：把验证过的问题转化为真正被用户使用、留存、付费的产品。**MVP 仍然是证据收集阶段，不是建设阶段。**

**退出标准**：真实 PMF 证据——留存/付费/推荐指标。两个 litmus test：
- Sean Ellis Test：问用户"不能用了会怎样？"超过 40% 答"非常失望"→ PMF 信号
- 努力测试：PMF 前 retention 靠创始人不断推，PMF 后产品自己 pull——不需要英雄般的创始人能量维持

**关键练习**：
- 先架构后 Build：用 Claude 定义架构原则 → 写入 CLAUDE.md → Claude Code 在护栏内构建
- Scope Doc 防范围蔓延：写给 AI 和人的范围文档（做什么、不做什么、什么条件下加新）
- Session 模板：架构文档 + 本 session 任务 + 约束 → 构建 → 更新架构文档
- 安全 review：部署前用 Claude 做首轮安全扫描（但替代不了专业工具 + 人工审查）
- 测量框架先行：在第一个用户来之前定义什么算 PMF vs 噪音

**阶段陷阱**：
- AI 技术债：无 spec 无 scope doc → 每次 session 重新推导架构 → 代码库无统一心智模型
- 虚假 PMF：早期动量来自朋友/投资组合公司/HN 头条 ≠ PMF
- 零摩擦范围蔓延：加 feature 只需一个下午 → 产物不断扩张失去方向
- 安全盲区：代码能跑≠安全，没有自然反馈告诉你漏洞存在

## Launch 阶段：建立公司

**核心问题**：如何从产品变成公司？（How does a product become a business?）

**目标**：把早期 traction 转化为可重复、可持续的增长引擎。**创始人的角色从 builder 变成系统设计者。**

**退出标准**：
1. 增长可重复、渠道驱动（CAC/LTV/Payback Period 可解释）
2. 产品能承受生产负载（infra 加固、安全合规就绪）
3. 运营不依赖创始人（流程存在、自动化到位、你不亲自处理 support/triage/sprint planning）

**关键练习**：
- 用 Claude Code 做架构审计 → Claude 排序修复优先级
- 用 Claude Cowork 审计创始人当前运营负载 → 分类：全自动化 / 需要人但不需要你 / 真正需要创始人判断
- 安全合规变成产品工作流而非一次性项目
- 设计轻量 PM 操作系统：sprint cadence + spec 模板 + bug triage 决策树 + 周报自动编译

**阶段陷阱**：
- 技术债到期：MVP 时的捷径现在每天付利息
- 创始人变成瓶颈：决策积压一周、只有你知道答案、运营任务只在你想起来时才做
- 安全合规不能再推迟：真实用户 + 真实数据 = 真实暴露风险
- 过早扩张：新市场引入新变量 → 丢失数据解读能力 + 忽视原始用户群

## Scale 阶段：建立护城河

**核心问题**：如何让公司不需要你也能持续？（Can the company sustain without you?）

**目标**：建立可防御的竞争壁垒，创始人的日常工作从产品转向公司本身。

**退出标准**（三选一）：
1. 可持续盈利 + 不再需要外部资本
2. IPO-ready
3. 被收购

**护城河三要素**：
1. **领域专业知识编码化**：创始人知道的所有行业知识 → 结构化 context → Skill → 产品专属逻辑（竞争对手的通用 AI 搞不定的边缘案例）
2. **用户数据飞轮**：使用越多 → 反馈越多 → 产品改善越多 → 使用更多。数据是时间锁定、上下文特定的，复制不了
3. **工作流锁定**：用户在你的产品上建了自动化、训练了团队、接了数据源 → 切换成本从"产品选择"变成"全栈运营项目"

**关键练习**：
- 瓶颈地图：哪些工作流你离开一周就停摆？
- 企业级 gap analysis：选三个理想客户，Claude 生成文档/SLA/支持基础设施差距清单
- GTM 基建：分析师关系策略、销售 playbook、投资者指标叙事 —— Chat 设计 + Cowork 执行 + Code 建 demo/API ref
- 边缘案例测试套件：每发现一个竞争对手会搞错的案例，加一条测试 → 测试集就是护城河地图
- 数据飞轮叙事：Claude 分析用户行为 → 识别三个最高信号模式 → 改产品 → 写成 moat narrative 用于 GTM

## 四阶段 Claude 产品使用权重

| | Chat | Cowork | Code |
|---|---|---|---|
| Idea | ★★★ 研究/验证 | ★★ 客户发现运营 | ★ 轻量原型 |
| MVP | ★★ 架构设计/scope | ★ 反馈循环 | ★★★ 主力构建 |
| Launch | ★ 战略优先级 | ★★★ 运营系统 | ★★ 技术债修复/安全 |
| Scale | ★ GTM 战略 | ★★★ 执行层 | ★★ 企业基建/集成 |

这与 [[wiki/concepts/脚本-Skill-Agent三层金字塔]] 形成映射：Chat=脚本级快速交互，Cowork=Skill 级知识工作自动化，Code=Agent 级动态工程。
