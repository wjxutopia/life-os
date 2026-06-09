> 框架 v0.1 · [[wiki/index|Wiki 索引]] · [[wiki/log|操作日志]] · [GitHub](https://github.com/wjxutopia/zhishiku)

---

## 📚 Wiki 最近更新

```dataview
TABLE WITHOUT ID
  file.link AS "页面", type AS "类型", summary AS "摘要", updated AS "更新"
FROM "wiki" AND -"wiki/index" AND -"wiki/log"
WHERE type != null
SORT updated DESC
LIMIT 8
```

> [[wiki/index|→ 全部 Wiki 页面]]

---

## ✍️ 最近笔记

```dataview
TABLE WITHOUT ID
  file.link AS "笔记", type AS "类型", status AS "状态"
FROM "notes"
WHERE type != null
SORT file.mtime DESC
LIMIT 8
```

> [[notes/permanent|→ 永久笔记]] · [[notes/literature|→ 文献笔记]] · [[notes/fleeting|→ 闪念笔记]]

---

## 🎮 Life OS

> [[../dashboard/行动台|⚔️ 行动台]] · [[../dashboard/属性面板|📊 属性]] · [[../dashboard/复盘面板|📋 复盘]] · [[../dashboard/人生游戏|🛡️ 人生游戏]]

---

## 📊 统计

| | 数量 |
|------|------|
| 📄 Wiki 页面 | `$=dv.pages('"wiki"').where(p => p.file.name != "index" && p.file.name != "log").length` |
| ✍️ 笔记 | `$=dv.pages('"notes"').length` |
| 📅 日记 | `$=dv.pages('"journal/daily"').length` |
| 📥 源文件 | `$=dv.pages('"raw"').length` |

<details><summary>🔧 依赖插件</summary>

| 插件 | 类型 | 作用 |
|------|------|------|
| Dataview | 社区 | 动态列表 + 内联统计 |
| Templater | 社区 | 日记模板变量 |
| Daily Notes | 核心 | 日记自动生成 |
| Templates | 核心 | 模板加载 |
| Calendar | 社区 | 日历面板 |
| Periodic Notes | 社区 | 周/月/年记 |
| Homepage | 社区 | 启动打开 home.md |

</details>
