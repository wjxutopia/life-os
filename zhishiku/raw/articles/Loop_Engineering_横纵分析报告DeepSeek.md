# Loop Engineering：当"写提示词"成为过去，AI编程进入循环时代

> 研究时间：2026年6月10日 | 所属领域：人工智能 / 软件工程 / AI Agent | 研究对象类型：概念

---

**先问一个问题：你有多久没有亲手敲过一行代码了？**

2026年的某个深夜，Anthropic的Claude Code负责人Boris Cherny在X上发了一条推文："I don't prompt Claude anymore. I have loops running that prompt Claude and figuring out what to do. My job is to write loops."

我不再给Claude写提示词了。我有循环在运行，它们会提示Claude、判断下一步做什么。我的工作是写循环。

几乎同一时间，开源agent框架OpenClaw的创始人Peter Steinberger发了一条几乎一模一样的：

"You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents."

你不应该再手动提示编程agent了。你应该设计那些会提示agent的循环。

两条推文相隔不到72小时。这不是巧合。当两个在AI工程化最前沿的人在同一时刻说出同一句话，它指向的是一个正在迅速成型的共识：AI编程的范式正在发生根本性转移。

这东西现在的名字就叫：**Loop Engineering —— 循环工程**。

---

## 目录

1. [一句话定义](#一句话定义)
2. [纵向分析：从Ralph Wiggum到软件工厂的进化史](#纵向分析)
3. [横向分析：竞争图谱与范式对比](#横向分析)
4. [横纵交汇洞察](#横纵交汇洞察)
5. [信息来源](#信息来源)

---

## 一句话定义

**Loop Engineering（循环工程）是一种AI Agent的工程范式：开发者不再逐轮手动向AI发送提示词，而是设计一个能自动迭代的系统——这个系统会自主发现任务、分配工作、执行、观察结果、基于反馈修正，并重复这一过程直到达成可验证的目标。**角色的核心转变：从"亲自操作的魔法师"变成"设计自动化工序的工程师"。

---

## 纵向分析

### 萌芽：一个叫Ralph Wiggum的Bash脚本

任何概念的诞生都不是一瞬间的。Loop Engineering这件事，如果画一条时间线，它的起点不在2026年，也不在任何大公司的会议室里。它从一个叫Geoffrey Huntley的澳大利亚开发者的深夜实验开始的。

2024年底到2025年初，Huntley跟所有AI辅助编程的开发者一样，每天在终端里敲prompt，等着Claude或者别的模型返回结果。但他注意到一个模式：绝大多数时候，他的工作不是在"写代码"，而是在"写提示词让AI写代码，然后检查，如果不对就再写一版提示词，然后继续"。这个过程是机械的，是可预测的，而且最要命的是——他作为人类是整个流程的瓶颈。

于是他写了一个脚本。只有几行：

```bash
while :; do cat PROMPT.md | agent; done
```

一个无限循环。把提示词写在文件里，每次循环读入、丢给agent执行、执行完继续，不停下来。直到外部条件（测试通过、lint检查干净、类型检查无错误）判定工作完成，人类才介入。

这个名字起得极其精妙。他管它叫 **Ralph Wiggum Loop**——致敬《辛普森一家》里那个角色。Ralph Wiggum在剧中是个"不太聪明但从不放弃"的孩子。这个命名自带传播性：它降低了严肃工程实践的心理门槛，让一个无限循环的Bash脚本有了近乎meme的感染力。

2025年6月，Huntley在旧金山一个15人的小型开发者聚会上首次公开演示Ralph Loop。他现场直播Ralph通宵自主编程——当开发者睡着的时候，Bash脚本驱动AI在终端里迭代了一整夜。第二天早上，代码仓库被填满了。当场有开发者说出了一句后来被反复引用的话："80-90%的SaaS产品可以在一个晚上被AI复制出来。"

这句话吓到了在场的不少人。但这才是故事的开始。

### 扩散：从黑客松奇观到社区裂变

2025年7月，Huntley正式在博客上发表了Ralph Loop的技术细节。社区的反应分两拨。

一拨人看到了生产力革命。传统的AI编程模式是"逐轮对话"——写提示词、等回复、检查、修改提示词、再等——每次等30秒到一分钟。如果一个问题需要50轮迭代才能解决，人类就要在屏幕前等50分钟，其中90%的时间花在"等待模型响应"上。Ralph Loop把这个等待时间归零了：你写好触发条件，离开屏幕，回来时工作已经完成。

另一拨人看到了危险。一个无限循环，驱动一个没有真正判断力的模型，在代码库里自由修改——这难道不是灾难的配方吗？

2025年8月，YC组织了一场AI Agent黑客松。有好几个参赛团队直接采用了Ralph Loop策略——把Claude Code放在GCP实例上，写一个Bash无限循环，然后去睡觉。有一个团队第二天早上醒来，发现他们的agent在无人在场的情况下迭代了1,100多次，产出了一整套代码仓库。

一晚上，0次人工干预，1,100次迭代。

到2025年9月，Huntley又干了一件事，这件事比之前的Ralph Loop本身更加震撼：他让Ralph从头构建了一门完整的编程语言，取名叫 **Cursed**。这门语言的所有关键字都是Gen Z俚语——`slay`代替`func`，`sus`代替`var`，编译器可以自举。整个项目从语言设计、词法分析器、语法分析器到代码生成，全部由Ralph Loop自主完成，Huntley只写了初始的prompt文件和验证标准。

如果你在2024年告诉我，一个Bash脚本驱动的AI能在在无人干预的情况下写出一个自举编译器，我不会信。但在2025年底，这件事就是发生了。

Ralph Loop在社区里大量裂变的同时，一个"副产品"开始出现：有开发者用Ralph接了一个5万美元的外包合同，然后让agent自动完成了全部工作，API调用成本是297美元。

297美元搞定一个5万美元的项目。这是同时令人振奋和恐惧的数据。

### 理论化：从Feedback Loop到Harness Engineering

实践跑的比理论快。但在2025年底到2026年初，理论层开始追赶上来。

**2026年1月31日**，一个叫Daniel Demmel的开发者发表了一篇博客，标题是《Feedback Loop Engineering》。这是他第一次在公开的、有体系化的文章里，把AI与人类交互的工程层级做了清晰的分层：

```
Prompt Engineering  → 上下文层（你怎么问）
Context Engineering → 信息层（你让他看见什么）
Feedback Loop Eng.  → 反馈层（他怎么做检查然后重新来）
Harness Engineering → 环境层（他在什么约束下工作）
```

Demmel的这篇文章种子不大，但影响力深。它第一次把"循环"从一种具体的Bash实现，抽象成了一层独立的工程范式——不是一个小技巧，而是整个交互架构的一层。

**2026年2月17日**，Martin Fowler的网站（软件工程领域的"梵蒂冈"）发表了一篇Birgitta Böckeler撰写的长文，标题是《Harness Engineering》。这篇文章给出了一个影响深远的定义：

> **Agent = Model + Harness**

模型本身只是推理引擎。Harness才是让它变得有用、可靠、可控的一切外围设施——工具调用权限、重试策略、审批机制、沙箱、日志审计、上下文管理。

这个公式很简单，但信息量巨大。它等于是在说：目前绝大多数团队过度关注了Model（选哪个模型、用多少参数版本），而严重忽视了Harness（这个模型在怎样的环境中以怎样的规则运行）。一个好的Harness可以让平庸的模型变得可靠；一个糟糕的Harness可以让最强的模型闯祸。

Böckeler的文章还做了一个很重要的区分：Prompt Engineering解决的是"一次调用的质量"，Harness Engineering解决的是"一系列调用的质量和安全性"。这是两个维度的问题，不能用同一个工具去解决。

Harness Engineering为Loop Engineering提供了理论基础。因为任何循环系统，本质上就是一个带有自主调度能力的Harness。

### 爆发：三条推文和一篇博客

时间推进到2026年5月底。

Boris Cherny不是普通的开发者。他之前在Meta当了七年Principal Engineer（IC8，Meta内部最高级别的个人贡献者），写了O'Reilly出版的《Programming TypeScript》，然后加入了Anthropic，成为Claude Code的负责人。

他在Anthropic内部推动了一件事：让工程师不再把Claude Code当做一个"对话工具"来用，而是把它当做一个可以定时唤醒、自主发现任务、自动执行和验证的"自动化系统"来用。他在团队内部推行的循环系统让工程师的日常代码产出提升了8倍，超过80%合并到生产环境的代码由Claude独立编写。

当他对外说出"我的工作是写loops"这句话时，他不是在描绘一个遥远的未来，他是在描述自己每天的日常工作状态。

Peter Steinberger的故事则更野生。他之前做了一个PDF框架叫PSPDFKit，经营了13年后出售。然后他做了一个周末项目叫OpenClaw，本质上是一个开源的多agent框架。但当他开始把agent跑在循环里的时候，事情失控了——他的月token成本一度达到130万美元。如果他是个人开发者，这笔钱足以让小公司破产。但他是大公司背景的连续创业者，他有资源承担这个成本。而且他看到了这个成本背后对应的产出：一群agent在无人干预的情况下持续产出可用的代码。

OpenAI也没闲着。他们做的Codex App（不要和之前的Codex API搞混）在2026年初开始原生支持Automations（自动化编排）和Sub-agents（子代理分离）功能。Anthropic在2026年3月为Claude Code发布了hooks和`/loop`命令，正式将循环放入产品功能中。到6月，Anthropic甚至将Claude Cowork的速率限制翻倍——为Loop Engineering提供了更大的token预算。

**2026年6月7日**，Addy Osmani——Google的工程师、高产的技术博客作者——发表了他那篇后来被引用无数次的博客，标题就叫《Loop Engineering》。

Osmani做了一件关键的事：他把Boris和Peter的实践，加上Demmel的层次模型，加上Böckeler的Harness理论，加上他自己的实践经验，**全部系统化了**。他定义了Loop Engineering的六个核心原语（Six Primitives）：

| 原语 | 在循环中的角色 | 缺失时的后果 |
|------|--------------|-------------|
| **Automations**（自动化调度） | 按计划发现和分类任务 | 你手动检查CI、issues和diffs |
| **Worktrees**（工作树隔离） | 隔离并行agent的工作副本 | 两个agent互相覆盖文件 |
| **Skills**（技能知识库） | 项目知识固化在磁盘 | Agent每次重新猜测规范 |
| **Connectors**（连接器） | 连接Issues、DB、Slack、API | Agent只能看到文件系统 |
| **Sub-agents**（子代理） | 分离创建者和验证者角色 | 同一个模型给自己的作业打分 |
| **State/Memory**（状态/记忆） | 持久化进度和决策 | 模型在两次运行间遗忘所有内容 |

这六个原语的底层逻辑其实很简单：**让agent能够在一个有持久记忆、有工具接入、有任务队列、有分工检查的环境中持续运行，而不是在每次对话中从零开始**。

这篇文章在6月7日发出，48小时内，全球多个技术媒体跟进报道。中文社区的腾讯新闻和网易新闻在6月8日发表解读文章，标题是《AI编程剧变：Loop工程登场，提示词工程时代走向终点》。MindStudio在6月9日发表了长篇技术解读《What Is Loop Engineering? The New Meta for AI Coding Agents》。到6月10日，这个概念已经完全出圈了。

### 进化路线：从简单循环到多层架构

回头梳理一下Loop Engineering的进化路线，能看到一条非常清晰的路径：

**2022年10月**，Yao等人的ReAct论文（arXiv:2210.03629）奠定了agent循环推理的理论基础。ReAct模式——Thought → Action → Observation循环——本质上就是在说：agent不应该一次调用就给出答案，应该先思考、再行动、观察结果、再思考。

**2025年上半年**，AI辅助编程工具（Copilot、Cursor、Claude Code早期版本）开始普及，"vibe coding"概念出现——开发者用自然语言描述需求，AI生成代码。

**2025年7月**，Ralph Loop诞生。首次用极简的Bash脚本实现了agent的自主循环运行。这是"由下而上"的草根创新。

**2025年底**，YC黑客松上大规模验证了Ralph Loop模式。社区开始认真讨论"无人在场的agent自主开发"。

**2026年1月**，Demmel提出Feedback Loop Engineering的理论分层。

**2026年2月**，Böckeler提出Harness Engineering，定义Agent = Model + Harness。

**2026年3月**，Anthropic发布Claude Code的hooks和/loop命令，标志着厂商开始在产品层面支持Loop模式。

**2026年5月底-6月初**，Cherny和Steinberger的标志性声明，加上Osmani的系统化阐述，标志着Loop Engineering从实践和技术概念正式成为被主流社区认可的独立工程范式。

这条路径有一个很有意思的特征：**它是由草根实践推动，经由学术/理论层回收和命名，最后由大厂产品化的一条路**。不是大厂先在实验室里设计好再推广，而是开发者自己在终端里摸索出来，然后被学界和厂商捕获、命名、标准化。这种"自下而上"的创新路径在AI领域其实很少见——大多数时候是论文先出，然后开源实现，然后产品化。Loop Engineering反过来了。

### 当前状态：2026年6月的截面

站在2026年6月10日这个时间点，Loop Engineering处于什么状态？

**产品层面**：Claude Code和OpenAI Codex App已经原生支持六大原语中的全部组件。OpenClaw作为开源替代方案也在快速追赶。Cursor和Windsurf支持部分功能但还没有完整的Loop Engineering体系。

**社区层面**：Hacker News和Reddit上讨论热度很高，整体态度是"兴奋但谨慎"。开发者认可方向，但大量反馈集中在几个实际痛点上：token成本如何控制、验证标准如何设定、长任务的稳定性如何保证。

**实践层面**：Anthropic内部已经实现了8倍的代码产出提升。OpenAI内部周活跃用户达到300万。Peter Steinberger的130万美元月账单虽然极端，但它证明了"花很多钱确实能干成很多事"。

**理论层面**：学术圈已经开始跟进。2026年有至少5篇与agent loop相关的论文在arXiv上发布，包括关于agent循环的结构性弱点分析（如"A Scheduler-Theoretic Framework"）、关于循环可靠性的框架设计（如"Agentic Problem Frames"）等。

一个值得注意的点是：Loop Engineering目前最成功的使用者——Boris Cherny、Peter Steinberger、Andrej Karpathy——都有一些共同特征：顶级工程师、有充分的token预算、对系统架构有深刻理解。这意味着目前的Loop Engineering门槛还很高。它不是那种"装上就能用"的技术。它要求使用者同时拥有架构设计能力、对agent行为的直觉判断、以及足够的API预算。

---

### 一个有趣的周期：Karpathy的AutoResearch

在Loop Engineering的概念在编码领域爆发的同时，Andrej Karpathy在AI研究领域做了一个高度类似的实验。

他用了一个叫AutoResearch的系统——本质上是Loop Engineering在研究领域的应用。定义研究目标、评估指标和搜索边界，然后让AI自动运行"提出假设→修改代码→运行实验→分析结果→调整假设"的循环。

在一个周末，他让AutoResearch自动运行了42个实验，其中13个产生了有效的改进。最大的一项改进——仅仅调整了一个温度参数——就将模型的平均排名误差降低了113个点。这比他手动调参的效果更好。

Karpathy在2026年Sequoia Ascent会议上说的原话："2025年12月是一个拐点。从那之后，模型处理大块任务的可靠性显著提升。我再也没有手动输入过一行代码。"

注意这个时间：2025年12月。这比Cherny和Steinberger的声明早了大约6个月。

Karpathy是一个很有意思的参照系。他没有使用"Loop Engineering"这个词——他用的是"Agentic Engineering"。但本质上说的事情是完全一样的：人类从执行者变成编排者，核心技能从写代码变成设计可自运行的验证循环。

而且Karpathy把循环思维拓展到了编码之外的领域。他做了一个叫Dobby the Butler Claw的智能家居系统：运动检测器触发循环→摄像头拍摄→视觉模型分析→识别物体（快递车、访客、可疑行为）→自动发送通知到WhatsApp。整个过程零人工交互。循环自动检测、分析、报告，人类只需要查看结果。

这说明Loop Engineering的核心思想——设计能自我执行的循环系统——其实是一个通用框架，不只是软件工程的事。它在研究、数据科学、智能家居、内容创作等任何需要"多轮迭代优化"的领域都能找到应用。

---

## 横向分析

要理解Loop Engineering在AI工程化大版图里的位置，不能只看它自己。得把它放进整个范式的演进谱系里去看，也得把它和同期竞品（或者说替代方案）放在一起比。

### 范式谱系：从Prompt到Loop的四层跃迁

AI与人类的交互范式在2024-2026年间经历了一次加速分层。如果画一个纵向剖面，是四层：

```
Factory Model（工厂模型）       ← 管理多个loop组成的软件生产流水线
Loop Engineering（循环工程）    ← 让系统自主发现任务→执行→验证→重复
Harness Engineering（管控工程）  ← 给agent构建安全可靠的运行时环境
Context Engineering（上下文工程）← 控制在有限窗口内给模型什么信息
Prompt Engineering（提示词工程）← 写好单次交互的指令
```

每一层都建立在下一层之上，但每一层的杠杆点不同。

Prompt Engineering关心的是"我怎么问"——措辞、角色设定、输出格式约束。它在2023-2024年是核心技能。但随着模型能力的提升和上下文窗口的扩大，它的边际收益在下降。一个百万token上下文的模型，不太在意你那几行system prompt写得有多"完美"——它需要的是正确的信息和清晰的目标，而不是措辞技巧。

Context Engineering关心的是"我给他看什么"——在有限（虽然没有以前那么有限了）的上下文窗口内，如何组织信息能让模型做出最好的判断。这就是为什么CLAUDE.md、AGENTS.md、SKILL.md这类文件格式开始流行——它们是上下文工程的产物，把项目知识从"每次手动解释"变成了"持久化的磁盘文件"。

Harness Engineering关心的是"他在什么约束下运行"——权限边界、重试策略、熔断机制、审批门、沙箱。它回答的是可靠性问题。Böckeler给出的公式Agent = Model + Harness，本质上就是把Model当做可替换的组件，把Harness当做工程质量的载体。

Loop Engineering是在前三层基础上加入一个新维度：**时间**。

前三层处理的都是"一个会话内"的事。Loop Engineering加上的是："如果这个会话结束之后，自动启动下一个会话呢？如果启动的条件不是人类点击发送，而是定时触发、事件触发、上一个会话的失败触发呢？如果多个会话并行运行，彼此不知道对方的存在，但共享同一个代码库呢？"

这就是Loop Engineering的独特之处：它不是给任何一层增加新能力，而是把整个栈从"单次"变成了"持续"。

### 场景判断：竞品情况

Loop Engineering作为一个工程范式，它的"竞品"不是其他工具，而是**其他AI开发范式**。在这个意义上，它处于场景A和场景C的中间地带——没有完全相同的直接竞品（因为它是新范式），但有几个在解决类似问题的替代范式。

我选取以下五个进行横向对比：

1. **Prompt Engineering（传统提示词工程）** —— 当前主流范式，开发者逐轮手动向AI发送指令
2. **Vibe Coding（氛围编程）** —— 2025年兴起，强调"自然语言说需求，AI直接产出"
3. **Rule-based Automation（传统自动化脚本）** —— CI/CD、Git hooks等确定性自动化
4. **Human-in-the-Loop Agent（人机协同代理）** —— AI执行，但每个关键节点需要人工审批
5. **Factory Model（工厂模型）** —— Loop Engineering的上层概念，管理多个循环的流水线

### 核心差异对比

| 对比维度 | Prompt Engineering | Vibe Coding | 传统自动化 | 人机协同代理 | Loop Engineering |
|---------|-------------------|-------------|-----------|-------------|-----------------|
| **开发者角色** | 指令输入者 | 需求描述者 | 脚本编写者 | 审批决策者 | 系统架构师 |
| **核心杠杆** | 措辞能力 | 意图清晰度 | 规则完整性 | 判断质量 | 循环设计质量 |
| **执行模式** | 单次交互 | 单次对话 | 确定性执行 | 多轮，有人工介入 | 多轮，自主持续 |
| **终止条件** | 人类满意 | 人类满意 | 规则命中 | 人类审批 | 可验证条件 + 最大限制 |
| **迭代驱动** | 人类反馈 | 人类反馈 | 不适用 | 人类反馈 + AI推理 | AI自主推理 + 外部验证 |
| **状态管理** | 会话内 | 会话内 | 无状态（或日志） | 会话间有限 | 持久化外部状态 |
| **并行能力** | 无 | 无 | 原生支持 | 有限 | 原生支持（worktrees） |
| **开发者时间投入** | 全程在线 | 全程在线 | 一次性 | 部分在线 | 仅在审查时在线 |
| **失败成本** | 低（改prompt重来） | 低（改需求重来） | 中（需要debug脚本） | 高（需要人工分析） | 高（token消耗大） |
| **适合复杂度** | 低-中 | 低-中 | 中（确定性问题） | 高（需要判断的） | 高（多步骤可验证） |
| **学习曲线** | 低 | 低-中 | 中 | 中-高 | 高 |

这张表揭示了一个重要模式：Loop Engineering不是"更好的Prompt Engineering"，它是**另一种东西**。它解决的问题和Prompt Engineering解决的问题不同。

Prompt Engineering解决的是：我有一个问题，我怎么让AI给我最好的答案？

Loop Engineering解决的是：我有一类问题，我怎么让AI在不打扰我的情况下自己找出所有答案？

这不是优化，这是维度切换。

### Vibe Coding vs Loop Engineering：一场还未发生的代际更替

"Vibe Coding"是2025年最火的AI编程概念之一。它描述的方式是：你打开AI编程工具，跟它聊天，说"帮我做一个类似Twitter但更简洁的社交应用"，然后AI帮你写代码，你做在边上"感受vibe"，偶尔说两句调整的话。

这种模式在2025年看起来很革命性——以前你要自己写代码，现在你只需要说话。但它有一个致命缺陷：**人类仍然是整个流程的瓶颈**。

在Vibe Coding模式里，每一次AI输出，必须有人类说"继续"或者"不对，改成这样"。人类的速度决定了产出的速度。而人类的速度是多少呢？大概是一分钟看几百行代码、做出判断、输入修正指令。如果AI一分钟能迭代十轮，人类一分钟后才能反馈一轮——那九轮的产物是浪费的。

Loop Engineering切掉了这个人肉瓶颈。它说：你不需要在每次迭代后说"继续"。你只需要定义"什么算完成"，然后系统会自己跑，跑完了告诉你结果。

Vibe Coding是Loop Engineering的上一个版本，或者说——是Loop Engineering要取代的东西。

这个判断如果成立，含义深远。2025年最大的AI编程创新（Vibe Coding），在2026年6月就已经被一个更新的范式（Loop Engineering）认为是过时的。这种迭代速度在任何技术史中都是罕见的。

### 平台落地：谁在真正做Loop Engineering？

概念是一回事，产品是另一回事。目前主流平台对Loop Engineering的原生支持程度差异很大：

| 核心能力 | Claude Code | OpenAI Codex | OpenClaw | Cursor | Windsurf | GitHub Copilot Workspace |
|---|---|---|---|---|---|---|
| **Automations** | /loop, /goal, cron | Automations标签页 | 自定义调度 | Background Agent | Cascade后台 | GitHub Actions调度 |
| **Worktrees** | git worktree | 内置线程隔离 | 自定义隔离 | 云环境隔离 | Git分支 | GitHub分支管理 |
| **Skills** | SKILL.md | SKILL.md | AgentSkills | 有限支持 | 项目记忆 | 仓库级 |
| **Connectors** | MCP生态 | MCP生态 | 可扩展插件 | API集成 | 有限 | GitHub原生 |
| **Sub-agents** | .claude/agents/ | .codex/agents/ | 原生支持 | Composer多代理 | 有限 | 多模型路由 |
| **State/Memory** | AGENTS.md/Linear | Markdown/Linear | 社区方案 | 有限 | 项目记忆 | GitHub Issues |

Claude Code和OpenAI Codex目前在Loop Engineering支持上最完整。两者走了不同的技术路线：

Claude Code选择**终端原生**。所有操作都在终端完成，通过git worktree隔离并行agent，通过MCP协议连接外部工具。它的核心竞争力是Claude 3/4模型本身的推理质量——SWE-bench Verified得分72.5%。而且token效率比Cursor高约5.5倍。不足的是有过质量波动——2026年4月曾出现从83.3%准确率跌到68.3%的事故。

OpenAI Codex App选择**云端沙箱**。agent在云端隔离环境运行，不影响开发者本地环境。适合"丢出去然后等结果"的大型任务。OpenAI内部大规模使用，周活已达300万用户。不足的是在开发者的最后一次检查点之后，agent有时难以回到正确路径。

OpenClaw是开源路线的代表，MIT许可证，支持Anthropic/OpenAI/Google/Ollama多模型路由。Steinberger上过Lex Fridman播客，月token成本达到过130万美元。它的优势是灵活和开源，劣势是文档和工具链不如商业产品成熟，生产落地需要更多工程化的投入。

---

### 与上一代解决方案的对比：传统CI/CD自动化

有人可能会问：Loop Engineering跟传统的CI/CD Pipeline、GitHub Actions、Jenkins这些自动化工具有什么区别？都是自动跑脚本、自动检查结果、自动通知人类。

关键区别在于**"谁来判断下一步做什么"**。

传统自动化的每一步都是人类预先写死的。分支逻辑是`if test passes then merge else rollback`。它不会"发现"一个新的bug类型然后自动调整修复策略。它不会"意识到"当前的重构方案可能不理想然后主动提出替代方案。

Loop Engineering中的循环不是确定性的。每一步，AI都在根据当前的状态（上一次运行的结果、代码库的现状、外部工具返回的信息）**自主推理**下一步应该做什么。它可能试A方案，失败后分析原因，自主决定试B方案而不是走回A的老路。

这是从"执行预设流程"到"自主推理流程"的跃迁。传统的CI/CD Pipeline是工程的骨架，Loop Engineering给它加上了大脑。

### 中文社区的接受度

Loop Engineering在中文社区的传播速度和深度都值得注意。

2026年6月8日——Osmani博文发表第二天——贤集网就发表了中文解读《AI编程剧变：Loop工程登场，提示词工程时代走向终点》。紧接着腾讯新闻和网易新闻跟进，信息层级从"技术博客→国际媒体→国内媒体"的传播链非常短。

中文公众号的讨论集中在几个方向上：一是"提示词工程师"这个2023-2024年炙手可热的职业定位会不会被淘汰——如果循环自动写提示词了，那靠写提示词为生的人怎么办？二是成本问题——大厂工程师有无限制的token预算，国内中小团队怎么应对？三是落地难度——把循环跑起来容易，让循环稳定产出质量可控的代码，需要多少工程投入？

一个被反复引用的建议是：token充裕就while循环，token紧张就for循环（设置最大迭代次数）。Claude Code已经做了限速保护，支持最小1分钟间隔，最长运行3天后自动停止。这不是完美的解决方案，但至少给了一个可操作的起点。

---

## 横纵交汇洞察

纵向看了Loop Engineering的进化史，横向看了它与其他范式的差异和与平台的落地情况。现在把两条轴叠在一起看。

### 历史如何塑造了今天的竞争位置

Loop Engineering今天突然爆发，不是偶然的。四个历史条件在这个时间点同时满足：

**第一，模型能力的临界点。** Karpathy说得很精确：2025年12月是拐点。在那之前，模型处理大块任务不够可靠，把agent放进循环里跑30分钟，可能10分钟就开始"胡言乱语"（hallucination累计效应）。但新一代模型——Claude 4、GPT-5等级别——具备了足够的稳健性，能在一个长循环中保持目标不偏离。100万token的上下文窗口也很关键——agent可以在任务中途"回头看"自己做了什么，而不至于丢失上下文。

**第二，工具的成熟。** git worktree、MCP协议、hook机制——这些东西单独看都不起眼，但它们的组合让"多个agent在同一个代码库里并行工作且不互相覆盖"变得可能。Worktree特别关键：它是Loop Engineering的基础设施。没有它，任何两个并行的循环都会互相踩脚。

**第三，社区的"集体顿悟"。** Geoffrey Huntley的Ralph Loop、Demmel的Feedback Loop分层、Böckeler的Harness理论——这些看似独立的贡献，在2026年上半年恰好串成了一条线。Huntley给了实践模板，Demmel给了层级结构，Böckeler给了理论基础，然后Cherny和Steinberger给了"大工业验证"，最后Osmani把一切打包成一个完整的叙事。

**第四，大厂的产品化加速。** Anthropic在2026年3月发布/loop命令，到6月把速率限制翻倍。OpenAI的Codex App内置了完整的工作树和子代理支持。这不是"概念验证"，这是"产品发布"。两个最大的AI厂商同时在押注这个方向。

这四个条件缺一个，Loop Engineering都不会是现在这个样子。如果没有模型能力的临界点，它只是一个"好玩但不好用"的实验。如果没有Worktree隔离，它不能大规模并行。如果没有社区的连续创新，它不会有一个好名字和好叙事。如果没有大厂产品化，它可能停留在草根阶段。

### 视角转换：从"A tool"到"A system"

Loop Engineering最根本的范式转换，不是技术上的，是认知上的。

在Prompt Engineering时代，开发者看AI的方式是"一个工具"——你拿起它、使用它、放下它。在Vibe Coding时代，AI升级成了"一个助手"——它能理解更大的意图、产出更多的成果，但本质上还是你主动、它响应。

Loop Engineering把AI变成了"一个系统"——你设计它、启动它、观察它、调整它。它不等待你的每一句指令。它有自己的任务队列、自己的验证逻辑、自己的终止条件。

这种关系的变化，跟历史上工业革命时机器取代手工的比较有结构上的相似性。手工作坊时代，工匠用自己的手和简单的工具进行生产。工厂时代，工人成了机器的"看管者"，主要工作是确保机器正常运转、处理异常情况、调整生产参数。

开发者现在就是那个"看管者"。不再手动敲每一行代码，而是设计一个代码生产系统，让它自动运转，自己关注异常和质量。

Addy Osmani的忠告非常关键："Build the loop. But build it like someone who intends to stay the engineer, not just the person who presses go."——构建循环，但以你会继续当工程师的心态去构建，而不只是一个按开关的人。

这句话的深层含义是：Loop Engineering不让你变懒，它让你变聪明。如果用它来变懒（"交给AI，我不管了"），结果会很糟糕——认知投降、理解债务、质量漂移。如果用它来变聪明（"让AI处理机械重复的部分，我专注于战略决策和架构设计"），它是生产力倍增器。

### 优势的历史根源

Loop Engineering的每一个核心优势都能追溯到它的历史演进：

- **自主性** → 追溯到Ralph Loop。Huntley的核心理念是"让状态持久化在代码库中而非模型上下文中"，这意味着agent即使重启也不丢失信息。
- **可验证性** → 追溯到Huntley的第二个核心理念："完成条件由外部工具（测试、lint）决定，而非模型决定"。模型说自己完成了不算，测试通过了才算。
- **并行性** → 追溯到git worktree的采用。没有worktree隔离，并行循环是不可能的。
- **持久化记忆** → 追溯到CLAUDE.md/AGENTS.md/SKILL.md这三种文件格式的出现。它们让跨会话的知识传递成为可能。
- **分工检查** → 追溯到Sub-agents原语。"制造者"和"验证者"分离——同一个模型跑两个角色，一个干活一个检查，比一个模型又干又查靠谱得多。

这些优势都不是"设计出来的"，是"演化出来的"。每个都是对一个具体痛点的回应，然后被抽象成通用原语。

### 劣势的历史根源

同样，每一个劣势也有清晰的历史来源：

- **成本失控** → Ralph Loop本身就是无限循环。Huntley设计它的时候没有考虑成本控制，因为那是以后的事。当循环从实验变成产品时，"无限"的代价就暴露了。Steinberger的130万美元月账单就是极限例子。
- **质量漂移** → 长循环中的hallucination累积。2022年ReAct论文的时候就有人注意到了：多轮推理中模型输出的质量会逐渐下降。OpenAI和Anthropic花了两年优化模型，但还是无法完全消除。Anthropic 2026年4月的质量事故就是例证——从83.3%到68.3%的下跌，可能就发生在某次模型更新后。
- **认知投降** → 这是心理学问题被技术放大。人类在越自动化越容易放弃主动思考，这在航空业（自动驾驶导致飞行员技能退化）和汽车业（GPS导航导致空间感退化）都有前例。Loop Engineering把"思考"和"执行"进一步分离，风险更高。
- **验证盲区** → 循环的验证只能检查"可形式化的正确性"——测试通过、类型正确、lint干净。但代码有大量属性是不可形式化验证的：安全性、可维护性、与其他系统的兼容性、是否正确理解了业务需求。在金融、基础设施、安全关键领域，这些盲区可能造成严重后果。

一个特别有意思的观察：**当初的好决策，正在变成今天的包袱**。

Huntley选择"外部工具决定完成条件"而不是"模型自判断"，这在2025年是非常聪明的——模型不可靠，不能让它自己说自己做完了。但到了2026年，这句话变成了限制：外部工具只能验证可形式化的正确性，而真正难验证的东西（安全性回归、许可合规、业务正确性）还在盲区里。

同样，"重置上下文避免漂移"在2025年是聪明的。但到了2026年，当循环要跑几十轮的时候，"重置"意味着agent必须每一轮重新理解整个代码库的状态。而随着代码库越来越大，重新理解的成本越来越高。

这是技术史上经常出现的模式：一个当时最聪明的战术选择，在环境变化后变成了战略瓶颈。

### 未来推演：三个剧本

#### 剧本一：最可能的（稳步渗透，局部替代）——概率60%

Loop Engineering在接下来12-18个月内逐步渗透，但不会完全替代现有范式。开发者会根据任务类型选择模式：简单的、一次性的任务仍然用Vibe Coding或直接Prompt；复杂的、多步骤的、需要频繁迭代的任务用Loop Engineering。

关键驱动力：
- 模型推理能力持续提升，减少长循环中的质量漂移
- Token成本逐渐下降，中小团队也能负担
- 工具链成熟，CLI工具和IDE开始原生集成Loop模式
- 开发者学会"混合模式"：早晨设置几个loop，白天专注审查和架构设计

关键阻力：
- 调试难度远大于单次交互，loop中间出错时定位问题很难
- 不是所有任务都适合"可验证的、明确的完成条件"
- 组织内的采纳需要时间，大多数团队还在适应Vibe Coding

这个剧本下的2027年世界：每个大厂工程师的工作流中至少有2-3个loop在后台持续运行。GitHub Actions模板里内置了Loop Engineering的启动脚本。开发者面试开始考察"loop设计能力"。但初级开发者仍然用Vibe Coding，"Loop Engineering工程师"成为一个独立的技能标签——就像DevOps和SRE分化出来一样。

#### 剧本二：最危险的（质量退化，信任危机）——概率25%

如果循环的产出没有被充分审查，如果"认知投降"成为普遍现象，如果在长循环中模型的质量漂移问题不但没有解决反而变得更严重——Loop Engineering会导致一次大规模的"AI代码质量危机"。

触发条件：
- 某个安全漏洞因为循环的验证盲区被引入生产环境，造成重大损失
- 多个团队同时发现他们的代码库中充斥着"循环生成的、无人理解的代码"
- 一次严重事故引发对Loop Engineering的行业性反思和反弹

这个剧本下的2027年世界：Loop Engineering被视为一次"过度自动化"的教训。行业重新强调Human-in-the-Loop的重要性。工具从"全自动循环"退回到"半自动建议"。开发者被要求必须审查循环的每一次"关键决策"，而不是只看最终结果。Loop Engineering这个词还在，但含义从"自动循环"变成了"带强审批的循环"。

#### 剧本三：最乐观的（Factory Model成型，工程师角色根本性转变）——概率15%

如果Loop Engineering的技术问题（成本、稳定性、可监控性）在今年底前被解决，如果Factory Model的实践随之成熟，Loop Engineering可能触发一次远超预期的生产力飞跃。

这个剧本的展开路径：
- 2026年下半年：主流平台的Loop Engineering功能稳定，社区产出大量最佳实践和反模式
- 2026年底：第一批"软件工厂"案例出现——多个loop协作产出完整的、质量可接受的大型系统
- 2027年：开发者角色从"写代码的人"变成"设计软件工厂的人"。需求规格定义成为核心技能。编程教育的重心从"学语言"转向"学架构设计和验证设计"
- 2027-2028年：AI研究、数据分析、产品设计等其他领域跟进Loop Engineering模式。循环驱动的AutoResearch成为新的研究标准方法

这个剧本需要两个决定性因素同时满足：一是模型质量提升到可以自信地在长循环中不漂移，二是工具链足够好到让非顶级工程师也能构建和管理循环。目前看来，第一个因素的进展比第二个快。工具链（可观测性、调试、成本控制）是真正的瓶颈。

### 文化升维：从"我能做什么"到"我能设计什么"

可能Loop Engineering最深远的影响不在于代码产出提高了多少倍——那个数字最终会稳定。真正深远的是，它重新定义了"什么是工程"。

过去的工程是"建造"——你画图纸（设计），然后一砖一瓦地建（实现）。Loop之后的工程越来越像"耕作"——你准备好土壤和种子（规格与验证条件），设定好灌溉和施肥的周期（循环参数），然后让作物自己长（agent运行）。

但耕作和建造的根本区别在于：耕作者不直接控制每一片叶子的形状。

你只能控制条件，然后接受系统自身的规律。

这是Loop Engineering给人类的终极考验：你能不能接受你对产出的控制是间接的、统计的、系统性的，而不是每行每字的、手把手的？

在建筑学史上，手工建造到工业制造的转变花了上百年，而且经历了剧烈的文化冲突。很多人当时说"机器造的房子没有灵魂"。后来大家发现，工业制造解放了建筑师的生产力——他们可以花更多时间在设计而非施工上，结果是更好的建筑。

Loop Engineering对软件工程的改变，可能就是这个级别的。

---

## 信息来源

1. Addy Osmani, "Loop Engineering", 2026年6月7日 — https://addyosmani.com/blog/loop-engineering/
2. Daniel Demmel, "Feedback loop engineering", 2026年1月31日（更新于6月2日） — https://www.danieldemmel.me/blog/feedback-loop-engineering
3. Birgitta Böckeler, "Harness Engineering", 2026年2月17日 — https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html
4. Mervin Praison, "Loop Engineering: Design Coding-Agent Systems Instead of Prompting Every Turn", 2026年6月9日 — https://mer.vin/2026/06/loop-engineering-design-coding-agent-systems-instead-of-prompting-every-turn/
5. MindStudio, "What Is Loop Engineering? The New Meta for AI Coding Agents", 2026年6月9日 — https://www.mindstudio.ai/blog/what-is-loop-engineering-ai-coding-agents
6. 腾讯新闻, "Loop Engineering 循环工程又是什么鬼？", 2026年6月10日 — http://news.qq.com/rain/a/20260610A03P4U00
7. 贤集网, "AI编程剧变：Loop工程登场，提示词工程时代走向终点", 2026年6月8日 — https://m.xianjichina.com/special/detail_604674.html
8. 网易新闻, "提示词已过时！顶级AI工程师正切换到'Loops循环范式'", 2026年6月 — https://m.163.com/dy/article/KV29EKNH05566Y1D.html
9. HPlus.Club, "The rise of loop engineering and the shift toward autonomous software factories", 2026年6月9日 — https://hplus.club/blog/the-rise-of-loop-engineering-and-the-shift-toward-autonomous-software-factories/
10. 4sysops, "How loop engineering is automating software development through AI agents" — https://4sysops.com/archives/how-loop-engineering-is-automating-software-development-through-ai-agents/
11. Woofun AI, "Loop Engineering replaces prompt writing with 5-module autonomous agent workflows" — https://www.woofun.ai/en/news/detail/98158
12. explainx.ai, "Anthropic Engineer: Stop Prompting Claude, Build Loops That Prompt Themselves" — https://www.explainx.ai/blog/anthropic-engineer-loops-prompts-ai-coding-harness-engineering-2026
13. FreeAIToolsPro, "Anthropic Advances AI Development with Claude Code Loop Engineering", 2026年6月9日 — https://www.freeaitoolspro.com/archives/23610
14. TechGlean, "The Ralph Wiggum Loop, from First Principles" — https://techglean.com/the-ralph-wiggum-loop-from-first-principles/
15. AIAgentsKit, "Ralph Wiggum AI Loop: The Viral Coding Technique Explained" — https://www.aiagentskit.com/blog/ralph-wiggum-ai-loop-technique/
16. Xugj, "Ralph Loop: How AI Teaches Itself to Code Through Failure" — https://www.xugj520.cn/en/archives/ralph-loop-ai-autonomous-coding.html
17. iKangai, "The Ralph Loop: How a Bash Script Is Forcing Developers to Rethink Context as a Resource", 2026年1月20日 — https://www.ikangai.com/the-ralph-loop-how-a-bash-script-is-forcing-developers-to-rethink-context-as-a-resource/
18. Thomas Wiegold, "The Ralph Loop: How Recursive AI Agents Actually Work" — https://thomas-wiegold.com/blog/ralph-loop-how-recursive-ai-agents-work/
19. ClaudeFast, "The Ralph Wiggum Technique" — https://claudefa.st/blog/guide/mechanics/ralph-wiggum-technique
20. NexaFlow, "Claude Code创始人Boris Cherny" — https://nexaflow.io/blog/guide/claude-code-boris-cherny
21. 36氪, "伟大牛逼的claude code和它背后的那个男人" — https://36kr.com/p/3727086198963080
22. Lex Fridman Podcast #491, Peter Steinberger — https://lexfridman.com/peter-steinberger-transcript/
23. OpenClaw团队页面 — https://openclawai.net/zh/team
24. AI Builder Club, "Agentic Engineering: Karpathy's New Framework for Serious AI Builders" — https://www.aibuilderclub.io/blog/karpathy-agentic-engineering
25. taeho.io, "The Era When Agents 'Code' and Research Runs in 'Loops': Andrej Karpathy Conversation Summary" — https://taeho.io/en/reading/the-era-when-agents-code-and-research-runs-in-loops-andrej-karpathy-conversation-summary_19756
26. aiforautomation.io, "He let AI re-run his old research — 42 experiments, one day, 54% better" — https://aiforautomation.io/news/2026-03-24-researcher-autoresearch-42-experiments-one-day-54-percent
27. MindStudio, "What Is Recursive Self-Improvement in AI? The Karpathy Loop Explained" — https://www.mindstudio.ai/blog/recursive-self-improvement-karpathy-loop
28. Banandre, "The Infinite Echo: When Two AI Agents Talked for Two Hours and Achieved Absolutely Nothing" — https://www.banandre.com/blog/the-infinite-echo-risks-of-unmonitored-ai-to-ai-interactions
29. NeuralTrust, "Navigating the Labyrinth of Agent-to-Agent Communication — Preventing Infinite Loops in Multi-Agent Systems" — https://neuraltrust.ai/blog/a2a-loop
30. BuiltIn, "Claude Code vs Codex vs Cursor vs GitHub Copilot Comparison" — https://builtin.com/articles/claude-code-codex-cursor-github-copilot-comparison
31. VentureBeat, "43% of AI-generated code changes need debugging in production, survey finds" — https://venturebeat.com/technology/43-of-ai-generated-code-changes-need-debugging-in-production-survey-finds
32. Addy Osmani, "Factory Model" — https://addyosmani.com/blog/factory-model/
33. Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models", ICLR 2023, arXiv:2210.03629 — https://arxiv.org/abs/2210.03629
34. arXiv API查询, "agent+loop+engineering", 2026年 — https://export.arxiv.org/api/query?search_query=all:agent+AND+all:loop+AND+all:engineering&max_results=15
35. 人人都是产品经理, "当工程师不再写代码：Loop Engineering与软件开发的第四次范式跃迁", 2026年6月 — http://m.toutiao.com/group/7649669242371031586/
36. Harness Engineering Guide, "Harness Engineering: Governing AI Agents Through Architectural Rigor" — https://harness-engineering.ai/blog/harness-engineering-governing-ai-agents-through-architectural-rigor/
37. The Algorithmic Bridge, "Nine Things About Claude Mythos 5" — https://www.thealgorithmicbridge.com/p/nine-things-about-claude-mythos-5

---

### 方法论说明

本报告采用**横纵分析法（Horizontal-Vertical Analysis）**，融合了历时-共时分析、纵向-横截面研究、案例研究法及竞争战略分析的核心思想。纵向追踪Loop Engineering从2022年ReAct论文到2026年6月全球爆发的完整生命历程，横向在当下时间截面上与Prompt Engineering、Vibe Coding、传统自动化、Factory Model等范式进行系统性对比，最终交叉两条轴产出洞察。报告由TRAE AI助手根据公开网络资料研究撰写。

### 免责声明

本报告内容基于截至2026年6月10日的公开资料。本报告不构成投资建议、商业建议或职业建议。所有判断性内容均为作者基于已有事实的分析，未来实际发展可能与报告中的推测存在重大差异。