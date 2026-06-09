# AI基础 学习路径

> 底层原理稳定，应用层日新月异——只追原理，不追新闻
> 层二（动态）由 aihot API 驱动，学习开始时选择性讨论
> 每个概念学完后通过练习/费曼模式即时应用
> 
> **模型访问需求**：以下概念标注了"纯理论可学"(无需动手) vs "建议动手"(有模型访问效果更好)：
> - 建议动手：概念 13（Prompt 工程）、概念 15（评估 AI 输出）、概念 19（温度与采样）、概念 23（图像生成）、概念 25（视频理解）、概念 32（推理模型）、概念 34（Agent Skills——需要实际编写和调用 Skill 来理解工作流封装）
> - 纯理论可学：其余概念。动手概念也有纯理论路径，但有模型访问时教学质量更高

## 知识树

```
阶段一：AI全景定位
  AI→ML→DL→LLM → 三种学习范式 → 为什么现在AI爆发（数据+算力+算法突破）
    ↓
阶段二：神经网络核心直觉
  神经元→层→网络 → 参数与训练 → 梯度下降直觉 → 损失函数
    ↓
阶段三：Transformer与LLM
  Token与嵌入 → 分词算法BPE → 注意力机制 → 上下文窗口 → 自回归生成
    ↓
阶段四：使用技能
  Embedding与向量检索 → Prompt工程 → Context工程 → RAG（含三代演进） → 评估AI输出（含Agent安全+Harness安全视角） → Function calling → MCP与Agent协议（含A2A/ACP/ANP）
    ↓
阶段五：训练、推理与模型行为
  训练流水线（含RLVR/GRPO/DPO） → 推理机制 → 温度与幻觉 → 模型选择框架（含模型经济） → MoE
    ↓
阶段六：前沿架构与应用
  图像生成 → 视频理解 → AI Agent基础循环（Agent=Model+Scaffolding+Harness） → Harness Engineering → AI编程Agent架构模式（含生态对比） → 多Agent协作（含消息基础设施） → Agent记忆与上下文 → 推理模型 → 原生多模态 → Agent Skills与技能提炼 → Agent生产经济性与护栏 → AI-Native工程组织
```

## 学习路径

### 阶段一：AI全景定位（3 个概念）

1. AI→ML→DL→LLM：这几个词到底什么关系
2. 三种学习范式：监督学习/无监督学习/强化学习
3. 为什么 AI 在过去几年突然爆发：数据+算力+算法的突破——具体是什么突破，到阶段三学完 Transformer 后回连这里

### 阶段二：神经网络核心直觉（4 个概念）

> 四个概念构成一条完整的"模型怎么学习"链条。本阶段建立的"调参"直觉贯穿后续所有阶段——阶段五训练流水线的三步（预训练/SFT/RLHF）本质上都在做梯度下降，只是数据和目标函数不同。

4. 神经网络的直觉：不是人类大脑，是函数拟合器——神经元、层、网络三个层次，为什么堆叠层能学更复杂的模式
5. 参数是什么：70B 参数意味着什么
6. 训练 = 调参数：梯度下降的直观理解
7. 损失函数：模型怎么知道自己错了——以均方误差（MSE）为例：预测房价时，损失 =（预测值 - 真实值）²，优化器的唯一工作就是让这个数字变小。交叉熵则是分类任务的事实标准。损失函数的设计决定了模型"往哪个方向学"

### 阶段三：Transformer 与 LLM（5 个概念）

> 先理解输入（Token），再理解 Token 怎么来的（分词），再理解怎么在输入上做加权（注意力）。

8. Token 与嵌入空间：语言的最小单位（不是字也不是词）+ 嵌入的语义空间直觉——语义相似的词在向量空间中位置接近。用"我喜欢狗"与"小狗真可爱"的距离 vs "股市暴跌了"的距离建立空间直觉。概念 13（Embedding 与向量检索）是本概念空间直觉的实战应用
9. 分词算法 BPE：Token 怎么来的——Byte Pair Encoding 原理。理解 BPE 才能理解为什么 LLM 对数字、代码、多语言混用处理不好。回连概念 8：Token 是分词的输出，嵌入空间的输入。与概念 8 共同构成"文本→数字"的完整管线。BPE 是 LLM 领域最常用的分词算法，但 SentencePiece（T5/LLaMA）、WordPiece（BERT）、Unigram（多语言模型）也广泛使用——BPE 是理解分词问题的最佳入口，不是唯一答案
10. 注意力机制——整个 roadmap 最难但最重要的概念。核心是可操作的 Q/K/V 三角色（不需要矩阵数学）：
    - **Query**：我在找什么？（当前 token 的"需求"）
    - **Key**：每个位置贴了什么标签？（库中所有 token 的"索引"）
    - **Value**：这个位置实际携带什么信息？（token 的真实内容）
    - **注意力 =** 用 Query 去匹配所有 Key，得到相关性权重，用权重对所有 Value 做加权和
    类比：图书馆检索——你带着研究问题（Q）走进图书馆，扫过所有书的索引卡片（K），挑出最相关的几本，从这些书中提取实际信息（V）。因为你只能带有限的信息离开（上下文窗口），所以相关性筛选至关重要
    补充：GPT 系列是 decoder-only 架构，使用因果注意力（causal/masked attention）——每个 token 只能看到它前面的 token，不能偷看后面。这与概念 12（自回归生成）一致：如果每个 token 都能看到全部 token，就不叫"一个字一个字往外蹦"了
11. 上下文窗口：为什么有长度限制、为什么会"忘"
12. 自回归生成：一个字一个字往外蹦的原理。回连阶段四 Prompt 工程（概念 14）：因为 LLM 是逐 token 预测，所以"请一步一步思考"会让每步推理都成为下一个 token 的条件——这就是 CoT 为什么有效的机制解释

### 阶段四：使用技能——Embedding、Prompt 与 RAG（6 个概念）

> 前面学了 LLM 怎么工作，本阶段学怎么用好它。面向日常使用 AI 最高频的技能。
> 概念顺序说明：先学 Prompt 工程（怎么控制单次生成），再学 RAG（怎么把检索结果注入 prompt），因为 RAG 的生成环节依赖 prompt 设计知识。

13. Embedding 与向量检索：语义搜索的原理——概念 8 嵌入空间直觉的直接应用
14. Prompt 工程：零样本/少样本/思维链——怎么把任务表达对，让 AI 输出更好。核心技法：角色设定、结构化输出、Chain-of-Thought、少样本示例、迭代式措辞优化。回连概念 12（自回归生成）理解 CoT 为什么有效：逐 token 预测 → 中间推理步骤成为后续 token 的条件 → 推理质量提升。Prompt 工程的本质是用自然语言"编程"模型，它的边界也很明确：没有状态、没有记忆、无法注入私有知识、无法取代权限系统——单次输入-输出的优化，仅此而已。注：分镜技法概念 13（提示词输出格式）是本概念在分镜领域的领域特定应用

15. Context 工程：Prompt Engineering 关注"怎么说"，Context Engineering 关注"给模型看什么"。核心问题：上下文预算管理（200K 窗口 ≠ 200K 有效信息，存在"Lost in the Middle"效应——模型对长文本中部信息的注意力会稀释）、信息注入时机（先给指令还是先给数据？）、多轮对话中的上下文裁剪策略（什么该保留、什么该丢弃）。与概念 14 的关系：Prompt 优化单次输入的表达质量，Context 优化每次模型调用时的信息环境。Context Engineering 是 Scaffolding 设计的核心——Scaffolding 是模型"可感知的一切"，而 Context 是 Scaffolding 中最重要的组成部分
16. RAG（检索增强生成）：给 LLM 装上"外脑"——AI 工具为什么能搜你的代码库/文档。回连概念 13：检索基于向量相似度；回连概念 14：生成基于 prompt 设计将检索结果注入上下文。RAG 在 2023-2026 年经历了三代演进：RAG 1.0（检索→拼接→生成，线性流水线，准确率 60-70%）、RAG 2.0（混合搜索+重排序+智能分块+查询优化，准确率 80-85%）、Agentic RAG（检索变成 Agent 决策循环——Agent 自己判断检索结果够不够好、要不要换查询词、换数据源重搜，准确率 95%+）。另一个重要分支是 GraphRAG（微软）：用知识图谱替代纯向量检索，实现多跳推理。常见质疑：上下文窗口已到 1M token，为什么还要 RAG？回答：成本（单次 200K token 调用约 $0.6，RAG 检索约 $0.001）、注意力稀释（Lost in the Middle）、延迟、幻觉率——长上下文和 RAG 是互补关系，不是替代
17. 评估 AI 输出与 Agent 安全（递进三个子话题：先判断输出好坏→再理解幻觉来源→最后理解 Agent 特有的安全风险）：
    - A | 可信度判断与幻觉应对：领域知识依赖（"我知道这事对不对"）+ 输出结构分析（自洽性检查、来源追溯、交叉验证）。幻觉从 token 预测机制中产生（回连概念 12/22），不是 bug 是概率采样的统计特征——理解这一点才知道为什么幻觉无法根除只能管理
    - B | Agent 安全基础：越狱攻击（Jailbreak）、提示注入（Prompt Injection）、权限控制——Agent 在企业落地时的关键风险面。为什么让 Agent 自由调用工具是危险的？什么情况下 Agent 会被诱导执行非预期操作？
    - C | Agent 安全的工程防线（2026 年新增维度）：两种安全哲学——sandbox-first（用操作系统级沙箱隔离 Agent，如 Codex 使用 macOS Seatbelt/Linux Landlock+seccomp）和 analyze-first（用分类器预审 Agent 的每一步操作，如 Claude Code 的安全审查机制）。MCP 协议本身也成为攻击面——截至 2026 年 5 月公网暴露超 21,000 个 MCP 服务，恶意工具可通过名称混淆、虚假错误消息诱导 Agent 执行危险操作。NSA 于 2026 年 5 月发布 MCP 安全设计建议
    - D | Agent 安全威胁实证（2026 年 6 月补充）：Anthropic 分析 832 个被封禁 AI 恶意账户——67.3% 用 AI 编写恶意软件，中高风险攻击者半年内从 33% 跃至 56%。传统基于使用平台（Claude Code/API/聊天界面）的威胁评估失效，MITRE ATT&CK 框架尚未收录 AI 智能体编排行为。另：Meta 的 AI 客服被利用来劫持 Instagram 账号——攻击者直接让 AI 执行账户关联操作。这两个案例的教训：Agent 安全不是"会不会被越狱"，而是"Agent 被赋予的操作权限本身就是攻击面"
18. Function calling：让 AI 调用外部工具、按格式输出——超越纯文本交互。通过 tool definition / JSON schema 强制输出结构化数据，适合 API 调用场景。与概念 14（Prompt 工程）对比：Prompt 中用自然语言描述输出格式是"软约束"，Function calling 用 JSON Schema 是"硬约束"——前者适合人类消费，后者适合程序消费。Function calling 是一次性的工具调用；Agent（概念 27）则是多轮循环的工具调用 + 自主决策

19. MCP 与 Agent 协议：2026 年 Agent 通信已形成四层协议体系——
    - **MCP**（Anthropic 2024 年底）：Agent↔工具的标准化接口。已成为事实标准（月下载量超 9700 万次），Linux Foundation Agentic AI Foundation 接管治理。2026 年重大技术升级：Streamable HTTP 传输替代旧 SSE、OAuth 2.1 强制 PKCE+mTLS+DPoP、JSON-RPC 批处理减少网络开销、Tool Annotations 显式标记工具风险等级（如标注"此工具会删除数据"）。争议同样存在——多台 MCP 服务器工具定义消耗大量 context window、Perplexity CTO 2026 年 3 月公开宣布放弃 MCP 转回 REST API
    - **A2A**（Google 2025 年）：Agent↔Agent 标准化通信。核心：Agent 能力发现、任务委托、上下文传递
    - **ACP**（Zed Industries 2025 年 9 月 + JetBrains 2026）：IDE↔Agent 编辑器集成协议，类比 LSP 将 AI Agent 从编辑器解耦
    - **ANP**（开源社区 2024 年）：去中心化智能体网络协议，基于 W3C DID，定位为智能体互联网的 HTTP
    四层关系：MCP（工具层）→ A2A（协作层）→ ACP（集成层）→ ANP（网络层），互补而非竞争

### 阶段五：训练、推理与模型行为（4 个概念）

> 从"模型怎么训练出来的"到"模型运行时的行为特征"。

20. 训练流水线：预训练→SFT→RLHF
    - 预训练：学语言本身，产出"能补全句子"的模型
    - SFT（监督微调）：学对话格式，让模型理解"用户提问→助手回答"的交互模式
    - RLHF（人类反馈强化学习）：学人类偏好，让模型输出"让人觉得更好"的回答
    三步解决三个不同问题。回连阶段二：三步都在做梯度下降，只是数据和目标函数不同
    RLHF 之后的 2025-2026 年演化：
    - **RLVR**（可验证奖励的强化学习）：用可自动验证的信号（数学答案对错、代码是否通过测试）替代 RLHF 中昂贵的人类偏好标注。DeepSeek-R1 的核心训练方法
    - **DPO**（直接偏好优化）：直接从偏好对中学习，跳过奖励模型训练步骤
    - **GRPO**（组相对策略优化）：用组内相对排名替代传统价值函数。DeepSeek-R1 使用的 RLVR 具体算法
    核心趋势：用越来越少的人类标注数据做到越来越好的对齐效果
    2026 年部署趋势——**端云协同**："大模型做规划，小模型做执行"。大模型负责复杂推理和任务拆解（云端），轻量模型负责高频、低延迟的具体执行（端侧/边缘）。微软 Copilot+PC 的 Phi Silica、Apple Intelligence、华为鸿蒙智能体框架均采用此模式。MoE（概念 24）天然适配这种分化——不同专家处理不同难度的子任务

21. 推理时模型在做什么：forward pass、decoding、为什么生成速度有快慢。回连概念 10（注意力机制）：推理时每个 token 都要做一次注意力计算，序列越长计算量越大——这就是为什么长文本生成慢

22. 温度、采样与幻觉：为什么同样问题不同回答、幻觉从哪来。可控对照实验对本概念教学效果影响显著——如果有模型访问（尤其是 API 可调 temperature），动手比较不同温度的输出；如果没有，用预设案例做分析式学习。加模型行为调试：不同参数（temperature/top-p/top-k）下输出差异的系统观察——实战中"调不动模型"最常见的前三个调试动作

23. 模型选择框架：成本/速度/质量三角——这个任务用哪个模型？什么时候升级、什么时候降级。三角之外还要看：上下文窗口需求、工具调用/结构化输出能力、指令遵循稳定性——三角初筛，这三项终判。2026 年新增维度——**模型经济**：
    - **长窗口 vs RAG 成本决策**：200K token 单次 $0.6 vs RAG 检索 $0.001——不是"能做就做"
    - **Prompt Caching**：Agent 80%+ Token 消耗是重复的（system prompt、工具定义）。缓存前缀后 Anthropic 成本降 90%、OpenAI 降 50%、Google 降 75%。核心原理：KV Cache 复用——相同前缀请求跳过最耗时的 prefill 阶段。容易踩的坑：多一个空格就全盘失效，匹配是逐字节的。参考：Claude Code 整个产品构建在 Prompt Caching 之上；ProjectDiscovery 三个月将缓存命中率从 7% 推到 84%，累计命中 98 亿 token
    - **自建 vs API 的 TCO 分析**：高频场景考虑自建，低频场景 API 更经济。MoE 架构（概念 24）通过只激活部分参数降低推理成本

24. MoE（混合专家）：解释为什么 GPT-4/DeepSeek 的"激活参数"和"总参数"是两个数。核心机制是路由器/门控——不是预设规则决定激活哪个专家，而是从数据中学到的分配策略。类比：分诊台护士根据症状把病人分到心内科/神经科/骨科，每个科室的医生只处理擅长领域的病人。MoE 自 GPT-4（2023 年）以来已是主流架构（DeepSeek-V2/V3、Mixtral 均用 MoE），不再是"前沿"而是"主流"——因此从阶段六移入阶段五

### 阶段六：前沿架构与应用（13 个概念）

> 本阶段覆盖四个领域：生成模型（图像/视频）、Agent 工程（Agent 循环/Harness Engineering/Agent 架构模式/多 Agent/记忆/Skills/经济性/组织）、模型前沿（推理模型/原生多模态）。Agent Skills 和 Agent 生产经济性是 2026 年新浮现的独立工程品类——它们不是附属知识，而是 AI 工程师的日常技能。

25. 图像生成原理：Stable Diffusion 直觉——正向扩散（逐步加噪）+ 反向扩散（逐步去噪），UNet 预测噪声，文本条件引导生成方向

26. 视频理解与生成：视频 = 图像序列 + 时间维度。核心挑战是时序一致性——相邻帧之间的人物/物体不能突变。视频生成模型（Sora/Veo）将时间维度编码进扩散过程

27. AI Agent 基础循环——2026 年精确定义：Agent = Model + Scaffolding + Harness
    - **Model**：裸 LLM，文本进文本出。没有记忆、没有循环、不会主动做任何事。它可以"表达"调用工具的意图，但不能真正执行
    - **Scaffolding**（管"怎么想"）：模型可感知的一切——系统提示词、工具描述/定义、输出格式约束、记忆注入时机和内容。Scaffolding 塑造模型的行为边界，但不负责运行。训练阶段 Scaffolding 决定模型学到什么
    - **Harness**（管"怎么跑"）：驱动模型运行的一切——调用循环、工具执行与结果处理、停止条件判断、错误恢复、沙箱隔离。推理阶段 Harness 决定模型怎么跑
    完整公式：Agent = Model + Scaffolding + Harness。日常简化为 Agent = Model + Harness 可接受，但设计和调试时必须拆开——Agent 犯错时，改 Scaffolding（调提示词/换工具描述）和改 Harness（加验证步骤/改停止条件）是两个完全不同的调试方向。Agent 不是"更聪明的 LLM"，而是 LLM + 工具调用 + 循环决策——核心机制仍是 ReAct 循环（思考→行动→观察→思考），但它只是 Harness 层的循环策略之一。与概念 18（Function calling）的关系：Function calling 是一次性的工具调用，Agent 是多轮循环的工具调用 + 自主决策。关键设计问题：什么时候停止循环？工具调用结果如何整合进下一轮思考？

    Agent 设计模式体系（Google Agentic Design Patterns，21 模式）：基础层（提示链/路由/并行化）→ 进阶层（反思/工具使用/规划）→ 高级层（多智能体协作/记忆管理/知识检索/推理/安全防护/评估监控）。与 Anthropic Building Effective Agents 的一致性：二者都将"简单优先"作为核心原则——从最基础的提示链开始，仅在必要时增加复杂度。

28. Harness Engineering（驾驭工程）——2026 年 AI 工程最核心的新范式。三次跃迁：Prompt Engineering（2023，优化单次输入的表达质量）→ Context Engineering（2025，管理每次调用的信息环境）→ Harness Engineering（2026，管理 Agent 作为持续运行系统的全部行为边界）。
    核心理念（Mitchell Hashimoto，HashiCorp 创始人，2026 年 2 月）：每当 Agent 犯错，就构建工程化方案确保它不再重蹈覆辙。
    核心组件：
    - **约束层**：规则引擎、输出验证、权限控制——在 Agent 执行前拦住危险操作
    - **反馈回路**：自动检测输出质量→标记错误模式→更新约束规则
    - **工作流控制**：多步任务的编排、检查点、回滚机制
    - **持续改进循环**：从每次错误中自动提炼规则（如 Hermes Agent 的 SKILL.md 模式）
    完整范式链——**Vibe Coding → SDD → Harness Engineering**：
    - **Vibe Coding**（2024-25）：自然语言描述→AI 生成代码。零门槛但代码质量停留在 Demo 级，超过 10,000 行架构腐化速度远超人工
    - **SDD / Spec-Driven Development**（2025-26）：规格是第一公民。先用结构化格式定义"做什么"，AI 在规格约束下生成代码。规格是"可执行契约"，代码是"最后一公里实现"。解决的是"让 AI 写对代码"
    - **Harness Engineering**：SDD 的基础上再加运行时约束、验证、纠错、自治分级。解决的是"让 AI 持续写对代码"
    **Agent 自治分级**（Gartner 2026）——不是"给不给 Agent 自由"，而是"什么场景给什么级别"：
    - L1 观察者：只读数据、做总结。治理要点：数据隔离、输出审计
    - L2 建议者：生成方案、起草文档。治理要点：人工决策、建议记录
    - L3 审批执行者：能执行但每步需人工确认。治理要点：审批流设计、异常拦截
    - L4 自主执行者：限定边界内独立完成。治理要点：实时监控、异常熔断、快速回滚
    **Human-in-the-Loop (HITL)**：不是安全补丁，是架构基础组件。五眼联盟（CISA/NSA/NCSC 等六机构）2026 年联合发布全球首个 AI Agent 安全部署指南，将 HITL 定为核心原则。51.2 万行 Claude Code 源码揭示的实践：七种权限模式 + ML 分类器预审，核心 while-loop 不到 100 行，95% 代码在循环之外的基础设施层
    关键区别：LangChain/LangGraph/CrewAI 等 SDK 框架解决"如何构建 Agent"，Harness 解决"Agent 运行时如何被管理、监督、纠错"。OpenAI 2026 年 2 月报告——3 人团队用 Codex 在 Harness Engineering 方法论下 5 个月生成 100 万行生产级代码、合并约 1500 个 PR，零行人类手写。中国信通院 2026 年 4 月启动 Harness Engineering 研究报告编制

29. AI 编程 Agent 架构模式——以 Claude Code 和 Codex CLI 为案例，解剖 Agent 架构设计的底层逻辑：
    - **TUI 优先的设计哲学**：四个最具影响力的 AI 编程工具全部选择终端而非 GUI。GUI 的结构性限制——上下文碎片化、鼠标交互税、语义间隙。TUI 是人类意图最接近机器执行的路径
    - **两条安全路线**：Claude Code = analyze-first（LLM 分类器预审+七种权限模式，跨平台一致但绕过抗性较低）；Codex CLI = sandbox-first（内核级沙箱——macOS Seatbelt/Linux Landlock+seccomp，确定性拦截但跨平台实现不一致）
    - **Claude Code 四层扩展体系**（2026 年 3 月源码泄露揭示的通用 Agent 设计模式，51.2 万行 TypeScript）：
      * **Skills**（管"会什么"）：把常用做法封装为能力包，Agent 在需要时加载。本质是结构化的领域知识注入——不是插件市场，是"把套路固化下来"
      * **Hooks**（管"什么时候自动做"）：在 Agent 生命周期特定节点（执行命令前、写文件后、任务结束时）自动触发脚本。不参与决策，只做检查
      * **MCP**（管"能连到什么外部世界"）：标准化工具接入协议。同一个 MCP server 可被 Claude Desktop、Cursor、Codex、自研 Agent 同时复用
      * **Subagents**（管"谁来做"）：并行任务分发 + Worktree 文件系统隔离。复杂任务拆为子 Agent 并行/串行执行，各自独立工作目录
      四层叠在一起，Agent 才从一个会话工具变成可扩展的编程代理系统
    - **核心循环 + 基础设施模式**：源码揭示——核心 while-loop（调模型→跑工具→结果喂回→再调模型）不到 100 行。50 万行代码 95% 在循环之外：五层上下文压缩管线（防止 token 爆炸）、七模式权限系统、Append-only 会话存储（保证断点恢复）。任何生产级 Agent 系统都需要这个比例——核心逻辑极简，基础设施极厚
    - **设计启示**：analyze-first 适合人机协同审批场景，sandbox-first 适合高风险自主执行场景。四层扩展体系是通用 Agent 架构模式——不局限于 Claude Code

    **2026 年 Coding Agent 生态全景与选型**（2026 年 6 月补充）：
    Claude Code 和 Codex CLI 是基础层，之上已发展出完整的工具矩阵。**SDK 嵌入型**：Codex Python SDK（`pip install openai-codex`，直接嵌入应用，复用登录态）、Codex Sites（一键生成交互式网站）。**团队协作型**：Cursor Teams（Composer 独立额度 + Premium 席位 $96/月）、GitHub Copilot 桌面应用（Agent-native desktop experience）。**快速原型型**：Replit Agent（单 prompt 构建完整业务：网站+移动+slides+视频）。**企业平台型**：OpenClaw（进入微软企业生态）、Hermes Agent（桌面应用公测）。**训练增强型**：NVIDIA Polar 框架（不改 Agent 代码，在 API 边界做 GRPO 训练，让 Codex 在 SWE-Bench Verified 上从 3.8%→26.4%）。选型原则：SDK 嵌入适合已有产品中加 AI 能力，TUI Agent 适合深度开发，快速原型工具适合验证想法，企业平台适合团队部署。实际工作中你可能同时用 3-4 个——关键不是"选哪个"，是"什么时候用什么"

30. 多 Agent 协作：多个 Agent 如何分工、通信、协调。

    **前置决策——Workflow vs Agent**（Anthropic *Building Effective Agents* 核心框架）：
    不是所有多步骤任务都需要 Agent。Workflow = LLM 和工具通过预定义代码路径编排，流程固定可预测；Agent = LLM 动态指导自身流程和工具使用，自主控制任务完成方式。工程原则：**从最简单的方案开始，仅在必要时增加复杂性。** Agent 以延迟和成本换取灵活性——先判断这 trade-off 是否值得。五个标准 Workflow 模式：Prompt Chaining（链式串行）、Routing（分类分发）、Parallelization（并行处理）、Orchestrator-Worker、Evaluator-Optimizer

    **五种多 Agent 架构模式**（2026 生产部署统计）：
    - **Orchestrator-Worker**（~70% 生产部署）：一个调度器拆解任务→分配给专业 Worker→汇总。优点：全局可控、溯源方便。缺点：调度器是单点。关键洞察："编排质量直接影响产出质量——如何描述任务、如何分配角色，比选择什么模型更重要"
    - **Pipeline（流水线）**：A→B→C 顺序流转。适用：流程固定的内容创作、代码审查
    - **Hierarchical（层级制）**：CEO→Manager→Executor 层层委托。适用：复杂组织级任务
    - **Swarm / Choreography（去中心化）**：Agent 之间直接通信，无中心控制。适用：动态探索性任务，但一致性难保证
    - **Market-based（竞标制）**：Agent 竞标任务，系统选择最优报价。适用：资源优化场景
    两种形态对比：设计时定义协作流程 = "提前画好流程图"（Pipeline/Orchestrator），运行时动态路由 = "Agent 自己决定把任务分给谁"（Swarm/Market-based）。回连概念 19（协议体系）：MCP 接工具、A2A 接 Agent、ANP 接网络

    **多 Agent 的决策依据——为什么不用单一 Agent？**：单一 Agent 的上下文窗口有限（记忆衰减）、跨领域专业稀释（通用大模型在垂直领域比专用模型低 27% 成功率）、单点故障风险。KPMG 2026 Q1：54% 组织已部署 AI Agent，73% 尝试跨部门 Agent 自动化。Gartner：到 2026 年底 50% 以上大型企业将部署多 Agent 系统

    **多 Agent 消息基础设施**（2026 年 6 月补充）：多 Agent 协作在工程落地时面临三个基础设施问题——状态丢失（Agent A 崩溃后 Agent B 不知道上下文）、级联故障（一个 Agent 超时拖垮整个协作链）、突发负载（多个 Agent 同时请求同一资源）。Apache RocketMQ 2026 年 6 月发布 AI 专用消息引擎：Lite-Topics（轻量级主题，无需事先声明，Agent 动态创建通信频道）、有序消息（保证同一任务的消息按顺序投递）、智能流量整形（检测到下游 Agent 过载时自动降速）。这些不是"用 MQ 就能解决"的——传统消息队列为微服务设计，Agent 场景需要动态拓扑、不确定延迟、长时间会话

31. Agent 记忆与上下文：短期记忆（当前对话上下文）、长期记忆（向量存储+检索，回连概念 13/16）、工作记忆（当前任务的中间状态和执行计划）。

    **记忆技术三代演进**：
    - 1.0 向量记忆（2023-24）：把对话历史塞进向量数据库，按相似度检索。问题：语义碎片化、无法回答"我上次跟你说的那个客户的偏好是什么？"
    - 2.0 结构化记忆（2024-25）：MemGPT/Letta 提出 OS 式分层管理——核心记忆（身份+固定知识）+ 归档记忆（溢出到外部存储，需要时换入）。Agent 自主管理记忆分页
    - 3.0 记忆即基础设施（2025-26）：记忆不再是 Agent 的"功能模块"，而是独立的工程品类。Mem0 Cloud（6.8 万星，$42M B 轮，2026 推企业安全版）、NVIDIA Memoria（GTC 2026 发布——首个"Git for Memory"框架，Copy-on-Write 让记忆可回溯/可审计/可信赖）、Zep（内置 DMR 基准测试）

    **三大学派**（2026 年学术共识）：
    - **图基学派**（Graph-based）：用知识图谱组织记忆，实体间关系是核心。代表：Graphiti（3.2 万星）
    - **操作系统学派**（OS-inspired）：Agent 自主管理记忆分页/换入换出/压缩/遗忘。代表：Letta/MemGPT（3.5 万星）
    - **观测学派**（Observational）：全量记录原始交互+智能压缩+从交互中提取用户画像和任务模式。代表：Mem0（6.8 万星）

    **记忆的自我进化**（Hermes 模式）：Agent 完成复杂任务后自动抽取可复用推理模式，以 SKILL.md 持久化——记忆不是被动存储，是主动学习。**记忆策展**（Memory Curation）：自动去重、合并相似项、归档过时内容，避免记忆库膨胀退化。

    选型框架（2026 实用判断）：初创快速落地选 Mem0，研究探索选 Letta/A-MEM，企业工作流选 LangGraph Memory，知识密集型（法律/金融）选 LlamaIndex Memory，高精度合规选 Zep。但关键原则是：**先不用框架直接用 RAG+向量库，等"记忆管理"本身成为瓶颈再引入专用方案**

32. 推理模型：o1/o3/DeepSeek-R1/Claude extended thinking——模型内部的"慢思考"。可操作的直觉：standard LLM = 每个 token 固定计算量；reasoning model = 动态分配更多计算量给困难问题，在内部生成"草稿→检查→修正→输出"。本质仍是自回归生成，只是在输出最终答案前多跑了几轮内部推理。模型选择决策：简单任务用普通模型，多步推理/数学/逻辑任务才需要推理模型

33. 原生多模态 + GUI Agent：同一个网络同时理解文本+图像+音频——关键洞察是共享表征空间：文本 token 和图像 patch 被映射到同一个向量空间，同一套注意力机制在文本和图像之间自由操作。与传统多模态（各模态分别编码再拼接）有本质区别。

    **GUI Agent / Computer Use**——多模态 Agent 的关键落地形态：
    API Agent 依赖目标系统开放 API（毫秒级执行、权限边界清晰但需要系统配合），Computer Use Agent 通过视觉感知直接操作图形界面（零集成成本、可操作任何有 GUI 的软件包括遗留系统，但稳定性受 UI 变化影响）。核心能力链：截图→视觉理解（识别按钮/输入框/菜单栏）→结构化动作序列（点击/键入/拖拽）→执行→观察结果→调整。Anthropic 2026 年 3 月发布 Claude Computer Use 桌面版，端侧方案 Mano-P（58.2% OSWorld 全球第一）实现屏幕截图完全不出设备的本地推理。
    港大黄超 2026 年的判断：**CLI 可能才是真正 AI 原生的 Computer Use 方式**——不是让 AI 适应人类工具（GUI），而是让数字世界说 AI 的语言（CLI/API）。这个洞察影响深远：未来 Agent 的设计可能不再是"让 AI 学会用人类的软件"，而是"为 Agent 重新设计交互接口"

34. Agent Skills 编写与管理——2026 年 Agent 能力扩展的新范式。Skills 不是插件，不是工具，是结构化的领域知识注入：SKILL.md 格式正在成为跨 Claude Code / Codex CLI / Cursor / OpenCode / OpenClaw 的通用 Agent 扩展标准。Skills 的核心构成：触发条件（什么时候加载这个技能）、工作流（遇到这类问题怎么做）、领域知识（这类问题特有的术语/约束/陷阱）、输出格式（面向用户的最终呈现）。

    **为什么 Skills 是独立工程品类**：Tool 管"能做什么"（调 API、读文件、发邮件），Skill 管"怎么做好"（完整工作流+领域经验+输出标准）。Tool 是无状态的原子操作，Skill 是有状态的多步流程。一个好的 Skill 封装了领域专家处理特定问题的完整方法论——不是"调用搜索 API"，而是"当用户说'最近 AI 有什么'，先判断他要的是日报还是精选，再选正确的端点，再把人话时间窗转换成 API 参数，最后把 ISO 时间转成'2 小时前'"。

    **2026 年 Skills 生态现状**：商汤开源 SenseNova-Skills（四大办公能力套件：图像信息图生成/数据分析/PPT 创建/深度研究），Google DeepMind 开源 Science Skills（科学发现专用工具包，token 效率更高），NVIDIA 为 Jetson 设备发布 agent skills。社区出现"书籍→Skill"管线：用 Claude Opus 4.8 把一本书提炼为可调用的 AI Skill（45 分钟、约 30 万 token、成本不到 20 元人民币），保留原书框架命名和思维模式。

    **Skill Distillation（技能提炼）**（2026 年 5 月新概念）：不同于知识蒸馏（压缩模型权重）或 RAG（检索事实），技能提炼是第三种知识转移——前沿大模型（Opus 4.7/GPT-5.1/Gemini 3 Pro）负责撰写标准化 SKILL.md 流程文件，本地小模型（Qwen 35B/Gemma 26B）直接执行这些文件。本质是"提取并转移操作流程，让大模型当教师、小模型当执行者"。回连概念 20（端云协同）：Skills 是端云协同的具象化——云侧大模型设计流程（写 Skill），端侧小模型执行流程（跑 Skill）

    **Skill 训练工程化**（微软 SkillOpt，2026 年 5 月开源，4.8k stars）：将 SKILL.md 当作可训练状态来优化——用 epoch/batch/validation gate 的训练范式迭代 skill 文档，而非靠人工手写或一次性生成。Optimizer 模型分析 rollout 轨迹→生成增/删/改编辑→仅在验证集上严格提升时才接受修改。产出物为 300-2000 token 的 `best_skill.md`，部署时零额外推理开销。在 6 个基准×7 个模型×3 种 harness 的 52 个评测单元上全部达到最佳或并列最佳，GPT-5.5 平均提升 +23.5 分。回连概念 20（训练流水线——Skills 的训练流程复用了 ML 训练的 epoch/验证集/学习率衰减等核心概念）

35. Agent 生产经济性与护栏——把 Agent 从"能用"推到"敢用"的两个关键维度。

    **成本控制**：模型价格战让 token 越来越便宜，但 Agent 的多轮循环让总消耗膨胀——单轮 $0.001 的模型跑 100 轮就是 $0.1，一个复杂任务可能上千轮。核心控制策略：
    - **预算上限**：OpenRouter 护栏架构支持按 Agent/按周设置硬性预算上限（如 $1000/week），触碰即熔断
    - **模型分级路由**：OpenRouter Auto Router 新增 `cost_quality_tradeoff` 参数（0-10），0=永远选最强模型，10=永远选最便宜模型。简单任务（文本分类/格式转换）路由到便宜模型，复杂推理才调用贵模型
    - **Token 效率优化**：IBM 研究——在理解大型遗留代码库任务中，Agent Logic 方法（用程序分析引导 LLM）比纯 LLM 基线 token 消耗低约 30 倍，代码覆盖度提升 20%-45%。核心洞察：不是换更便宜的模型，是让 Agent 调用模型的次数更少、每次更精准
    - **长上下文 vs RAG 成本线**：200K token 单次 $0.6 vs RAG 检索 $0.001——理解这个数量级差异，才能在设计阶段做正确决策

    **护栏体系**（Guardrails as Architecture，不是后装插件）：OpenRouter 的可堆叠护栏架构代表了 2026 年主流方案——预算限制（硬性熔断）→ 数据留存控制（Zero Data Retention）→ 模型/提供商限制（拒绝列表）→ 提示注入防御 → DLP/敏感信息检测。每层独立开关，按需叠加拿起来用。关键设计原则：护栏不是"防止 Agent 做坏事"，是"限制 Agent 做坏事的半径"——假设 Agent 一定会被攻破或犯错，护栏把这个错误的爆炸半径控制在可接受范围内

    实际数据：Uber 因四个月内 AI 预算超支限制员工使用，Salesforce 花 $3 亿买 Anthropic tokens 并冻结工程招聘。Agent 经济性不是"精益优化"，是"会不会把公司花破产"。

36. AI-Native 工程组织与流程——Agent 编程从个人工具变成团队默认工作方式后，工程组织怎么变。

    Claude Code 团队在 Code w/ Claude SF 2026 上分享的实践经验：
    - **规划 JIT 化**：不再提前写详细设计文档。需求来时，用 Agent 快速生成原型→团队评审→决定方向。设计文档在原型验证后才写，"先看到能跑的东西再讨论"
    - **"先问 Claude"**：遇到任何技术问题时，先让 Claude 回答，再决定是否需要人工讨论。上下文收集从"人肉查文档"变成"Agent 做第一轮调研"
    - **代码审查角色分化**：Claude 处理风格一致性、测试覆盖、常见反模式——这些是"体力型审查"。人工审查聚焦法律合规、安全风险、架构一致性——这些是"判断型审查"。工程瓶颈从"写代码太慢"变成"验证和审查跟不上代码生成速度"
    - **Plan.md 约束模式**（社区总结的"智能体工程 22 条技巧"核心）：不是让 Agent 自由发挥。先写 plan.md 明确定义"做什么/不做什么/怎么验证/分几个 Phase"，Agent 在 plan.md 的约束下执行。plan.md 是人与 Agent 之间的"可执行契约"

    核心转变：从"人主导编码"到"人主导方向、Agent 执行"。IDE 不再是中心工具，终端和 plan.md 才是。这个转变对 AI 工程师的就业有直接含义——面试时能说出 AI-Native 团队怎么运转，比会调 prompt 值钱得多。

## 层二 动态更新协议

数据源：AI HOT API（aihot.virxact.com），公开免费，无需 Token。
获取方式和关键词逻辑见 learning-skill.md "AI基础 层二动态更新"段。

关键词映射（仅用于筛选，泛匹配词已剔除）：

| 当前阶段 | 关键词 |
|---------|--------|
| 阶段一 | AI定义/AGI/ASI |
| 阶段二 | 神经网络/激活函数/反向传播 |
| 阶段三 | Transformer/注意力机制/上下文窗口/BPE/tokenizer/SentencePiece |
| 阶段四 | RAG/Embedding/Prompt/Context Engineering/structured output/幻觉/function calling/MCP/A2A/ACP/ANP/Agent安全/Harness安全/sandbox/Streamable HTTP/Tool Annotations |
| 阶段五 | 预训练/微调/RLHF/RLVR/GRPO/DPO/蒸馏/量化/推理/MoE/模型选择/temperature/prompt cache/模型经济/端云协同/small model |
| 阶段六 | 多模态/视频生成/图像生成/Agent/Harness Engineering/SDD/Gartner L1-L4/HITL/Claude Code/Codex/Skills/Hooks/Subagents/Workflow/Orchestrator/多Agent/Agent记忆/Mem0/Letta/GUI Agent/Computer Use/推理模型/native multimodal/Skill Distillation/Agent护栏/Agent预算/AI-Native工程组织/plan.md |

> 判定标准：OpenAI/Anthropic/Google/DeepSeek 官方源优先。知名研究者或媒体次之。标题不含公司名时无法判断来源→看摘要或正文。API 不可达时静默跳过，不影响正常学习。

## 进度

- 当前阶段：阶段一
- 当前概念：概念 2
- 下一个概念：三种学习范式：监督学习、无监督学习、强化学习
- 概念总数：36（v3.1 更新：新增Agent Skills与技能提炼 +Agent生产经济性与护栏 +AI-Native工程组织与流程；概念29扩展Coding Agent生态全景与选型；概念30扩展多Agent消息基础设施；概念17补充Agent安全威胁实证）
