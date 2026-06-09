---
date: "{{date}}"
type: daily
highlight: 
tags:
  - journal
---

## 📅 {{date:YYYY}} 年 | [[{{date:YYYY}}-M{{date:MM}}|{{date:MM}}月]] | [[{{date:YYYY}}-W{{date:ww}}|第{{date:ww}}周]]

← [[{{yesterday}}|昨天]] | [[{{tomorrow}}|明天]] →

## 📋 任务

- [ ] 

## ✅ 习惯

- [ ] 冥想
- [ ] 阅读
- [ ] 运动

## ✍️ 自由书写



## 🔗 今日创建

```dataview
LIST
FROM ""
WHERE file.cday.month = {{date:MM}} AND file.cday.day = {{date:DD}}
SORT file.cday DESC
```
