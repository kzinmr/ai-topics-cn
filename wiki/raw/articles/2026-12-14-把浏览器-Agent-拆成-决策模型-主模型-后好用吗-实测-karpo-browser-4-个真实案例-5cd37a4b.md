---
title: "把浏览器 Agent 拆成“决策模型 + 主模型”后好用吗？实测 karpo-browser 4 个真实案例"
source: v2ex
url: "https://www.v2ex.com/t/1264695"
author: "03danielwen"
date: 2026-12-14
score: 0
tags: ["Transformer", "Coding Agent", "coding agent", "Gemini", "Prompt", "ai", "AI", "大模型", "Claude"]
---

# 把浏览器 Agent 拆成“决策模型 + 主模型”后好用吗？实测 karpo-browser 4 个真实案例

现在很多 Browser Agent 用起来又慢又烧钱，本质上是每点一下按钮都要让大模型读一遍 DOM/截图再吐一段思考过程
karpo 的思路是把一个浏览器任务分成两个系统：


system1:接入决策模型（比如 jev 或者 karpo decision），让决策模型快速且便宜的在浏览器里完成点击操作


system2:用通用大模型（可以把它接入到你的 coding agent 里，让这些模型当作大脑，主模型只负责拆目标）


先没着急在本地拉他们发布的决策模型的权重，先直接把它的 System 1 指向 OpenRouter 上的 jev-1.14，主模型统一用 Gemini 4 Neon，测试效果如下：
案例一：Hugging Face 多条件筛选 + 跨 3 页抓数据（同模型 A/B 对比）
（两边 Prompt 完全一致，禁止自己拼 URL 参数，必须纯靠页面控件点）：

打开 https://huggingface.co/models ；
依次筛选 Task = Text Generation、Library = Transformers、License = apache-2.0；
按 Most likes 排序；
再逐一点开前 3 个模型详情页，抓取完整 Repo 名、Likes、近 30 天下载量、参数量和所属组织





对比项
karpo-browser（jev-1.14）
常规浏览器 Agent（同模型）




端到端总耗时
93 秒
222 秒


3 筛选 + 排序阶段
1 次调用（7 步，11 秒）
5 次工具调用（超 2 分钟）


主模型交互轮次
8 轮
10 轮


主模型新增 Input Token
21,137
103,458（含缓存重读 609,836）


主模型 Output Token

…(内容已截断)

## 涉及话题
- Transformer
- Coding Agent
- coding agent
- Gemini
- Prompt
- ai
- AI
- 大模型
- Claude

[原文链接](https://www.v2ex.com/t/1264695)
