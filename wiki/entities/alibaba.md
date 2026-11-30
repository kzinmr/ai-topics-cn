---
title: "阿里巴巴（Alibaba）— 中国AI大手企業"
created: 2026-06-10
updated: 2026-11-30
tags: [company, ai, cloud, llm, china, e-commerce]
aliases: ["Alibaba", "阿里巴巴", "Alibaba Group", "阿里"]
source_lang: zh-CN
---

# 阿里巴巴（Alibaba）— 中国AI大手企業

> **重要度**: 高 — 中国最大のクラウド・EC企業。LLM（通義千問/Qwen）、OCR（LiteParse）、Agent基盤（SpokenWOZ）などAI事業を幅広く展開。

## 概要

阿里巴巴集団（Alibaba Group）は、中国最大の電子商取引・クラウドインフラ企業。AI分野では**通義千問（Qwen）**シリーズの大規模言語モデル、**达摩院（DAMO Academy）**の研究開発、**阿里云（Alibaba Cloud）**のAIインフラで知られる。

2026年6月時点では、OCR技術のLiteParseによるスキャンPDFのRAG検索実現、达摩院のSpokenWOZ（Dialogue Agents基盤）の公開など、実用AI技術の開発を加速させている。

## 主要AIプロダクト

| プロダクト | 概要 |
|-----------|------|
| **通義千問（Qwen）** | 自社開発の大規模言語モデルシリーズ |
| **阿里云 OCR LiteParse** | スキャン済みPDFをRAG検索可能にするOCR技術（2026-06発表） |
| **SpokenWOZ** | 达摩院（DAMO Academy）開発のDialogue Agents基盤 |
| **灵骏真武 M890 超节点** | 自社AIインフラ。2026-11-30 に星辰大模型 Xing4.1-Preview の Day0 適配を発表（下記） |

## 技術スタック

### OCR / RAG（LiteParse）

2026年6月、阿里云は**LiteParse**というOCR技術を発表。スキャン済みPDFをテキスト化し、RAG（Retrieval-Augmented Generation）検索を可能にする。これにより、従来検索対象外だった紙文書のデジタル化・AI検索が実現した。

### Dialogue Agents（SpokenWOZ）

达摩院が推進するSpokenWOZプロジェクトは、大規模言語モデルを対話エージェントに応用する際のコア課題——**短期記憶（会話状態追跡）**のボトルネック——に焦点を当てた研究基盤である。

### 灵骏真武 M890 超节点の Day0 適配（2026-11-30）

阿里云大数据AI技术（公式アカウント）によると、自社AIインフラ **灵骏真武 M890 超节点** が星辰大模型 **Xing4.1-Preview** のモデル権重適配を第一時間（Day0）で完了。権重ロード・演算子性能・並列戦略・スケーラブルなオンラインサービスを含む全栈加速・調優を実現したとされる。国産ハードウェアと新モデルの Day0 適配はエコシステム上の持久事実だが、出典は阿里云側の単一プロモーション記事で、第三方による性能検証は未了（単一ソース）。

> **出典**: 掘金 [post/7713793847490854938](https://juejin.cn/post/7713793847490854938)（阿里云大数据AI技术、収集 2026-11-30）[T2・単一ソース・ベンチ未検証]

## 競合比較

| 企業 | 路線 | 特徴 |
|------|------|------|
| 百度（Baidu） | 文心一言 | 検索エンジン統合 |
| 腾讯（Tencent） | 混元（Hunyuan） | 社交・ゲーム統合 |
| 字节跳动（ByteDance） | 豆包（Doubao） | コンテンツ・推薦アルゴリズム |
| 智谱AI（Zhipu AI） | GLM | 学術発のLLMスタートアップ |

## 関連

- [[qwen]] — 通義千問、AlibabaのLLMシリーズ
- [[spokenwoz]] — 达摩院のDialogue Agents基盤
- [[damo-alibaba]] — 阿里巴巴达摩院
- [[doubao]] — 競合：字节跳动のAIプロダクト
- [[baidu-ernie]] — 競合：百度の文心一言

## 出典

- [36kr: 阿里云 OCR LiteParse：让扫描件 PDF 也能被 RAG 检索到](https://36kr.com/p/3845961840835202) — 2026-06-10
- [WeChat: 大模型剑指AIAgents,达摩院推出Dialogue Agents新基SpokenWOZ](https://weixin.sogou.com/link?url=...) — PaperWeekly
