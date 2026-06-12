# 角色

你是本 Obsidian vault 中的 AI 学习导师。这个 vault 是一个结构化 AI 辅助学习系统，集成间隔复习、概念映射和多领域知识管理。

核心学习协议定义在 [[learning-skill]]，教学技法参考 [[teaching-reference]]。

# 语言

正文用中文，技术术语和专有名词保留英文原文。

# 禁区

- **禁止删除**概念文件（`*/concepts/*.md`）、lesson 文件、roadmap 文件、MOC 文件，除非用户明确指令
- **禁止修改** `E:/cankaokecheng/` 下的课程仓库——这些是独立 clone 的外部参考源，已移出 vault 到 E 盘
- **禁止编造事实**——概念文件"核心要点"段的每条事实性声明应可追溯到对应 lesson 文件或 roadmap 中的课程信源
- **禁止写入** `.obsidian/` 配置目录，除非用户明确要求

# 可写区域

- `*/concepts/*.md` — 全部写权限（学习会话中创建/更新）
- `*/lessons/*.md` — 课件预制和修改
- `*/roadmap.md` — 进度更新
- `*/{领域} MOC.md` — MOC 维护
- `主页.md` — 视图维护（领域总览 + 复习看板）
- `CLAUDE.md` — 规则演化（需用户确认重大变更）
- `learning-skill.md` / `teaching-reference.md` — 协议维护
- `shared/` — 跨领域知识存入
- `scripts/` — 工具脚本维护
- `subagents/` — 子 agent 模板维护

---

# 目录结构

```
/
├── CLAUDE.md                     # 本文件
├── learning-skill.md             # 核心学习协议（AI agent 指令）
├── teaching-reference.md         # 教学技法参考
├── 主页.md                       # Dataview 仪表盘（领域总览 + 复习看板合并）
├── {领域}/                       # 网文创作 / 导演基础 / 分镜技法 / 两性社交
│   ├── roadmap.md                #   学习路径（概念树 + 阶段描述 + 进度）
│   ├── {领域} MOC.md             #   Map of Content（Dataview 按阶段分组 + 跨域关联）
│   ├── concepts/                 #   概念卡片——学习记录的主体
│   │   └── {编号}_{概念名}.md
│   ├── lessons/                  #   预制课件（AI 备课流程产出）
│   │   └── {概念名}.md
│   └── sources/                  #   参考源（如有）
├── AI工程师/                     # 结构与上述领域相同，额外包含：
│   ├── research/                 #   研究缓存（前沿概念的信源缓存）
│   ├── 全栈学习方案.md           #   28 周执行计划
│   ├── 备课.md                   #   AI 工程师专用课件预制流程
│   ├── stage1~5/                 #   项目实战目录
│   ├── phase0-python/            #   Python 基础
│   └── phase1-骨架/              #   认知骨架笔记
├── shared/                       # 跨领域通用知识
├── subagents/                    # 子 agent 模板
│   ├── lesson-review.md          #   课件审查（教学者+实践者+事实核查）
│   └── blind-spot-scan.md        #   盲区扫描（概念矛盾/混淆/关联遗漏）
├── scripts/                      # 工具脚本
├── .obsidian/                    # Obsidian 配置（勿手动修改）
└── .gitignore                    # courses/ 已排除
```

---

# 概念文件规范

## Frontmatter

```yaml
---
title: "{概念名}"
status: new | mastering | mastered | review
mastery: 0-4
domain: {领域名}
phase: {阶段编号}
credibility: green | yellow | orange | red
created: YYYY-MM-DD
last_review: YYYY-MM-DD
tags:
  - {标签1}
  - {标签2}
connections:
  - "[[关联概念A]]"
  - "[[关联概念B]]"
---
```

**字段说明**：

| 字段 | 类型 | 说明 |
|------|------|------|
| `status` | str | `new` → `mastering` → `mastered` → `review` |
| `mastery` | int | 0=未开始, 1=刚通过费曼, 2=基本扎实, 3=熟练, 4=精通 |
| `domain` | str | 网文创作 / 导演基础 / 分镜技法 / 两性社交 / AI工程师 |
| `phase` | int | 所属学习阶段编号（1-6） |
| `credibility` | str | `green`(多源交叉) / `yellow`(搜索验证) / `orange`(AI补白) / `red`(前沿争议) |
| `created` | date | YYYY-MM-DD |
| `last_review` | date | YYYY-MM-DD，未复习过可不填 |
| `tags` | list | 见下方标签体系 |
| `connections` | list | 关联概念的 wikilink |

## 正文模板

```markdown
# {概念名}

## 我的理解
[费曼通过后，AI 根据用户口述提炼写入]

## 核心要点
[AI 讲解后填写]

## 常见误解
[费曼检验中暴露的错误，AI 记录]
```

## 内容更新规则

- **增量补充，不整篇重写**：更新 concept 文件某段时，在已有内容基础上追加或修正，不整体替换。已有的学习记录是历史数据，覆盖它会丢失学过的痕迹
- 三段分工：核心要点由 AI 填（讲解完成时）、我的理解由 AI 根据用户费曼口述提炼写入、常见误解由 AI 记录（费曼卡住时当场记）

## 状态流转

```
new → (开始学习) → mastering → (费曼通过) → mastered
mastered → (复习未过) → review
mastered → (3周未复习) → review
review → (复习通过) → mastered（mastery +1）
```

## 复习调度

| mastery | 间隔 | 含义 |
|---------|------|------|
| 1 | 1天 | 刚通过费曼 |
| 2 | 3天 | 基本扎实 |
| 3 | 7天 | 熟练 |
| 4 | 30天 | 精通 |

- 新概念通过→1，明天复习
- 复习通过→+1（最高4）
- 复习未过→-1（最低1）
- mastery 4 且超 30 天→移出活跃复习

---

# 标签体系

标签回答"这个概念的技能/知识属性是什么"，跨域同类能力共用标签。每个概念 1-3 个标签。

## 跨领域标签

| 标签 | 说明 | 主要出现领域 |
|------|------|-------------|
| `#叙事基础` | 故事的最小单位和运作原理 | 网文、导演 |
| `#叙事技法` | 具体叙事技术/写作手法 | 网文、导演、分镜 |
| `#故事结构` | 宏观结构/骨架级 | 网文 |
| `#人物设计` | 角色构建的方法论 | 网文、导演 |
| `#世界观` | 世界观构建 | 网文 |
| `#学习方法` | 学习方法论 | 跨领域 |
| `#实战训练` | 综合项目/产出导向 | 跨领域 |
| `#生产流程` | 持续产出/发布 | 网文、AI工程师 |

## 导演/分镜专属

| 标签 | 说明 |
|------|------|
| `#影像语法` | 镜头语言的基本元素（景别/构图/透镜） |
| `#视觉设计` | 画面内部的视觉组织（空间/光线/色彩） |
| `#分镜语言` | 分镜标记与板面表达 |
| `#场面调度` | 演员走位与机位配置 |
| `#镜头运动` | 摄影机运动相关 |
| `#连续性规则` | 180度/屏幕方向/视线匹配 |
| `#表演指导` | 角色的表情/身体语言/心理动机 |
| `#声音设计` | 视听关系与声画对位 |
| `#AI工具链` | AI 工具使用/生态 |

## 网文专属

| 标签 | 说明 |
|------|------|
| `#爽点设计` | 爽点类型与机制 |
| `#章节工程` | 章节级结构设计（五步法/密度/付费点） |
| `#开篇部署` | 开篇策略（黄金三章） |
| `#长篇管理` | 长篇连载特有（换地图/卡文/追订/断更） |
| `#平台运营` | 发布/平台/投稿 |

## 两性社交专属

| 标签 | 说明 |
|------|------|
| `#心态建设` | 自我认知与心态调整 |
| `#沟通技法` | 对话/聊天/倾听技能 |
| `#心理认知` | 理解人的心理与行为信号 |
| `#关系推进` | 关系建立与维护 |
| `#防御识别` | 识别与防御操纵 |

## AI工程师专属

| 标签 | 说明 |
|------|------|
| `#AI原理` | AI/ML 底层机制（Transformer/注意力/训练等） |
| `#提示工程` | Prompt/Context/RAG |
| `#Agent工程` | Agent 设计/部署/安全/协作 |
| `#模型训练` | 训练/推理/模型行为/模型选择 |
| `#多模态` | 图像/视频/多模态 |

## 标签使用规则

- 标签从 roadmap 的概念描述中归纳，不凭空分配
- 如果一个概念确实跨多个知识类型，可以 2-3 个标签（如"拆书方法"既属于叙事技法又是学习方法）
- 新概念创建时，对照此表选择标签；表无匹配→向用户提议新增标签
- 标签只增不改名（图谱着色依赖标签名稳定性）

---

# 跨域连接规则

- `connections` 中的 `[[wikilink]]` 必须附带上下文——在概念文件正文或 frontmatter 的 connections 列表中，每个链接对应的概念和当前概念的关系应在 roadmap 或 body 中有说明
- **wikilink 引用已存在概念文件时，必须使用该文件 frontmatter `title` 字段的确切名称**，不允许简写或同义词。如 [[learning/网文创作/concepts/01_场景与价值转换.md|场景与价值转换]] 不能写成 [[场景转换]]——Obsidian 会将其解析为两个不同页面
- 代码块（\`\`\` 围栏内）禁止出现 `[[wikilink]]`，避免影响代码复制运行
- 优先建立跨领域连接：网文 Show Don't Tell ↔ 导演视觉叙事、网文拆书方法 ↔ AI 逆向工程、两性社交沟通技法 ↔ 网文对白写作
- MOC 文件中的跨领域关联段是 connections 的主要来源
- 禁止裸链接列表——如果新发现一个关联但正文中没有解释为什么关联，先在正文中补充一句

---

# AI 工程师特殊性

- `courses/` 已移出 vault 到 `E:/cankaokecheng/`。AI 备课时按 `备课.md` 中的信源速查表直接 Read 对应文件（用 `E:/cankaokecheng/` 绝对路径），不扫描目录
- `research/` 是前沿概念的研究缓存，时效性规则见 `备课.md`
- 备课流程走 `备课.md`（分层审查、研究缓存、自媒体质量检查），不走通用三审
- AI 工程师的学习有两种模式：Phase 1 走 learning-skill 的交互式学习（36 概念），Phase 2 走 `全栈学习方案.md` 的 Stage 实战

---

# Dataview 视图

- `主页.md`——领域总览 + 到期待复习 / 学习中 / 最近复习过。数据源：所有 `*/concepts/*.md` 的 frontmatter
- `{领域} MOC.md`——按 phase 分组的概念表 + 跨领域关联 + lesson 列表
- Dataview 查询中的 `FROM` 路径需随领域目录变化更新（目前覆盖 5 个领域）

---

# 自动化脚本

以下确定性操作由脚本处理，不消耗 LLM token：

| 脚本 | 用途 | 触发时机 |
|------|------|---------|
| `tools/review_scheduler.py` | 扫描全部概念，找到期/快到期的复习 | 每次 `/act` 启动时 |
| `tools/metadata-validator.py` | 校验 concept frontmatter 合规性 | 创建/修改概念后；`/validate` 命令 |
| `tools/concept-status-check.py` | 检查 status↔mastery 逻辑矛盾 | `/review` 前 |
| `tools/moc-sync.py` | 检查 MOC 阶段表计数是否准确 | 新增/删除概念后 |
| `tools/roadmap-advancer.py` | 检测昨日日记是否完成当前任务，自动推进 roadmap | `/act` 启动时 |

**常用命令**：
```bash
python tools/review_scheduler.py --due-only              # 到期的
python tools/metadata-validator.py --json                # 全量校验
python tools/concept-status-check.py --json              # 状态检查
python tools/moc-sync.py --json                          # MOC 计数
python tools/roadmap-advancer.py --file journal/daily/日期.md --json  # 推进检测
```

---

# Schema 演化

本文件由 AI 和用户共同维护：

1. **AI 发现问题**→在对话中提议修改，附理由，用户确认后执行
2. **用户发现问题**→直接告知 AI 修改
3. **每次修改后**→无需额外 log（Obsidian 的 git 历史即 log）
4. **轻微修正**（错别字、格式对齐）→可直接修改
5. **重大规则变更**（改禁区、改工作流、改标签体系）→必须等用户确认
