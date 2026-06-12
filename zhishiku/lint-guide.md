# Lint 流程指南

> 被 [[CLAUDE.md]] 引用。用户说"Lint"/"检查"时，LLM 读取本文件执行。

---

## 三级粒度

### 快速 Lint（默认）

只扫描上次 Lint 以来新增或修改的 wiki 页面（通过 `updated` 字段判定）。首次运行或无法确定上次 Lint 时间时，降级为全量 Lint，并主动提示用户"首次运行，将扫描全部 X 个页面"。

### 按方向 Lint

用户指定："Lint concepts/" → 只扫描 `wiki/concepts/` 目录。

### 全量 Lint

用户明确要求时才做。LLM 应主动提醒"全量 Lint 将扫描 X 个页面，预计耗时较长"。

---

## 检查维度

| 维度 | 检查内容 | 自动化 | 发现时操作 |
|------|---------|--------|-----------|
| 矛盾 | 两页对同一事实有不同描述？概念定义不一致？ | ❌ LLM | 标注 `> ⚠️ 矛盾标记`，说明分歧点 |
| 潜在共振 | 两个互相链接的 concept 页面共享 ≥3 个关键词/原理？ | ⚠️ 半自动 | 标注 `> 💡 潜在共振`。深度 Lint 启用 |
| 缺失概念 | 频繁引用的概念缺专属页面？ | ❌ LLM | 列出建议创建的页面清单 |
| **以下维度由 `vault-scan.py` 预筛，Lint 只读报告** ||||
| 断链 | wikilink 指向不存在的页面 | ✅ `--scanner broken-links` | 脚本修或去 `[[]]` 保留文字 |
| 过时 | `updated` 超过 90 天 | ✅ `--scanner stale` | 报告列出，Lint 确认是否需更新 |
| 孤儿 | 无任何入链的 wiki 页面 | ✅ `--scanner orphan` | 报告列出，Lint 建议链接或合并 |
| 无源 | `sources` 为空或缺失 | ✅ `--scanner sourceless` | 报告列出，Lint 确认后标记 `> ❓ 待溯源` |
| 置信度膨胀 | confidence:low 被 ≥3 个 medium+ 引用 | ✅ `--scanner confidence-inflation` | 报告列出，Lint 建议提置信度或降引用 |
| **快捷方式**：以上 4 个自动化维度用 `python tools/vault-scan.py --scanner lint` 一次跑完 ||||
| **以下为独立 Lint 辅助工具** ||||
| 术语注册表 | glossary 引用断链 / 概念未注册 | ✅ `tools/glossary-drift.py` | 报告列出，Lint 补充注册 |
| 索引同步 | index.md 与 wiki 文件不一致 | ✅ `tools/index-sync.py` | 报告列出，Lint 补录或删除 |
| Ingest 去重 | raw 源是否已摄入 | ✅ `tools/ingest-dedup.py --raw "..."` | Ingest 前跑，避免重复摄入 |

**Lint 启动前完整预检**：
```bash
python tools/vault-scan.py --scanner lint     # 过时/孤儿/无源/置信度膨胀
python tools/glossary-drift.py                # 术语注册表
python tools/index-sync.py                    # 索引同步
```

---

## 汇报

按严重程度排序（必须修 → 建议修），列出所有发现。按 [[CLAUDE.md#wiki/log.md]] 格式追加日志。

汇报后，对可由 LLM 直接修复的问题（如补充语法格式、更新 index 遗漏项、补充缺失的术语注册表条目），提议修复方案供用户确认。对需用户决定的问题（如矛盾、孤儿合/删、跨区域矛盾），仅列出选项。
