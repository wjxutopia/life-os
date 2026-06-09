# Changelog

## [v0.1.0] — 2026-06-09 · D-Day + 1

### 系统架构

- 新建 Life OS 顶层 vault，嵌套 zhishiku（知识库）和 learning（学习库）作为子 vault
- 单一数据源 `dashboard/系统状态.md` 存储所有游戏状态（XP/等级/Combo/Boss/成就/赛季）
- 三层 CLAUDE.md 分层治理：顶层（军师+吐槽角色）→ zhishiku（Wiki 维护者）→ learning（AI 学习导师）
- 目录：`dashboard/` `templates/` `journal/` `reviews/` `zhishiku/` `learning/`

### 游戏机制

- 任务三分类：🔴主线/MIT(10XP) 🔵支线/Boss进度(5XP) ⚪日常/习惯(2XP)
- Combo 系统：连续主线首通 ×1.0 → ×1.5(3天) → ×2.0(6天) → ×3.0(11天)
- 升级曲线：`level = floor(log₂(total_xp / 100 + 1)) + 1`
- Boss 战四阶段：侦察 → 交战 → 斩杀 → 归档，阶段切换由任务完成数自动检测
- 随机奖励掷骰：70%普通 / 25%稀有(×2XP+知识掉落) / 5%史诗(×3XP+MVP评价)
- 死亡/重生：连续3天不通主线 → 回退到上次周复盘检查点，保留经验值
- 赛季结算：每月一次，汇总 XP/Boss/成就/技能树，下赛季难度上调
- 10个隐藏成就：first_blood、combo_7、combo_30、week_100pct、cross_domain、boss_slayer、boss_hunter、knowledge_drop_10、season_champion、phoenix
- 知识掉落：25%稀有奖励中约40%概率从 zhishiku/wiki/concepts/ 随机匹配概念

### 可视化

- `dashboard/主页.md` — 游戏风格 HUD 仪表盘，dataviewjs 渲染属性概览 + Boss 进度 + 学习概览 + 标准 Dataview 渲染分类任务块
- `dashboard/行动台.md` — 每日任务总览（标准 Dataview TASK 查询）
- `dashboard/属性面板.md` — 等级/XP/技能树/成就/赛季 Dataview 面板
- `dashboard/复盘面板.md` — 周统计 + Boss 进度 + 五句话复盘入口
- `dashboard/人生游戏.md` — 反愿景/身份声明/光荣榜/原则/游戏规则
- CSS snippet `game-hud.css` — 暗色卡片网格布局 + 金色主题 + 阴影深度 + 全局隐藏 frontmatter 显示
- Minimal 主题 + extended-colorschemes + headings CSS snippets
- 移除 Homepage 插件（导致启动崩溃），改用 Obsidian 默认行为（重开上次文件）

### Claude Code 交互

- `/act` — 每日启动：读取系统状态 → 分析未完成任务/待复习概念/活跃Boss → 生成MIT建议+支线+日常 → 写入日记 → 等待确认
- `/review` — 复盘：计算XP/Combo/Boss阶段/死亡重生/隐藏成就 → 随机掷骰 → 更新系统状态 → 生成军师日报 → 写入日记
- `/status` — 查看状态：输出等级/XP/Combo/Boss/赛季一句话摘要
- 三层 slash commands：`.claude/commands/act.md` `.claude/commands/review.md` `.claude/commands/status.md`

### 模板体系

- `templates/行动台模板.md` — Templater 动态日期，MIT/支线/日常/自由书写/军师日报区
- `templates/复盘模板.md` — 五句话复盘 + Dataview 周统计
- `templates/每日模板.md` — 日记模板（含 tasks_completed/xp_earned/combo_today/boss_updates/drops_today 字段）

### 迁移与适配

- zhishiku 从 `E:\zhishiku\` → `E:\life-os\zhishiku\`
- learning 从 `C:\Users\Administrator\.claude\learning\` → `E:\life-os\learning\`
- zhishiku/home.md：移除日记区，添加 Life OS 仪表盘导航
- zhishiku/CLAUDE.md：journal/ 禁区改为迁出说明
- learning/CLAUDE.md：courses/ 路径更新为 `E:/cankaokecheng/`
- learning/AI工程师/全栈学习方案.md：路径基准更新
- learning/AI工程师/备课.md：新增课程简称→目录名映射表

### 性能优化

- 3996 个 course markdown 文件从 learning/ 移至 `E:/cankaokecheng/`，vault .md 总量 4259 → 331
- Dataview 排除 `.git/` 和 `.obsidian/` 目录
- 关闭 Obsidian Sync 避免尝试同步 4000+ 文件
- 移除 Homepage 插件（启动崩溃）

### 首日运行验证

- 2026-06-08 D-Day：系统调试，4支线全清，Boss「多头之眼」侦察→交战
- 2026-06-09：概念1学习日，/act + /review 完整链路验证通过
