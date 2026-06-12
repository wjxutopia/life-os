# Changelog

## [v0.3.0] — 2026-06-13 · 物产丰收

### 学习内容增长

- phase0-python lessons 1.1~1.8（变量→import与模块）+ practice 配套练习
- learning concepts/lessons 批量 frontmatter 更新（status/mastery/credibility 校准）

### 知识资产入库

- zhishiku raw/ 文章体系建立：10+ 信源文章（Loop Engineering/涌现/知识蒸馏/内容创作方法论/Native org/Founders Playbook）
- zhishiku raw/books/ FDE 实战技术规格书（3 模型横纵分析）
- zhishiku raw/assets/ PDF + Skill 源码（darwin/nuwa/founders-playbook）
- zhishiku notes/ 笔记系统上线（闪念/文献/永久 + 系统说明）

### 自动化工具体系完善

- concept-review-bridge 幂等修复（review_date 用日报日期、last_review 匹配则 skip）
- bridge 跨域消歧义（概念N 数字直匹配 + Boss 域兜底）
- drop-roller.py 新工具（掷骰+zhishiku 标签匹配知识掉落）
- calc-xp.py JSON 输出加 stat_block（Markdown 统计表，LLM 直接贴）
- daily-prefill.py 复习行加 [领域] 前缀
- obsidian-git 2.38.3 安装（自动提交关闭，手动模式）
- .gitignore 排除 __pycache__ 和 *.pyc

### 清理

- 删除 review-schedule.md ×4 + INDEX.md（review_scheduler.py 替代落地）
- 删除 zhishiku/templates/daily-template.md（已迁出至顶层 templates/）

### 协议落地

- `/act`：roadmap-advancer 预推进
- `/review`：9→11 步，加 roadmap-advancer / concept-review-bridge --apply / concept-status-check / drop-roller
- learning-skill.md：会话启动/复习/结束三步脚本化
- learning/CLAUDE.md：review→mastered mastery -1 修为 +1

---
## [v0.2.0] — 2026-06-13 · 脚本优先

### 全局原则

- 全局 CLAUDE.md 新增「脚本优先」：能用脚本就别用语义判断。确定性计算（日期、计数、查表、文件 I/O）→ Python 脚本；理解/判断/生成 → LLM

### zhishiku 结构清理

- 删除 `zhishiku/journal/`（日记已迁出至顶层 Life OS）
- 删除 `zhishiku/templates/`（模板已迁出至顶层 `templates/`）
- `zhishiku/projects/` 迁出至顶层 `E:\life-os\projects\`
- 新建 `zhishiku/notes/笔记系统说明.md` + 三种笔记模板（闪念/文献/永久）
- zhishiku/CLAUDE.md 精简：移除 journal/templates/projects/notes 定义，只保留 wiki 区域规则

### 知识图谱

- `graph.json` 排除 51 个非知识文件（dashboard、journal、templates、CLAUDE、CHANGELOG、raw、roadmap、备课等）
- 图谱只保留 zhishiku/wiki + learning/*/concepts/lessons/research/MOC，约 280 个纯知识节点

### 断链清零

- `dashboard/断链面板.md`：dataviewjs 读取 Obsidian `metadataCache.unresolvedLinks`，但发现对 `.md` 后缀路径误报
- 最终改用文件系统扫描：`tools/vault-scan.py --scanner broken-links`
- 全库 641→0 断链：zhishiku 去掉不存在的 wikilink 保留文字；learning research `概念N`/`concept-N` 格式统一映射到 `concepts/NN_名称.md`；网文创作 concepts 加 aliases 修复短名互链

### 自动化工具体系（17 个文件）

**共享模块**（`tools/shared/`）：
- `vault_utils.py`：parse_frontmatter, find_md_files, extract_wikilinks, build_file_index, resolve_link
- `formulas.py`：combo_multiplier, calc_level, review_interval, roll_dice, calc_daily_xp, detect_boss_phase_changes

**流程层**：
- `daily-prefill.py`：读取系统状态+复习调度→生成预填日报，MIT 从 roadmap 自动推导
- `calc-xp.py`：解析日报 checkbox→计算 XP/Combo，支持 --update 写回 frontmatter
- `state-writer.py`：正则替换原子更新系统状态（XP/Combo/Boss/成就），保留原始 YAML 格式
- `roadmap-advancer.py`：检测日报完成→自动推进 roadmap current_task，支持 Python 和 AI 两种 roadmap 格式
- `concept-update.py`：正则更新 concept mastery/last_review/status
- `concept-review-bridge.py`：日报勾了复习→自动更新对应 concept 的 mastery，支持 --auto 提取 + --passed/--failed

**结构层**：
- `vault-scan.py`：11 个扫描器（broken-links, stale, orphan, sourceless, confidence-inflation, empty-notes, duplicate-files, large-files, frontmatter, orphan-attachments + compound "lint"）
- `index-sync.py`：index.md ↔ 实际文件双向差集
- `glossary-drift.py`：glossary 引用断链 + 概念未注册
- `ingest-dedup.py`：raw 源是否已摄入检测

**校验层**：
- `metadata-validator.py`：132 concept frontmatter 合规性（必填字段、值域、标签 taxonomy）
- `concept-status-check.py`：status↔mastery 逻辑矛盾检测
- `moc-sync.py`：MOC 阶段表概念计数是否与实际一致

**辅助**：
- `review_scheduler.py`：扫描 132 概念，按 mastery 间隔表计算到期日
- `fix-links.py` / `fix-research-links.py` / `add-aliases.py`：一次性修复脚本

### Lint 流程重构

- zhishiku `lint-guide.md` 检查维度拆分为自动化（脚本预筛）+ 语义（LLM），新增 glossary-drift 和 index-sync
- Lint 启动预检：`vault-scan --scanner lint` + `glossary-drift` + `index-sync`
- zhishiku `ingest-guide.md` 第 0 步加入 `ingest-dedup.py` 去重

### 协议脚本化

- `/act`：7 步 LLM → 4 步（2 脚本+2 LLM），token 省约 70%
- `/review`：7 步 LLM → 7 步（5 脚本+2 LLM），token 省约 80%
- learning/CLAUDE.md 新增「自动化脚本」section，5 个工具各有用法和触发时机

### Bug 修复

- `index-sync` Python `Path.stem` 对 `Human 3.0 四象限发展模型` 错误切分（`.0` 被当扩展名）→ 改用文件名手动去 `.md`
- 8 个脚本 Windows GBK 编码炸 → 批量加 `io.TextIOWrapper(utf-8)`
- state-writer 不幂等 → `--journal-date` + `last_journal_processed` 字段去重
- roadmap-advancer 不幂等 → 同 journal 跑两次只推进一次
- prefill 数据漏传 → `--json` 和 `--create` 共享一次 scan_concepts()
- PyYAML dump 格式漂移 → state-writer 改用正则替换，不动原文缩进
- 安装 PyYAML 支持嵌套 YAML 解析（boss 结构含嵌套 dict）

---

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
