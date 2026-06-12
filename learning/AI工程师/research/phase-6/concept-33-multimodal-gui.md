# 概念 33 — 原生多模态 + GUI Agent · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/25_图像生成.md|concept-25 图像生成]] [[learning/AI工程师/concepts/26_视频生成.md|concept-26 视频理解]] [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]]

---

## 查询记录

### 2026-06-04 — Holo3.1 快速本地 Computer Use Agent
- **来源**: AI HOT 2026-06-02，Hugging Face Blog
- **类型**: 🏛 官方开源发布
- **关键发现**: 基于 Qwen 模型家族的 Computer Use 智能体系列，覆盖桌面/网页/移动环境。尺寸：0.8B、4B、9B、35B-A3B，首次发布量化检查点（FP8/Q4 GGUF/NVFP4）。在 AndroidWorld 基准中 35B-A3B 从 67%→79.3%。NVFP4 量化相比 BF16 实现 1.74 倍 token 吞吐量，平均步骤时间从 6.8 秒→3.3 秒
- **可信度**: 🟢 官方开源
- **链接**: https://huggingface.co/blog/Hcompany/holo31
- **结论**: 本地化+量化+多尺寸是 Computer Use Agent 在 2026 年的关键趋势。支持函数调用协议，可在第三方 Agent 框架中部署

### 2026-06-04 — Perplexity Personal Computer for Windows
- **来源**: AI HOT 2026-06-03，X：Perplexity
- **类型**: 🏛 官方产品发布
- **关键发现**: 在本地机器上运行，协调用户每天使用的应用和文件。首先向等候名单上的付费 Max 和 Enterprise Max 订阅用户推送
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/perplexity_ai/status/2062189045728596080
- **结论**: Computer Use Agent 从研究走向消费产品的里程碑

### 2026-06-04 — 港大黄超：CLI 是真正 AI 原生的 Computer Use 方式
- **来源**: 前期研究
- **类型**: 🟡 学术观点
- **关键发现**: 不是让 AI 适应人类工具（GUI），而是让数字世界说 AI 的语言（CLI/API）。未来 Agent 的设计可能不再是"让 AI 学会用人类的软件"，而是"为 Agent 重新设计交互接口"
- **可信度**: 🟡 学术观点，有争议
- **结论**: 作为教学的"反常识钩子"效果极佳——让学生重新思考"AI 应该适应人还是人应该为 AI 重新设计工具？"

### 2026-05-14 — Anthropic Computer Use 最佳实践 + OpenAI Codex Windows 安全沙箱
- **来源**: X（BestBlogs 早报 @hongming731）
- **类型**: 🟡 二手汇总
- **关键发现**: Anthropic 官方 CU 指南关键建议：解决点击偏移的根本原因、推荐分辨率策略、必须采用虚拟机隔离与人工确认门控。OpenAI 工程师为 Codex 构建 Windows 安全沙箱：通过专属安全标识符和写受限令牌实现操作系统层面的强制文件系统隔离。
- **可信度**: 🟡 二手汇总，原始资料（Anthropic 指南 + OpenAI 工程博客）可交叉验证
- **链接**: https://x.com/hongming731/status/2054701978924859865
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|概念17 Agent安全]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]]
- **结论**: GUI Agent 的安全实践双视角——Anthropic 关注操作安全（点击偏移/分辨率/人工门控），OpenAI 关注系统隔离（OS 级沙箱）。两者互补，是 GUI Agent 从 demo 走向生产的必要安全基础。

### 2026-05-29 — Perplexity Computer 集成 Microsoft Office 套件
- **来源**: Perplexity（X 官方账号）
- **类型**: 🏛 官方产品发布
- **关键发现**: Perplexity Computer 现已直接集成 Word、Excel、PowerPoint、Outlook。在应用侧边栏中直接使用 Computer 起草文档、建模、制作演示文稿和处理邮件。
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/perplexity_ai/status/2060013442720010598
- **关联**: [[learning/AI工程师/concepts/29_AI编程Agent生态.md|概念29 编码智能体生态]]
- **结论**: GUI Agent 从"操作网页"扩展到"操作桌面应用"的标志性集成。Office 套件是生产力场景的最大 GUI Agent 战场，Perplexity + Microsoft 的合作意味着这个市场正在形成。

### 2026-06-05 — Gemini macOS 双击 Command 附加活动窗口
- **来源**: X：Gemini (@GeminiApp) + https://x.com/GeminiApp/status/2062652523945836770
- **类型**: 🟠 单一来源
- **关键发现**: 使用适用于 macOS 的 Gemini 应用，获取针对屏幕内容的定制帮助；💻 只需同时按下两个 Command ⌘ 键，即可将当前活动窗口无缝附加到聊天中，无需手动截图或切换标签页
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/GeminiApp/status/2062652523945836770
- **关联**: [[learning/AI工程师/concepts/15_Context工程.md|concept-15-context-engineering]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Gemini Live 支持实时创建编辑图像
- **来源**: X：Gemini (@GeminiApp) + https://x.com/GeminiApp/status/2062936486509785385
- **类型**: 🟠 单一来源
- **关键发现**: 你现可直接在 Gemini Live 中创建和编辑图像；无论是测试房间装饰、解决数学问题，还是制作可分享的梗图，所有操作都实时完成；只需打开 Gemini 应用，点击 Live 按钮，共享摄像头，告诉 Gemini 你想看到的
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/GeminiApp/status/2062936486509785385
- **关联**: [[learning/AI工程师/concepts/25_图像生成.md|concept-25-image-video-gen]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — 智能体协作应如同事般对话和手势
- **来源**: X：Michael Truell (@mntruell) + https://x.com/mntruell/status/2062955210897801520
- **类型**: 🟠 单一来源
- **关键发现**: 与 AI 智能体协作应感觉像与同事协作一样；你应能“与它们交谈”——不仅通过文本聊天，还能一起对着屏幕做手势、实时对话等
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/mntruell/status/2062955210897801520
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27-agent-loop]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — Google AI 本周产品更新：Nano Banana 2、Co-Scientist、dreamb...
- **来源**: X：Google AI (@GoogleAI) + https://x.com/GoogleAI/status/2062942864288387430
- **类型**: 🟡 权威二手
- **关键发现**: Google AI 本周发布多项更新：Nano Banana 2 及 Pro 正式 GA，可通过 Gemini Enterprise Agent Platform、Gemini API 和 Google AI Studio 获取；Co-Scientist 多智能体系统面向科研自动生成优化新假设；Google Labs 推出 dreambeans，根据用户 Google 应用数据每日生成个性化话题集；Gemma 4 12B 统一无编码器多模态模型可完全离线运行于笔记本
- **可信度**: 🟡 + 官方社媒
- **链接**: https://x.com/GoogleAI/status/2062942864288387430
- **关联**: [[learning/AI工程师/concepts/26_视频生成.md|concept-26-video-understanding]] [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30-multi-agent]] [[learning/AI工程师/concepts/31_Agent记忆.md|concept-31-agent-memory]]
- **结论**: 教学中用于概念与行业实践连接
