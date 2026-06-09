---
title: "Obsidian 日记系统搭建"
type: source
created: 2026-06-07
updated: 2026-06-07
sources:
    raw: "[[raw/videos/2026-06-07-我的Obsidian日记系统（终极教程）.md]]"
confidence: high
summary: "B 站博主枸杞加水的 Obsidian 日记系统详细搭建教程，含模板、插件配置、热力图全流程"
tags:
  - Obsidian
  - 日记
  - 效率
---

## 日记系统组件

### 时间维度
- **Daily notes**：每日日记，核心时间锚点
- **Periodic notes**：周记、月记、季记、年记——上下层级循环，提供时间视角的回顾

### 日记模板结构

| 区块 | 内容 |
|------|------|
| 周期导航 | 年→月→周，上一天/下一天跳转 |
| 自由书写 | 当天任何想法、启发、感受 |
| 任务区 | checkbox 每日任务 |
| 习惯打卡 | 冥想、阅读、运动等，checkbox 形式 |
| On this day | Dataview 自动列出当日创建的所有笔记（含往年同日） |
| 死亡倒计时 | 基于出生日期计算，提醒珍惜时间 |

### 日历视图
用 Basis 数据库统一管理所有时间相关笔记（daily/meetings/fleeting/work log），支持高光标记（highlight 字段）和按文件夹筛选。

### 习惯热力图
用 Dataview 代码块追踪特定习惯的打卡记录，渲染为热力图，视觉化坚持情况。

## 技术栈

| 工具 | 作用 |
|------|------|
| Daily Notes 核心插件 | 生成每日日记 |
| Templater | 模板变量填充（{{date}}、{{yesterday}} 等） |
| Periodic Notes 社区插件 | 生成周/月/季/年记 |
| Calendar 社区插件 | 日历面板快速导航 |
| Dataview | 动态查询（On this day、热力图、Basis 数据库） |
| CSS Snippets | 每日换色、属性栏美化 |

## 注意
CSS 美化和死亡倒计时属于个人偏好，核心价值在周期导航 + 习惯追踪 + 自由书写的基础结构。
