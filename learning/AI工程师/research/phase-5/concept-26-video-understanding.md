# 概念26 -- 视频理解与生成: 视频 = 图像序列 + 时间维度 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/12_自回归生成.md|概念12]] [[learning/AI工程师/concepts/25_图像生成.md|概念25]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33]]

---

## 查询记录

### 2026-05-22 -- LongCat-Video-Avatar-1.5: 音频驱动数字人视频生成框架
- **来源**: 美团 LongCat：HuggingFace 新模型 + https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5
- **类型**: 🏛 官方一手
- **关键发现**: (1) Whisper-Large 音频编码器优化唇部动态流畅度与自然度；(2) 精准唇形同步、全身时序稳定性、长视频身份一致性；(3) DMD2 步蒸馏技术——仅需 8 步高效推理；(4) 泛化至动漫、动物及多人交互场景
- **可信度**: 🟢 美团官方开源发布
- **链接**: https://huggingface.co/meituan-longcat/LongCat-Video-Avatar-1.5
- **关联**: [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33]]
- **结论**: 教学中用 LongCat 讲"时序一致性"——视频生成的独有挑战：第 1 帧的嘴型和第 30 帧的嘴型必须连贯，人物不能在第 15 帧突然变脸。这是视频区别于图像的核心

### 2026-05-27 -- Gemini Omni 视频生成提示词技巧: 镜头调度 + 动作节奏控制
- **来源**: X：Google AI (@GoogleAI) + https://x.com/GoogleAI/status/2059381218660270435
- **类型**: 🏛 官方一手
- **关键发现**: (1) 五项提示词技巧——利用模型已有现实世界知识、精确文本渲染、专业镜头指令（推拉摇移）、迭代编辑、动作节奏/情绪直接调整；(2) "像电影摄影师一样调度画面"——视频生成需要时间维度的控制
- **可信度**: 🟢 Google 官方指南
- **链接**: https://x.com/GoogleAI/status/2059381218660270435
- **关联**: [[learning/AI工程师/concepts/14_Prompt工程.md|概念14]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33]]
- **结论**: 教学中用 Gemini Omni 的"镜头指令"讲视频的时间维度——视频 prompt 比图像 prompt 多一个时间轴：不仅要描述"什么"，还要描述"怎么动"。推拉摇移是电影语言在 AI 视频生成中的直接映射

### 2026-05-20 -- NVIDIA LongLive 2.0: 首个 4-bit 量化长视频生成基础设施
- **来源**: X：Berry Xia (@berryxia) + https://x.com/berryxia/status/2056767536033894825
- **类型**: 🏛 官方一手（NVIDIA 研究员）
- **关键发现**: (1) 端到端长视频生成基础设施，支持 FP4 量化——5B 模型达 45.7 FPS；(2) 覆盖训练、蒸馏、多镜头生成、序列并行、KV 缓存优化及异步解码部署；(3) 解决以往长视频生成速度慢或仅限短片的瓶颈
- **可信度**: 🟢 NVIDIA 研究员开源发布
- **链接**: https://x.com/berryxia/status/2056767536033894825
- **关联**: [[learning/AI工程师/concepts/21_推理机制.md|概念21]]
- **结论**: 教学中用 LongLive 2.0 讲"视频生成的工程挑战"——视频 = 帧数 x 图像计算量，不做优化根本不可行。4-bit 量化将计算需求压缩到可接受范围，45.7 FPS 已经超过实时播放速率

### 2026-05-04 -- Runway Characters: 自回归逐帧生成，37ms/帧实现实时交互
- **来源**: Runway：News + https://runwayml.com/news/building-runway-characters
- **类型**: 🏛 官方一手
- **关键发现**: (1) 基于通用世界模型 GWM-1，单张参考图像实时转化为视频角色；(2) 自回归逐帧生成 24fps 高清视频——每帧仅 37ms 模型处理时间；(3) 用户停止说话到角色响应仅 1.75 秒服务器延迟
- **可信度**: 🟢 Runway 官方技术分享
- **链接**: https://runwayml.com/news/building-runway-characters
- **关联**: [[learning/AI工程师/concepts/12_自回归生成.md|概念12]] [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27]]
- **结论**: 教学中用 Runway Characters 讲"视频如何自回归生成"——每帧 37ms，一秒钟要生成 24 帧，而且每帧都要和前几帧保持时序一致。自回归 + 时序一致是视频生成的双重工程挑战

---

### 2026-06-06 — Google AI 本周产品更新：Nano Banana 2、Co-Scientist、dreamb...
- **来源**: X：Google AI (@GoogleAI) + https://x.com/GoogleAI/status/2062942864288387430
- **类型**: 🟡 权威二手
- **关键发现**: Google AI 本周发布多项更新：Nano Banana 2 及 Pro 正式 GA，可通过 Gemini Enterprise Agent Platform、Gemini API 和 Google AI Studio 获取；Co-Scientist 多智能体系统面向科研自动生成优化新假设；Google Labs 推出 dreambeans，根据用户 Google 应用数据每日生成个性化话题集；Gemma 4 12B 统一无编码器多模态模型可完全离线运行于笔记本
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/GoogleAI/status/2062942864288387430
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|concept-33-multimodal-gui]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 社区基于MiniCPM-V 4.6打造财务分析工具AccountingLLM
- **来源**: X：面壁智能 OpenBMB (@OpenBMB) + https://x.com/OpenBMB/status/2062889699056984281
- **类型**: 🟠 单一来源
- **关键发现**: 社区开发者使用面壁智能- **结论**: 教学中用于概念与行业实践连接

### 2026-06-07 — 【事实审查补充】Veo 系列精确版本时间线与规格纠正
- **来源**: Google AI Blog、Google Cloud docs、9to5google
- **类型**: 🟢 多源交叉
- **关键发现**: (1) Veo: 2024.05 Google I/O, 1080p (非 4K)；(2) Veo 2: 2024.12.16, 4K 分辨率；(3) Veo 3: 2025.05 Google I/O (非 Q3), API 最大 8 秒 (非 15s), 1080p (4K 仅内部演示), 新增原生音频
- **可信度**: 🟢 Google 官方公告
- **链接**: https://blog.google/, https://cloud.google.com/vertex-ai/generative-ai/docs/
- **关联**: [[learning/AI工程师/concepts/25_图像生成.md|concept-25]]
- **结论**: 课程中 Veo 版本/规格/时间线多处有误，已系统性修正: Veo(2024.05,1080p)→Veo 2(2024.12,4K)→Veo 3(2025.05,8s,1080p+音频)
