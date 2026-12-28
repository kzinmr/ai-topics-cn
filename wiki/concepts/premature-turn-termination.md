---
title: "Coding Agent 静默中断 — Premature Turn Termination"
created: 2026-10-17
updated: 2026-10-17
tags: [ai-agents, coding-agent, reliability, failure-mode, v2ex]
aliases: ["premature-turn-termination", "空闲turn", "静默中断", "idle-turn"]
source_lang: zh-CN
---

# Coding Agent 静默中断 — Premature Turn Termination

> **重要度**: 中 — ターンベースAgentアーキテクチャの共性欠陥として、3大ベンダーのCLIエージェント（Codex / Claude Code / Gemini CLI）で同一障害が再現。単一ソース・未検証。

## 概要

2026年10月、V2EXの投稿者が**数万規模のcoding session運用データ**に基づき、coding agentの静默中断（premature turn termination）を報告した。タスク実行途中にモデルが「ツール呼び出しも実質的な最終返信もない空闲 assistant turn」を生成し、会話がエラー・タイムアウト・例外なしに終了する。終了コードは成功、ログは正常に見えるため、オーケストレータはそのまま先へ進み、後段の検証で初めて破綻が判明する。

## 跨ベンダー証拠（2026-10-17、単一ソース・未検証）

| ベンダー | GitHub issue | 報告タイトル |
|---|---|---|
| OpenAI Codex | #36596 | silently stops mid-task, no error |
| Anthropic Claude Code | #56247 | Premature turn termination |
| Google Gemini CLI | #22633 | （同種の中断報告） |

3ベンダーで独立に同一パターンが報告されていること自体が「個々のモデル/供給元のバグではなくアーキテクチャ共性欠陥」という主張の根拠とされる。

## 原因切り分け（投稿者の排他検証）

- **コンテキスト窓超過ではない**: 故障セッションのコンテキスト使用中位数は66%、同一リポジトリの正常セッションには98%の例もある
- **コンテキスト圧縮境界ではない**: 故障分布が圧縮イベント位置と無相関
- **特定ツール依存ではない**: ツール間で均一に分布
- **モデル版数リグレッションではない**: 複数版数でベースライン率1.04%が一定
- **決定論的バグではない**: 同一タスクのbad sessionは58歩中24歩が空闲turn、3回リランで48歩中11歩。入力は同一、挙動は非決定

学術側裏付けとして arXiv 2608.01995 附録Aを引用：健康なセッション（24,556歩）で空闲ステップ率は1.04%、タスク成功率94%。**空闲率が0→11〜36%へ上昇するのはセッション退化の先行兆候**。

## 対策の実効度ランキング（投稿者経験）

| 対策 | 効果 |
|---|---|
| プロンプトで「途中で止めるな」指示 | 無効 |
| max turns を増やすだけ | 無効 |
| 空闲turn検出後の自動再入 | 部分有効（完成率 58%→89%） |
| 空闲率モニタ（ローリング窓15%超でセッション再構築）+ 「ファイル書き込み/結果提出」を外部フックで強制検証 | 有効 |

## 含意

- turn-basedエージェントのプロトコル上「tool callなし＋実質内容なし」は暗黙にターン終了と解釈される設計であり、モデルが長セッションでこの状態に確率的に入る限り再発する。
- 可靠性はモデルの自覚に依存させず、**外部フック＋空闲率メトリクス**で担保する方向が示唆される。これは[[harness-engineering]]の外部化（externalization）論、[[agent-team-swarm]]の産出保存則（子Agent分割の情報回収が2.3倍で頭打ち）と方向を同じくする、マルチAgent運用の「モデル側改善では解決しない制約」一族。

## 出典

| ソース | URL | スコア | ティア |
|---|---|---|---|
| V2EX — 静默中断報告（2026-10-17収集、スコア0・研究系投稿） | https://www.v2ex.com/ | 0 | T1（一次報告・単一ソース） |

生記事: `raw/articles/v2ex.com--premature-turn-termination--4f922567.md`

## 関連ページ

- [[agent-team-swarm]] — マルチAgentの産出保存則・C2C KV-Cacheの5デッドロック
- [[harness-engineering]] — 外部フックによる可靠性担保の思想
- [[china-coding-agents]] — Codex / Claude Code / Gemini CLI の中国市場利用実態
- [[ai-coding-reality]] — Agent自律開発の実態と限界
