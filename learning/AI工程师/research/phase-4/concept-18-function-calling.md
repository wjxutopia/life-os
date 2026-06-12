# 概念18 -- Function calling: 让 AI 调用外部工具 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/14_Prompt工程.md|概念14]] [[learning/AI工程师/concepts/19_MCP协议.md|概念19]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]

---

## 查询记录

### 2026-05-02 -- Apple 强化智能体: 推理时反馈机制提升工具调用准确性
- **来源**: Apple Machine Learning Research + https://machinelearning.apple.com/research/reinforced-agent-inference-feedback
- **类型**: 🏛 官方一手（ACL 2026 接收论文）
- **关键发现**: (1) 评审员 Agent 在推理时对主 Agent 的中间决策轨迹进行即时评估并生成结构化反馈；(2) 主 Agent 在单次运行中动态调整工具选择与参数调用——无需 prompt 调整或模型重训练；(3) 突破了传统后验评估无法在运行中修正行为的局限
- **可信度**: 🟢 Apple 官方研究，ACL 2026 接收
- **链接**: https://machinelearning.apple.com/research/reinforced-agent-inference-feedback
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]
- **结论**: 教学中用这个案例讨论"function calling 不只是调用一次"——Function calling（概念 18）是一次性的工具调用，而 Agent（概念 27）需要多轮调用 + 运行时纠错。这篇论文展示了两者之间的桥梁：如何让单次 function calling 在 Agent 循环中自我纠正

### 2026-04-30 -- Claude Code 提示缓存实践: 工具定义置于前缀以最大化共享
- **来源**: Claude：Blog + https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything
- **类型**: 🏛 官方一手
- **关键发现**: (1) 将静态系统提示和工具定义置于 prompt 前端以最大化共享前缀——利用 prompt caching 降低延迟和成本；(2) 不在会话中切换模型、不增删工具以维持缓存前缀稳定；(3) 工具过多时通过轻量存根或专用工具规避缓存失效
- **可信度**: 🟢 Anthropic 官方工程实践
- **链接**: https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23]]
- **结论**: 教学中用这个案例讲"工具定义的隐藏成本"——每个 function 的 JSON Schema 描述都消耗 token。工具定义放在 prompt 前缀可以复用缓存，但增加或修改工具会导致缓存全部失效。这是 function calling 的工程经济学

### 2026-05-20 -- Forge: 工具调用防护机制，8B 模型从 53% 到 99%
- **来源**: Hacker News：AI 热帖 + https://github.com/antoinezambelli/forge
- **类型**: 🟠 单一来源（开源项目）
- **关键发现**: (1) 通过错误解析、重试提示、步骤强制等机制提升工具调用能力；(2) 8B 模型在复杂多步 Agent 任务中从 53% 提升到 99%；(3) 三种集成方式：全托管工作流运行器、共享调度器、防护中间件
- **可信度**: 🟠 开源项目，未独立验证
- **链接**: https://github.com/antoinezambelli/forge
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|概念15]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]
- **结论**: 教学中用 Forge 讲"小模型也能做好 function calling"——function calling 不只是大模型的专利，通过工程化的错误处理和重试机制，8B 模型也能达到 99% 成功率

---

### 2026-06-04 — xAI Grok语音模型上线Vapi平台
- **来源**: X：xAI (@xai) + https://x.com/xai/status/2062209374039499178
- **类型**: 🟡 权威二手
- **关键发现**: 试试 @Vapi_AI 上最自然的TTS和性价比最高的STT API；来自 @xai 的Grok STT和Grok TTS现已在企业语音AI平台Vapi上线；基于Vapi构建自定义语音智能体，可让它们用客户的语言交流、在受监管的工作流中捕捉重要细节，并在每次通话中明显更具人性化
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/xai/status/2062209374039499178
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-04 — Reachy Mini 添加 MCP 工具
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/adding-mcp-tools-to-reachy-mini
- **类型**: 🏛 官方一手
- **关键发现**: Reachy Mini 推出了公开的 MCP canary Space，用于远程工具调用
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/adding-mcp-tools-to-reachy-mini
- **关联**: [[learning/AI工程师/concepts/19_MCP协议.md|concept-19-mcp-protocol]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Anthropic：让Claude成为化学家
- **来源**: Anthropic：Research（发表成果 · 网页） + https://www.anthropic.com/research/making-claude-a-chemist
- **类型**: 🏛 官方一手
- **关键发现**: Anthropic与顶尖化学家合作，提升Claude在化学领域的实用性；首个白皮书测试Claude在NMR谱图分析上的表现：在20个化合物上，对比Claude Opus 4.7、Opus 4.6、Sonnet 4.6与ChemDraw、MestReNova的正向预测（从结构预测谱图）和反向结构解析（从实验谱图推断结构）能力；所有化合物选自模型训练截止日期后发布的ChemRxiv预印本，以避免选择偏差
- **可信度**: 🟢 + Anthropic官方
- **链接**: https://www.anthropic.com/research/making-claude-a-chemist
- **关联**: [[learning/AI工程师/concepts/01_AI全景定位.md|concept-01-ai-ml-dl-llm]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — Persona Atlas：Hugging Face 上的开源人物思维映射工具
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/persona-atlas
- **类型**: 🏛 官方一手
- **关键发现**: Persona Atlas 是一个运行在 Hugging Face Inference Providers 上的开源项目；它通过工具调用代理执行真实网络搜索，生成公众人物的资料、事实清单和风格假设，然后让该人物回答十个关于身份、伦理等开放式问题；每个回答被转化为嵌入向量，从而在向量空间中对不同人物进行距离比较，并基于十个特质锚点绘制热力图；前端采用 Gradio，提供研究、比较和检查代理完整追溯三个标签页，预设多个人物角色，无需 token 即可直接体验
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/persona-atlas
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13-embedding-retrieval]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — Job Searcher
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/job-search-blog
- **类型**: 🏛 官方一手
- **关键发现**: Hugging Face 发布 Job Searcher，一个基于 AI 的求职搜索工具；用户上传简历并设定偏好后，系统使用教师模型 DeepSeek V4 Pro 生成 LinkedIn 搜索查询，通过 JobSpy 抓取职位，再对学生模型 Qwen3-8B（8B 参数）进行 LoRA 微调，对每个职位从技能匹配、经验相关性、教育背景、行业领域契；训练在 Modal 平台单张 A100 上完成；推理部署于 Hugging Face ZeroGPU Space，使用 llama.cpp 实现流式输出
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/job-search-blog
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13-embedding-retrieval]] [[learning/AI工程师/concepts/20_训练流水线.md|concept-20-training-pipeline]]
- **结论**: 教学中用于概念与行业实践连接
