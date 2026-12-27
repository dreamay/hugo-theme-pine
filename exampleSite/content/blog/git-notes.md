---
title: "Git 日常开发笔记"
slug: "git-notes"
date: 2025-01-10T09:00:00+08:00
categories: ["开发笔记"]
tags: ["Git", "工具"]
---

使用 Git 记录变更，便于回滚与协作。

## 查看状态

```bash
git status
git log --oneline
```

未提交的修改不会自动进入历史。先审查差异，再提交。

## 一个 Python 示例

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Pine"))
```

> 先验证，后发布。代码示例仅用于演示主题排版。
