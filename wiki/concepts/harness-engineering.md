---
title: "Harness Engineering — LLM Agentの外化（Externalization）パターン"
created: 2026-04-18
updated: 2026-12-08
tags: [ai-agents, coding-agents, framework, llm, mcp]
aliases: ["エージェントハーネス", "LLM外化パターン", "Externalization in LLM Agents"]
source_lang: zh-CN
---

# Harness Engineering — LLM Agentの外化（Externalization）パターン

LLM Agent開発における**Harness（ハーネス）**パターン。モデル内部の能力を外部環境に「外化（Externalization）」することで、複雑なタスクを単純なタスクに変換する設計思想。

> **Humans steer. Agents execute.**（人類が舵取り。エージェントが実行。）— OpenAI Harness Engineering Blog

## 概要

2026年4月、arXiv論文「[Externalization in LLM Agents](https://arxiv.org/abs/2604.08224)」（54ページ）が発表された。認知科学のドナルド・ノーマン（Donald Norman）の「認知制品（Cognitive Artifacts）」理論をLLM Agentの設計に応用し、Memory・Skills・Protocols・Harnessといった各エンジニアリングトレンドを統一フレームワークで説明する。

同時にOpenAIが「Harness Engineering: leveraging Codex in an agent-first world」と題したブログ記事を公開。3人のエンジニアがCodexエージェントのみで、手書きコード0行・100万行超のプロダクトを5ヶ月で構築した実例を報告した。

> **TLDR: 外部ツールはモデルを強くするのではなく、難しいタスクを簡単なタスクに変える。** — [fennu2333/V2EX](https://www.v2ex.com/t/1206029)

## 認知制品理論の応用

ノーマンの洞察：外部ツールは能力を向上させるのではなく、**タスクの性質を変える**。

- **例: 買い物リスト** — 記憶力を高めるのではなく、「思い出す（recall）」タスクを「見る（recognition）」タスクに変換。認識は recall より格段に簡単。
- **LLM Agentへの応用** — Tool Use / Function Calling / MCP は、モデルに新しい能力を与えるのではなく、推論タスクを環境との相互作用タスクに変換する。

## Harnessの核心

Harness（ハーネス）はAgentの**実行フレームワーク**で、以下の責務を持つ：

1. **タスク分解** — 複雑な目標を小さなステップに分割
2. **Tool呼び出しの管理** — MCP・Function Callingなどの外部ツール呼び出しをオーケストレーション
3. **状態の外部化** — Agentの内部状態を外部環境（ファイルシステム、データベース、API）に保存
4. **エラー回復** — 失敗時のリトライ・フォールバック戦略
5. **フィードバックループ** — Tool実行結果を次の推論ステップに反映

## OpenAIによるHarness Engineering実践（2026-04）

OpenAIの内部チームは3人のエンジニアで、以下の制約の下でプロダクトを構築した：

- **0 lines of manually-written code** — アプリケーションロジック、テスト、CI設定、ドキュメント、監視、内部ツールすべてをCodexが記述
- **5ヶ月で約100万行** のコードを生成。1,500件のPRを3人のエンジニアで処理（1人あたり1日3.5PR）。チームが7人に拡大後もスループットは**増加**
- **「no manually-written code」** をコア哲学として堅持

### エンジニアの役割の再定義

人間のエンジニアはコードを書かなくなり、代わりに以下の作業に集中：

- **環境設計** — エージェントが有用な作業を行うためのスキャフォールディング構築
- **意図の仕様化** — 高レベルの目標を小さな構成要素に分解
- **フィードバックループの構築** — エージェントの出力を検証・是正する仕組み
- **エージェント間レビュー** — Codexが自身のPRをローカルでレビューし、追加のエージェントレビューを経て完了（Ralph Wiggum Loop）

### コンテキスト管理の教訓

1. **リポジトリをシステムの記録として扱う** — 巨大なインストラクションファイルではなく、構造化されたdocs/ディレクトリをソース・オブ・トゥルースに
2. **AGENTS.mdは目次として機能** — 約100行の短いファイルで、詳細は別ドキュメントを参照
3. **プログレッシブ・ディスクロージャー** — エージェントは小さい安定したエントリーポイントから始め、次を見る場所を教えられる
4. **ドキュメントのガーデニング** — 定期的に古いドキュメントをスキャンし、修正PRを自動作成

### アーキテクチャの強制

- 各ビジネスドメインを固定レイヤーに分割（Types → Config → Repo → Service → Runtime → UI）
- カスタムリンターで依存関係の方向を機械的に検証
- 「境界は中央で強制、実装はローカルで自由」— 大規模エンジニアリング組織のリーダーシップと同様

### 自動化レベルの向上

Codexは単一プロンプトで以下をエンドツーエンド実行可能に：

1. コードベースの現状検証
2. バグの再現とビデオ記録
3. 修正の実装
4. 修正の検証とビデオ記録
5. PRの作成
6. エージェント・人間の両方からのフィードバック対応
7. ビルド失敗の検出と修正
8. 判断が必要な場合のみ人間にエスカレーション
9. マージ

### エントロピーとガベージコレクション

- エージェントは既存パターン（最適でないものも含む）を複製するため、時間とともにドリフトが発生
- 「ゴールデンプリンシプル」をリポジトリに直接エンコード
- バックグラウンドのCodexタスクが定期的に変更を検出し、リファクタリングPRを自動作成
- 「技術的負債は高利貸し — 小額を継続的に返済するのが常に良い」

## 代表的なHarness実装

| プロジェクト | 説明 | ソース |
|---|---|---|
| **Chorus** | coding agent用Harness。外部化論文の著者が開発 | [chorus-ai.dev](https://chorus-ai.dev/zh/blog/externalization-in-llm-agents/) |
| **Claude Code** | Anthropicのコーディングエージェント。ファイルシステム・シェル・gitをHarnessとして統合 | [[claude-code]] |
| **OpenClaw** | MCPプロトコルをベースとしたオープンソースAgent Harness | [[openclaw]] |
| **OpenAI Codex (internal)** | 0行の手書きコードで100万行超のプロダクトを構築 | [OpenAI Blog](https://openai.com/index/harness-engineering/) |
| **MiniMax MaxClaw/MaxHermes** | OpenClaw/HermesベースのクラウドAIアシスタント。Alibaba ACK/ACSで運用 | [[minimax]] |

## Harnessと既存概念の関係

```
Harness Engineering
├── Memory（記憶の外部化） → Vector DB [[vector-db]]
├── Skills（能力のモジュール化） → Agent Skills [[agent-skills]]
├── Protocols（通信規約） → MCP [[mcp]]
└── Tool Use（関数呼び出し） → Function Calling [[function-calling]]
```

Harnessは個別の技術を**統合する実行フレームワーク**。Agent Harness論文は、これらがバラバラに見えたトレンドを「外化」という単一原理で説明する。

## HarnessとRuntimeの用語整理（2026年8月）

掘金（Cosolar）が「**一文弄懂 Agent Harness 与 Agent Runtime 的区别**」を公開。2026年上半期のAI Agent分野における「**術語漂移**（terminology drift）」——同一コミュニティが同一の対象（「Agentの外側に被せるエンジニアリング層」）をHarness/Runtimeと呼び分けて混同していた問題——を整理する解説記事。

- 2026年時点で両語は混在使用されており、境界定義が確立していない状態自体が論点
- 「造詞炒作」批判（V2EX）に対し、用語の功能的分解を試みる記事群が現れたことは、概念が投資・実装段階から**標準化・教科書化段階**に入った兆候

> **出典**: 掘金（Cosolar）— [一文弄懂 Agent Harness 与 Agent Runtime 的区别](https://juejin.cn/post/7679753075939524623) [T2]、収集: 2026-08-31

## 中国語圏での議論動向

- V2EXで高い関心（スコア463+）。Harnessは「造詞炒作」という批判もあるが、実装パターンとしての価値は認知されている
- 李開復（創新工場）、陸奇（奇绩創壇）がHarness関連プロジェクトに投資 reportedly
- 36kr報道によれば「小氷（Xiaoice）元チーム」がHarnessベースの「小蘭島」プロジェクトを発表予定
- **MiniMax**: MaxClaw・MaxHermesをAlibaba ACK/ACS上にデプロイし、エージェントのクラウド実行基盤を構築（2026年4月）
- **DeepSeek Harness周辺エコシステムの成熟（2026-09-05/06）**: 掘金で「DeepSeek Harness源码解读」シリーズ（Provider-Consumer/会話ログ=唯一真相源/ファイル・命令・審批・沙箱の協働など、8+回に及ぶ内部実装解説）が連続公開され、「值得安装的15款插件」プラグイン紹介や「从Demo到生产：Agent Harness如何把AI真正'接'进项目」（LangChain/LangGraph実務でのDemo→本番移行の観点）も登場。概念論争から**ソースコード級の解説とプラグイン文化**へ移行した兆候
- **沙箱隔離が解説シリーズの章として定着（2026-09-08）**: 掘金で「AI Agent 的安全围栏：DeepSeek Harness 沙箱隔离策略全解析」（第13章・進程隔離戦略とプラットフォーム実装、本文プレビューのみ）が公開。ソースコード級解説シリーズが**セキュリティ境界（沙箱・隔離）章に到達**したことは、Harness議論が機能実装から運用安全へ拡張している兆候。ただし同一日の「值得安装的15款插件」は2026-08-19の記事再収集（スコア51だが日付旧）であり、プラグインエコシステム自体の新情報はない（参考情報・単一ソース）
- **検索バックエンド実測: LSP vs grep（2026-09-19）**: V2EX t/1243146 の個人実測（3モデル×複数 Python/TS リポジトリ、score 1）が「Coding Agent に LSP 语义検索を繋ぐのは grep より必ずしも良くない」を定量報告。要点は4つ: (1) 単純なコード定位ではモデルは LSP をほぼ選ばない（自発選択率 0〜6%）が、強制すると成功率が 100%→89% に低下、(2) 全呼び出し元検索では自発選択率 45〜57% で grep 精确率 0.76→1.00、ただし召回率は双方 0.66 前後で LSP は助けにならない、(3) 同名テキストの多いリポジトリほど LSP の利点が顕在化（hono で grep 精确率 0.51→LSP で F1 +0.246・token 12% 削減、クリーンな remeda では token 16% 増）、(4) **最大の改善は検索後端ではなく返却フォーマット変更** — LSP がファイルパスと行号だけ返していたのをソース本体付きに変えたことで多ファイルリネムの pass@1 が 0.67→0.83、冗長ファイル読み出しが 15.2→3.2 回（純 grep の 4.3 回以下）に減少。本ページの「外部ツールは能力を上げるのでなくタスクの性質を変える」（認知制品理論）の実測側裏付けであり、特に (4) は**ハーネス側の返却設計がモデル選択の良し悪しより効く**ことを示す初期事例。単一ソース・個人実測のため未検証。
- **解説シリーズの細部深化（2026-09-10、参考情報）**: 掘金で同日、「万物皆插件——Cordis 核心设计深度解读」（シリーズ第02章・dsh の Plugin/Context/Service/Event/Effect の5機構）と「Agent 编排 Agent：子代理与工作流系统」（第14章・親エージェントによる子エージェントオーケストレーション）が公開。前者は章番号が第02章へ戻るなど単発記事ではなく継続シリーズであることが確認でき、後者は09-08の沙箱章に続く**マルチエージェント編排**テーマで、シリーズが機能実装→運用安全→オーケストレーションと対象を広げている。いずれも低スコア（0）のプレビューのみで新事実の裏付けはない。併走する「从『跑完即销毁』到『用完再销毁』：云沙箱的一次进化」（score 0）はクラウド沙箱のライフサイクル（実行毎破棄→使い切り後の破棄）を論じるが本文がプレビューのみ・製品名特定できず、参考情報のみ。
- **Claude Code から Pi への移行論（2026-09-22）**: 掘金の大手アカウント JavaGuide（初出 2026-09-20、score 8）が「为什么越来越多人放弃 Claude Code 转而用 Pi？」を公開。Pi は Claude Code 系のハーネスで、さらにその fork で DeepSeek 接続向かとされる OMP も存在するという。スレッドは「Pi の harness は Claude Code と比べて軽量/操作性で利す」という体感中心（本文は冒頭のみ受領、本体未受領）。09-07 以降の Skills 棚卸し論（→ [[agent-skills]]）とは別水位の**ハーネス自体の選択への移動**と読めるが、単一ソース・本文未受領のため未検証（参考情報）。
- **ハーネス対比研究の体系化（2026-12-07、参考情報）**: 掘金（Cosolar、12-04、score 6）が「Agent Harness 架构演进与核心设计原则：基于 Pi、OpenCode、Hermes、OpenClaw の对比研究」を公開。Pi / OpenCode / Hermes / OpenClaw の4実装をアーキテクチャ進化・設計原則の観点で並べる対比研究で、LLM の無状態性を出発点に Harness の役割を再定式化する構成。著者 Cosolar は 08-31 の「Harness と Runtime の用語整理」の執筆者であり、用語整理→実装対比へ対象を進めた継続シリーズと読める。本文はプレビューのみで設計原則の細部は未受領のため、新規の永続的事実は記録せず（参考情報・単一ソース）。同日収集の「一个自己开发的 Agent Harness 总览篇」（a6fe2db2、12-04）も同テーマの個人実装解説で参照のみ。

## CLI vs MCP vs GUI の関係

Harness Engineeringの文脈において、CLI・MCP・GUIの役割分担が明確化しつつある（詳細 → [[cli-agent-patterns]]）:

- **CLI** = エージェントの**実行層**。システム能力を構造化・パラメータ化・呼び出し可能なインターフェースとして暴露
- **MCP** = エージェントの**接入層**。ツールを統一プロトコルでシステムに接続
- **GUI** = **人間の理解・確認層**。情報量が大きいが、エージェントには不向き
- **Skills** = エージェントの**計画層**。SOP/ワークフローをタスク実行パスに組織化

## 関連ページ

- [[ai-agent]] — AI智能体（Agent）全般
- [[mcp]] — Model Context Protocol（Harnessの通信基盤）
- [[agent-skills]] — エージェントのモジュール化スキル
- [[claude-code]] — Harness実装の代表例
- [[openclaw]] — オープンソースHarness実装
- [[minimax]] — MiniMaxのHarness実装（MaxClaw/MaxHermes）
- [[cli-agent-patterns]] — CLI vs MCP vs GUI のエージェントインタラクションパターン

## 続報（2026-12-08）: Coding Agent 向け /rewind チェックポイント実装の工学的復盤（参考情報・プレビューのみ）

- 掘金「给 Coding Agent 加一颗「后悔药」：/rewind 检查点与两阶段回滚复盘」（echoVic、本文日付 2026-12-07、score 0、プレビューのみ）: Agent が未コミットファイルを壊した際に git では復旧できない問題への **/rewind 機能実装の完全な工程復盤**。要点は (1) **ターン実行前のファイル状態をプリイメージ（pre-image）として保存**、(2) 保存基盤は **JSONL + Blob ストレージ**、(3) **6 種のフォールバック出口**、(4) **two-phase rollback（2 段階ロールバック）**。Rust 製 Coding Agent での実装とされる。
- 位置づけ（推論）: 2026-11-06 に同ページへ記録した「Undo/Rollback tool layer」議論の実装側続報で、チェックポイント保存形式（JSONL+Blob）と 2 段階コミットという**具体的な設計選択**が初めて Chinese 開発者側から提示された事例。本文プレビュー止まりのため数値・API 詳細は未検証。

> 出典: 掘金 [post/7716453038513291290](https://juejin.cn/post/7716453038513291290)（echoVic、収集 2026-12-08）[T1・単一ソース・プレビューのみ・未検証]

## 出典

- [V2EX: 啃了那篇54页的Agent Harness综述, 给大伙讲个省流版](https://www.v2ex.com/t/1206029) — fennu2333 (2026-04-15)
- [arXiv: Externalization in LLM Agents (2604.08224)](https://arxiv.org/abs/2604.08224) — Harness Engineering 論文
- [Chorus AI Blog: Externalization in LLM Agents](https://chorus-ai.dev/zh/blog/externalization-in-llm-agents/) — 詳細解説
- [36kr: 最新风口Harness，李开复、陆奇已重金入场](https://36kr.com/p/3768661067) — 中国投資動向 (2026-04-16)
- [OpenAI: Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) — OpenAI公式ブログ (2026-04)
- [ChinAI #355: An Alliance for AI's "Harness Era" — MiniMax + Alibaba Cloud](https://substack.com/home/post/p-194618013) — Jeff Ding (2026-04-18)
- [机器之心: MiniMax + 阿里云 — AI Agent基础设施重构](https://mp.weixin.qq.com) — 深度技術解析 (2026-04)
- [叶小钗: CLI vs MCP vs GUI — AI時代のコマンドラインの復権](https://substack.com) — 開発者考察記事 (2026-04)
- [机器之心: 被OpenAI带火的Agent如何解放人力?清华NLP实验室发布流程自动化新范式](wechat-media/2026-04-20-被OpenAI带火的Agent如何解放人力-清华NLP实验室发布流程自动化新范式-8df67f31.md) — 清华NLPワークフロー自動化新范式 (2026-04-20)
