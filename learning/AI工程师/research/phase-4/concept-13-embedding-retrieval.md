# 概念13 -- Embedding 与向量检索: 语义搜索的原理 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/08_Token与嵌入空间.md|概念8]] [[learning/AI工程师/concepts/16_RAG.md|概念16]]

---

## 查询记录

### 2026-05-15 -- OpenSquilla: 智能路由 + 本地向量检索，Token 消耗降低 90%+
- **来源**: X：Vista (@vista8) + https://x.com/vista8/status/2054757474100760626
- **类型**: 🟠 单一来源（开源项目）
- **关键发现**: (1) 自动判断任务复杂度——简单问题路由至廉价模型，复杂任务分配给更强模型，路由决策在本地完成不消耗 token；(2) 通过增量发送与缓存命中机制，实际传输 token 减少 90%+；(3) 上下文将满时自动筛选并压缩关键信息，支持混合检索
- **可信度**: 🟠 开源项目，未独立验证
- **链接**: https://x.com/vista8/status/2054757474100760626
- **关联**: [[learning/AI工程师/concepts/16_RAG.md|概念16]]
- **结论**: 教学中用 OpenSquilla 展示向量检索在实战中的位置——不是孤立的"搜一下"，而是嵌入在模型路由、记忆压缩、成本控制的完整系统中

### 2026-05-15 -- IBM Granite Embedding Multilingual R2: 开源多语言嵌入模型，32K 上下文
- **来源**: Hugging Face：Blog + https://huggingface.co/blog/ibm-granite/granite-embedding-multilingual-r2
- **类型**: 🏛 官方一手
- **关键发现**: (1) Apache 2.0 开源，上下文长度 32K token，参数量低于 1 亿；(2) MTEB 检索评估同规模最佳，擅长多语言混合检索；(3) 轻量、可商用——说明 embedding 模型可以很小但效果很好
- **可信度**: 🟢 IBM 官方发布
- **链接**: https://huggingface.co/blog/ibm-granite/granite-embedding-multilingual-r2
- **关联**: [[learning/AI工程师/concepts/08_Token与嵌入空间.md|概念8]] [[learning/AI工程师/concepts/16_RAG.md|概念16]]
- **结论**: 教学中用 Granite Embedding 讨论"embedding 模型 vs 生成模型"——embedding 模型可以不到 1 亿参数就做到 SOTA 检索，而生成模型需要数十亿参数。两者的任务不同，规模需求也完全不同

### 2026-04-30 -- Gemini Embedding 2: 多模态统一嵌入空间
- **来源**: Google Developers Blog + https://developers.googleblog.com/building-with-gemini-embedding-2
- **类型**: 🏛 官方一手
- **关键发现**: (1) 文本/图像/视频/音频/文档映射到同一语义空间——真正多模态 embedding；(2) 支持超 100 种语言，Matryoshka 降维；(3) 为 RAG、视觉搜索等内容审核任务提供高效精准基础
- **可信度**: 🟢 Google 官方发布
- **链接**: https://developers.googleblog.com/building-with-gemini-embedding-2
- **关联**: [[learning/AI工程师/concepts/08_Token与嵌入空间.md|概念8]] [[learning/AI工程师/concepts/16_RAG.md|概念16]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33]]
- **结论**: 教学中用 Gemini Embedding 2 引出关键问题："如果文本和图片在同一个向量空间，搜索'红色的车'能直接找到红色车的图片吗？"答案是能——这就是多模态向量检索的核心价值

---

### 2026-06-06 — PolarDB-X Zero 上线：30秒全分布式数据库
- **来源**: X：阿里云 / Alibaba Cloud (@alibaba_cloud) + https://x.com/alibaba_cloud/status/2062781182417490310
- **类型**: 🟠 单一来源
- **关键发现**: PolarDB-X Zero 上线了！ 无需注册；只需一次 API 调用；30 秒内获得一个全分布式数据库；原生 HNSW 向量索引——内置兼容 MySQL 的引擎
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/alibaba_cloud/status/2062781182417490310
- **关联**: [[learning/AI工程师/concepts/19_MCP协议.md|concept-19-mcp-protocol]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — Persona Atlas：Hugging Face 上的开源人物思维映射工具
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/persona-atlas
- **类型**: 🏛 官方一手
- **关键发现**: Persona Atlas 是一个运行在 Hugging Face Inference Providers 上的开源项目；它通过工具调用代理执行真实网络搜索，生成公众人物的资料、事实清单和风格假设，然后让该人物回答十个关于身份、伦理等开放式问题；每个回答被转化为嵌入向量，从而在向量空间中对不同人物进行距离比较，并基于十个特质锚点绘制热力图；前端采用 Gradio，提供研究、比较和检查代理完整追溯三个标签页，预设多个人物角色，无需 token 即可直接体验
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/persona-atlas
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — Job Searcher
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/build-small-hackathon/job-search-blog
- **类型**: 🏛 官方一手
- **关键发现**: Hugging Face 发布 Job Searcher，一个基于 AI 的求职搜索工具；用户上传简历并设定偏好后，系统使用教师模型 DeepSeek V4 Pro 生成 LinkedIn 搜索查询，通过 JobSpy 抓取职位，再对学生模型 Qwen3-8B（8B 参数）进行 LoRA 微调，对每个职位从技能匹配、经验相关性、教育背景、行业领域契；训练在 Modal 平台单张 A100 上完成；推理部署于 Hugging Face ZeroGPU Space，使用 llama.cpp 实现流式输出
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/build-small-hackathon/job-search-blog
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]] [[learning/AI工程师/concepts/20_训练流水线.md|concept-20-training-pipeline]]
- **结论**: 教学中用于概念与行业实践连接
