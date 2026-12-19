# 📚 中国AI Wiki 夜間レポート — 2026-12-18

## 🆕 新規ページ
なし（trending-topics 判定: 新規ページ推奨なし、steady state 継続）

## 🔄 更新ページ
前日（12/17）の active-crawl 更新が最新のコンテンツ変更。12/18 の wiki コミットは log.md のみ（trending-topics 日次記録）。

• **[[deepseek]]** — 続報セクション追記（2026-12-17 active-crawl）: **DeepSeek-V4.1-Flash-1214** が 12/14 に网页端/App/API へシームレス切り替えで公開された観測。見出し主張は **昇騰（Ascend）混訓**（国産チップ混合訓練）と**訓練耗时半減**、ただし「差距也确实存在」＝ NVIDIA 環境比の性能差も明示。同時に「五項基準全涨」公式ベンチに対し **框架加成・复测状态・子集口径** の3点確認を要求する复测設計記事（星核0penstarry）も登場 — リリース主張と検証側記事が同時期に出る現行パターン（§31 Vision-Exp 時と同型）。単一ソース・プレビューのみ・未検証。中转站（中转 API）の即日上架と dsh Go クライアント等の Harness クライアント横展開も記録。
  元記事: [3 分钟看懂 DeepSeek 1214](https://juejin.cn/post/7719089686044246050)（Juejin・蝎子莱莱爱打怪）

• **[[vibe-coding-china]]** — 恒久参考として新観察1件追記: pureide（V2EX t/1265226、12/16）が Claude Code の高頻度エージェント循環（毎ターンの履歴前缀再送）と Prompt Cache 読み書き差額（cache_read 0.1x / cache_creation 1時間窓 2x・5分窓 1.25x）を公式 Opus 料率で分解し、「标称 3 折甚至 0.5 折」の中転站が大項目で逆に高くなる構造を算術的に説明。400K 自動圧縮窓・1M 手動窓での単輪前缀 60〜70 万トークン実測も示す。単一ユーザー課金ログ分析・未検証だが「中転コスト神話」への反論として価値あり。11/23 からの長期定着期は継続、新概念なし。
  元記事: [算了一笔 Claude Code 缓存账](https://www.v2ex.com/t/1265226)（V2EX・pureide）

## 📊 トレンドランキング
trending-topics（12-15〜12-18 ウィンドウ）: **ゼロボリューム 69日目**（steady state、据え置き監視）。
- 内訳: v2ex 84 / juejin 78 / 36kr 0 / zhihu 0 / **wechat 30**（安定）
- 前日比: juejin 71→78（+7）、v2ex 84 横ばい、wechat 30 横ばい、36kr/zhihu ゼロ継続
- source_count≥3 の上位20件（AI Agent / Claude / OpenAI / GPT / DeepSeek / Gemini / Vibe Coding / MCP / Cursor / RAG / Kimi / Anthropic / 豆包 / Qwen / 混元 / AI安全 / RLHF / Function Calling / Llama / 多模态 他）はすべて既存ページが直接または間接カバー済み。新規 YAML 提案なし。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持。

## 📰 当日ダイジェストの注目（未 triage 分）
daily-digest-2026-12-17（30件）から、次 triage での処理候補:
- **OpenAI「Skydive」新規リリース解説**（Juejin・蝎子莱莱爱打怪）— OpenAI 系新概念。既存 openai ページへの追記候補として要ウォッチ
- **梁汝波（ByteDance）「坚定投入AI」発言**（Juejin・火山引擎）— doubao-bytedance ページ続報候補
- **GPT-6.3 継続モード実測**（Juejin・小酒星小杜）— GPT-6.3 実務観察の蓄積
- MoT（Mixture-of-Transformers）解析の π0.5 復刻シリーズ連載中（Juejin・罗西的思考）— 概念ページ化はまだ時期尚早

## 🔮 次回注目候補
- **DeepSeek-V4.1-Flash-1214 の复测結果**: 框架加成/子集口径の3点検証記事が后续出るか（§31 Vision-Exp パターン踏襲なら 1〜2 週以内に検証側本命が来る）
- **昇騰混訓の一次確認**: 公式仕様表本文の受領と、NVIDIA 比性能差の定量化。华为昇騰950 適配ライン（V4 本流）との関係整理
- **OpenAI Skydive**: 複数ソース化すれば openai エンティティへ正式収録
- **36kr / zhihu ゼロボリューム**: 復旧兆しなし（wechat 30 のみ稼働）。ソース健全性は据え置き監視継続

---
_レポート期間: 前日（2026-12-17 triage/active-crawl）の更新 + 2026-12-18 trending | 総wikiページ数: 200（entities 67 / concepts 131 / comparisons 2）+ index_
