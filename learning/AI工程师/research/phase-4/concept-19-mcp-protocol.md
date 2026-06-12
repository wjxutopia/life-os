# 概念19 — MCP / 模型上下文协议 · 研究缓存

**关联概念**: [[learning/AI工程师/concepts/27_Agent基础循环.md|concept-27 Agent基础循环]] [[learning/AI工程师/concepts/30_多Agent协作.md|concept-30 多Agent协作]] [[learning/AI工程师/concepts/34_Agent-Skills.md|concept-34 Agent Skills]]

---

## 查询记录

### 2026-04-22 — Anthropic 发布 MCP 生产级 Agent 构建指南
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: 连接 Agent 与外部系统的三种方式：直接 API 调用、CLI、MCP。MCP 通过标准化协议层实现一次集成、多客户端兼容。SDK 月下载量达 3 亿次，每日数百万用户通过 Claude 使用 MCP。构建高效 MCP 服务器的关键模式：开发远程服务器实现最大覆盖范围、设计细粒度工具、处理错误与重试。
- **可信度**: 🟢 官方博客，数据可验证
- **链接**: https://claude.com/blog/building-agents-that-reach-production-systems-with-mcp
- **关联**: [[learning/AI工程师/concepts/27_Agent基础循环.md|概念27 Agent基础循环]] [[learning/AI工程师/concepts/30_多Agent协作.md|概念30 多Agent协作]]
- **结论**: MCP 概念的基础参考文档。3 亿 SDK 月下载是协议采用率的核心数据点。

### 2026-04-25 — AI 时代的竞争战略：商品化互补品
- **来源**: Tomer Tunguz 博客（VC 分析）
- **类型**: 🟡 权威二手
- **关键发现**: Anthropic 效仿 Google（免费提供地图/邮箱/OS 以推动搜索），通过免费开放 MCP 数据标准、Claude Code 等互补产品推动核心模型使用。战略核心：广泛使用→更多数据→更智能模型→增长飞轮。
- **可信度**: 🟡 VC 分析，逻辑自洽但属外部解读
- **链接**: https://www.tomtunguz.com/competitive-strategy-in-ai
- **关联**: [[learning/AI工程师/concepts/23_模型经济.md|概念23 模型经济学]]
- **结论**: MCP 不仅是技术协议，也是 Anthropic 的平台战略武器。适合作为"开放标准背后的商业逻辑"教学案例。

### 2026-04-29 — Claude 创意工作套件 MCP 连接器
- **来源**: Anthropic Newsroom
- **类型**: 🏛 官方一手
- **关键发现**: Claude 通过 MCP 连接器直接集成 Blender、Autodesk、Adobe 等主流创意软件。在 Adobe 系列中可调用 50 多款应用，在 Autodesk Fusion 中通过对话创建 3D 模型，在 Blender 中通过自然语言操作 Python API。
- **可信度**: 🟢 官方发布
- **链接**: https://www.anthropic.com/news/claude-for-creative-work
- **关联**: [[learning/AI工程师/concepts/25_图像生成.md|概念25 图像生成]]
- **结论**: MCP 垂直落地的典型案例——创意/设计行业。展示了 MCP 如何让 AI 从"聊天"进化为"操作专业工具"。

### 2026-05-12 — Anthropic 开源金融 AI 全栈模板
- **来源**: Anthropic GitHub（经 X 用户 @frxiaobei 转述）
- **类型**: 🏛 官方一手
- **关键发现**: 10 个端到端智能体模板、7 个垂直插件、11 家主流金融数据商的 MCP 连接器，覆盖投研/投行/风控。从个人插件到企业 API 多种部署方式，可集成至 Microsoft 365 及私有云。
- **可信度**: 🟢 官方开源，可验证
- **链接**: https://x.com/frxiaobei/status/2053861985008431398
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|概念30 多Agent协作]] [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35 Agent经济学]]
- **结论**: MCP 在金融垂直领域的最完整落地范例。11 家数据商的连接器数量说明协议生态在金融领域已具备生产可用性。

### 2026-05-13 — Claude 进军法律行业，发布 20+ MCP 连接器
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: 为法律行业发布 20 多个 MCP 连接器及 12 个专用插件，深度集成合同管理、文档处理等核心软件栈。Claude 可直接在 Word、Outlook 中完成起草、修订、条款比对。
- **可信度**: 🟢 官方发布
- **链接**: https://claude.com/blog/claude-for-the-legal-industry
- **关联**: [[learning/AI工程师/concepts/34_Agent-Skills.md|概念34 Agent Skills]]
- **结论**: 法律是文档密集型行业的 MCP 落地范例。20+ 连接器覆盖合同/文档/邮件三大法律核心场景。

### 2026-05-20 — Claude Managed Agents 推出 MCP 隧道（自托管沙箱 + 安全网关）
- **来源**: Claude Blog
- **类型**: 🏛 官方一手
- **关键发现**: MCP 隧道通过轻量网关让 Agent 安全连接企业私有网络内的数据库与 API，无需公网暴露。自托管沙箱允许在用户自有基础设施上运行工具。隧道处于研究预览阶段，沙箱已公测。
- **可信度**: 🟢 官方发布
- **链接**: https://claude.com/blog/claude-managed-agents-updates
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|概念17 Agent安全]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]]
- **结论**: MCP 协议从"开放连接"走向"安全连接"的标志性更新。隧道解决了企业部署 MCP 的最大障碍——内网穿透与数据驻留。

### 2026-05-23 — Google I/O 发布 WebMCP，Chrome 149 原生支持
- **来源**: Google AI（X 官方账号）
- **类型**: 🏛 官方一手
- **关键发现**: WebMCP 作为开放标准在 Chrome 149 中推出，允许网页直接向 Agent 暴露功能接口。Google 同时发布 Antigravity 2.0 桌面应用及 CLI、Gemini API 托管 Agent 服务、AI Studio 移动端 App，构成完整的 Agent 开发工具链。
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/GoogleAI/status/2057871583843135978
- **关联**: [[learning/AI工程师/concepts/30_多Agent协作.md|概念30 多Agent协作]] [[learning/AI工程师/concepts/33_多模态与GUI-Agent.md|概念33 多模态+GUI Agent]]
- **结论**: Google 将 MCP 理念推进到浏览器层。WebMCP + Chrome 意味着 MCP 不再只是后端协议，而是 Web 平台的潜在标准层。

### 2026-05-27 — Anthropic 披露 Claude 隔离控制架构（含 MCP 权限管理）
- **来源**: Anthropic Engineering
- **类型**: 🏛 官方一手（事故复盘 + 工程实践）
- **关键发现**: 三重防护机制：沙箱/虚拟机/网络出口控制限制运行环境；系统提示词+模型训练引导行为；对 MCP 服务器、第三方插件实施细粒度权限管理。以 Claude Code、claude.ai、Claude Cowork 为例阐述不同产品的隔离架构差异。
- **可信度**: 🟢 官方工程博客
- **链接**: https://www.anthropic.com/engineering/how-we-contain-claude
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|概念17 Agent安全]] [[learning/AI工程师/concepts/28_Harness工程.md|概念28 Harness工程]]
- **结论**: MCP 安全控制的官方实践指南。细粒度权限管理是 MCP 在企业环境落地的必要条件。

### 2026-05-28 — OpenAI 产品支持私有 MCP 服务器安全连接
- **来源**: OpenAI Developers（X 官方账号）
- **类型**: 🏛 官方一手
- **关键发现**: ChatGPT、Codex 和 Responses API 现可连接团队内部网络的私有 MCP 服务器，通过仅出站 HTTPS 传输，无需将服务器暴露于公网。
- **可信度**: 🟢 官方发布
- **链接**: https://x.com/OpenAIDevs/status/2059703536825565499
- **关联**: [[learning/AI工程师/concepts/17_Agent安全.md|概念17 Agent安全]]
- **结论**: OpenAI 正式接入 MCP 生态——这是 MCP 成为跨厂商标准的决定性信号。加之 Anthropic 自身的 MCP 隧道，私有 MCP 连接正在成为行业共识方案。

### 2026-05-28 — Runway 推出 MCP 服务器，AI Agent 可直接生成图像与视频
- **来源**: Runway News
- **类型**: 🏛 官方一手
- **关键发现**: Runway MCP 服务器接入 Gen-4.5、Seedance 2.0、GPT Image 2、Kling 3.0、Nano Banana Pro 等多款 SOTA 模型，允许 Claude/ChatGPT/Cursor 在对话界面中直接生成图像与视频，无需切换工作流。
- **可信度**: 🟢 官方发布
- **链接**: https://runwayml.com/news/mcp
- **关联**: [[learning/AI工程师/concepts/25_图像生成.md|概念25 图像生成]] [[learning/AI工程师/concepts/26_视频生成.md|概念26 视频理解]]
- **结论**: MCP 在创意工具领域的又一重大采用。Runway 的接入使 MCP 成为连接"理解型 AI"与"生成型 AI"的桥梁。

### 2026-05-29 — Google 推出 Google Pay & Wallet Developer MCP Server
- **来源**: Google Developers Blog
- **类型**: 🏛 官方一手
- **关键发现**: 允许 AI 开发助手和 IDE 安全连接实时 API 与账户上下文，在 IDE 内完成文档搜索、Wallet pass 验证、集成状态检查和商户账户管理。旨在减少上下文切换，提供实时可靠的 AI 辅助开发。
- **可信度**: 🟢 官方发布
- **链接**: https://developers.googleblog.com/supercharge-your-integration-workflow-with-the-google-pay-wallet-developer-mcp-server
- **关联**: [[learning/AI工程师/concepts/35_Agent经济性与护栏.md|概念35 Agent经济学]]
- **结论**: MCP 走向支付/金融基础设施的信号。Google Pay 是交易级别的 API，其 MCP 化意味着 MCP 正在进入对安全性和可靠性要求最高的场景。

### 2026-06-04 — Reachy Mini 添加 MCP 工具
- **来源**: Hugging Face：Blog（RSS） + https://huggingface.co/blog/adding-mcp-tools-to-reachy-mini
- **类型**: 🏛 官方一手
- **关键发现**: Reachy Mini 推出了公开的 MCP canary Space，用于远程工具调用
- **可信度**: 🟢 + HuggingFace官方
- **链接**: https://huggingface.co/blog/adding-mcp-tools-to-reachy-mini
- **关联**: [[learning/AI工程师/concepts/18_Function calling.md|concept-18-function-calling]]
- **结论**: 教学中用于概念与行业实践连接

### 2026-06-06 — PolarDB-X Zero 上线：30秒全分布式数据库
- **来源**: X：阿里云 / Alibaba Cloud (@alibaba_cloud) + https://x.com/alibaba_cloud/status/2062781182417490310
- **类型**: 🟠 单一来源
- **关键发现**: PolarDB-X Zero 上线了！ 无需注册；只需一次 API 调用；30 秒内获得一个全分布式数据库；原生 HNSW 向量索引——内置兼容 MySQL 的引擎
- **可信度**: 🟠 + 社媒/X
- **链接**: https://x.com/alibaba_cloud/status/2062781182417490310
- **关联**: [[learning/AI工程师/concepts/13_Embedding与向量检索.md|concept-13-embedding-retrieval]] [[learning/AI工程师/concepts/29_AI编程Agent生态.md|concept-29-coding-agent-ecosystem]]
- **结论**: 教学中用于概念与行业实践连接
