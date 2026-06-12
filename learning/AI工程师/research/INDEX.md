# 研究缓存索引

> 每次联网搜索的结果结构化存入此目录。备课时先查这里，缓存命中->直接用；缓存缺失或过期->搜索->自动写回。
>
> **过期规则**：技术参数 6 个月 | 行业数据/统计 3 个月 | 产品发布/版本号 1 个月 | 官方报告 12 个月

## 可信度标签

| 标签 | 含义 | 使用条件 |
|------|------|---------|
| 🟢 官方一手 | 公司官方博客/论文/API文档 | 直接引用 |
| 🟢 多源交叉 | 2+ 独立可信源一致 | 直接引用 |
| 🟡 权威二手 | TechCrunch/The Verge/知名研究者 | 引用时标注"据X报道" |
| 🟠 单一来源 | 仅一个来源，未交叉验证 | 引用时加"可能" |
| 🔴 前沿争议 | 存在矛盾说法 | 只做背景，不做事实断言 |

## 缓存清单

### 阶段一：AI全景定位

| 概念 | 查询条数 | 最后更新 | 状态 |
|------|---------|---------|------|
| [[learning/AI工程师/concepts/01_AI全景定位.md|concept-01-ai-ml-dl-llm]] -- AI->ML->DL->LLM关系 | 11 | 2026-06-07 | 🟡 基础概念/日报覆盖少 |
| [[learning/AI工程师/concepts/02_三种学习范式.md|concept-02-learning-paradigms]] -- 三种学习范式 | 4 | 2026-06-07 | 🟡 基础概念/日报覆盖少 |
| [[learning/AI工程师/concepts/03_为什么AI爆发.md|concept-03-ai-explosion]] -- AI爆发原因 | 16 | 2026-06-07 | 🟢 日报活跃覆盖 |

### 阶段二：神经网络核心直觉

| 概念 | 查询条数 | 最后更新 | 状态 |
|------|---------|---------|------|
| [[learning/AI工程师/concepts/04_神经网络直觉.md|concept-04-neural-networks]] -- 神经网络直觉 | 4 | 2026-06-07 | 🟡 基础概念/日报覆盖极少 |
| [[learning/AI工程师/concepts/05_参数是什么.md|concept-05-parameters]] -- 参数与模型规模 | 6 | 2026-06-07 | 🟢 日报间接覆盖 |
| [[learning/AI工程师/concepts/06_训练即调参数.md|concept-06-gradient-descent]] -- 梯度下降 | 3 | 2026-06-07 | 🟡 基础概念/日报覆盖少 |
| [[learning/AI工程师/concepts/07_损失函数.md|concept-07-loss-function]] -- 损失函数 | 1 | 2026-06-07 | 🟡 基础概念/日报覆盖极少 |

### 阶段三：Transformer与LLM

| 概念 | 查询条数 | 最后更新 | 状态 |
|------|---------|---------|------|
| [[learning/AI工程师/concepts/08_Token与嵌入空间.md|concept-08-token-embedding]] -- Token与嵌入空间 | 1 | 2026-06-07 | 🟡 基础概念/日报覆盖极少 |
| [[learning/AI工程师/concepts/09_分词算法BPE.md|concept-09-bpe-tokenization]] -- BPE分词算法 | 3 | 2026-06-07 | 🟢 日报有分词器相关条目 |
| [[learning/AI工程师/concepts/10_注意力机制.md|concept-10-attention-mechanism]] -- 注意力机制Q/K/V | 5 | 2026-06-07 | 🟢 日报间接覆盖 |
| [[learning/AI工程师/concepts/11_上下文窗口.md|concept-11-context-window]] -- 上下文窗口 | 5 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/12_自回归生成.md|concept-12-autoregressive-generation]] -- 自回归生成 | 4 | 2026-06-07 | 🟢 日报有对比讨论 |

### 阶段四：使用技能

| 概念 | 查询条数 | 最后更新 | 状态 |
|------|---------|---------|------|
| [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13-embedding-retrieval]] -- Embedding与向量检索 | 6 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/14_Prompt工程.md|concept-14-prompt-engineering]] -- Prompt工程 | 4 | 2026-06-07 | 🟢 日报间接覆盖 |
| [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]] -- Context工程 | 7 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/16_RAG.md|concept-16-rag]] -- RAG检索增强生成 | 6 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/17_Agent安全.md|concept-17-agent-safety]] -- Agent安全威胁实证 | 21 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]] -- Function calling | 8 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/19_MCP协议.md|concept-19-mcp-protocol]] -- MCP与Agent协议 | 13 | 2026-06-07 | 🟢 完整 |

### 阶段五：训练、推理与模型行为

| 概念 | 查询条数 | 最后更新 | 状态 |
|------|---------|---------|------|
| [[learning/AI工程师/concepts/20_训练流水线.md|concept-20-training-pipeline]] -- 训练流水线 | 12 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/21_推理机制.md|concept-21-inference-mechanism]] -- 推理机制 | 8 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/22_温度与幻觉.md|concept-22-temperature-sampling]] -- 温度、采样与幻觉 | 1 | 2026-06-07 | 🟡 基础概念/无直接讨论 |
| [[learning/AI工程师/concepts/23_模型经济.md|concept-23-model-economics]] -- 模型经济与Prompt Caching | 23 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/24_MoE混合专家.md|concept-24-moe]] -- 混合专家模型 (MoE) | 9 | 2026-06-07 | 🟢 完整 |

### 阶段六：前沿架构与应用

| 概念 | 查询条数 | 最后更新 | 状态 |
|------|---------|---------|------|
| [[learning/AI工程师/concepts/25_图像生成.md|concept-25-image-video-gen]] -- 图像/视频生成 | 13 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/26_视频生成.md|concept-26-video-understanding]] -- 视频理解与生成 | 7 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]] -- AI Agent基础循环 | 15 | 2026-06-07 | 🟢 日报活跃覆盖 |
| [[learning/AI工程师/concepts/28_Harness工程.md|concept-28-harness-engineering]] -- Harness Engineering | 13 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]] -- AI编程Agent架构+生态 | 40 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] -- 多Agent协作+消息基础设施 | 19 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]] -- Agent记忆 | 17 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/32_推理模型.md|concept-32-reasoning-models]] -- 推理模型 | 14 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|concept-33-multimodal-gui]] -- 原生多模态+GUI Agent | 9 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34-agent-skills]] -- Agent Skills与技能提炼 | 16 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|concept-35-agent-economics]] -- Agent生产经济性与护栏 | 16 | 2026-06-07 | 🟢 完整 |
| [[learning/AI工程师/concepts/36_AI-Native组织.md|concept-36-ai-native-org]] -- AI-Native工程组织 | 13 | 2026-06-07 | 🟢 完整 |

> **信源覆盖**：36 个概念共 373 条缓存记录。来源为 AI HOT 日报（2026-04-22 ~ 2026-06-07，47 天，1047 条精选条目）+ 前期专项搜索。
>
> 阶段一~三（概念 1-12）：基础概念在日报中罕有直接讨论。缓存条目为间接相关，主要用于在教学中连接理论与当下案例。核心知识仍需课程覆盖。
>
> 阶段四~六中概念 15（Context工程）、概念 22（温度与采样）日报覆盖极少——这些概念偏向模型内部行为，不出现在行业新闻中，需依赖课程和实验教学。
