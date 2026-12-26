---
title: "中国AI全景 — BAT + ByteDance + スタートアップのエコシステムマップ"
created: 2026-04-19
updated: 2026-12-03
tags: [ecosystem, market, china, bat, bytedance, overview]
aliases: ["中国AI全景", "China AI Landscape", "BAT AI", "中国AI市場構造"]
source_lang: zh-CN
---

# 中国AI全景 — BAT + ByteDance + スタートアップのエコシステムマップ

> **重要度**: 🔥🔥 MEDIUM — 中国AI生態系の大局理解に必須
> **関連概念**: [[china-ai-agent-ecosystem]], [[china-open-source-ai]], [[china-ai-regulation]], [[vibe-coding-china]]
> **関連エンティティ**: [[baidu-ernie]], [[qwen]], [[tencent-ai]], [[doubao-bytedance]], [[deepseek]], [[kimi-moonshot]], [[minimax]], [[glm-zhipu]], [[iflytek]], [[sensetime]]

## 概要

2026年の中国AI生態系は**「BAT + ByteDance + 新興スタートアップ」**の複層構造。各プレイヤーは自社の強み（検索・クラウド・社交・コンテンツ・ハードウェア）をAIに統合し、垂直統合型エコシステムを構築している。

## 2026年4月最新トレンド — 急速な収束と価格競争

### 基礎モデルのモート消滅と技術収束

2026年4月時点で、中国AI生態系は**急速な技術収束**のフェーズに突入している。Zhihu Frontier Weeklyの分析によると：

- DeepSeekが2025年初頭に方法論的貢献をした後、エコシステム全体が**急速に追従**
- 収束パターン: Qwenが先行 → GLM/MiniMaxが再参入 → ByteDance Seedが aggressively 追随 → **Tencent Hunyuanが追いつく**
- **基礎モデルの技術モートは消滅**し、競争は実行力とエコシステム統合力へ移行
- 短期的にはユーザーにとって恩恵（高速な反復、低価格）

> **出典**: Zhihu Frontier Weekly — [From DeepSeek V4 to Kimi K2.6](https://zhihufrontier.substack.com/p/from-deepseek-v4-to-kimi-k2-6) (2026-04-27) [T1]

### CUDA生態系からの脱却 — ハードウェアレベルの競争

DeepSeek V4のTileLang（クロスプラットフォームDSL）採用、Engramアーキテクチャ（メモリ効率化）、および**Nvidiaへの早期テストアクセス拒否→華為・寒武紀優先提供**という戦略は、中国AI企業がCUDA依存から脱却する動きを象徴している。これは単なるコスト削減ではなく、**サプライチェーンの安全保障戦略**として位置づけられる。

詳細は[[gpu-sanctions-china]]を参照。

## 2026年8月 — 広東AI人材の台頭と深センのジレンマ

### 「広東幫」の台頭

ChinAI #370（2026-08-10）の分析によると、2025〜2026年にかけて**広東出身のAI研究者**が業界の注目を集めている：

| 人物 | 成果 | 注目度 |
|------|------|--------|
| 蘇剣林 | Kimi K3共同一作。DeepSeek V4 Flash | 「蘇神」として硅谷まで波及 |
| 陳広宇 | Kimi K3共同一作 | 蘇剣林と並ぶ注目人物 |
| 梁文鋒 | DeepSeek創設者 | 広東出身だが杭州で創業 |
| 楊植麟 | Moonshot（月之暗面）創設者 | 広東出身 |

### 深センにスターAI企業が不在な理由

- 2024年初頭から「深セン、なぜ大模型から見捨てられたか」という議論が存在
- 広東在りしてモデル智能上限（intelligent ceiling）競争に参加したのは**腾讯のみ**
- 腾讯はWorkBuddy（月間2,097万访问、中国桌面端AI原生办公智能体トップ）でAgentに注力だが、基礎モデル競争では第一線から遅れ
- **ビジネス思考 vs 政治思考**のメタファー：北京はPolitics（控制・権力）、広東はBusiness（自由・成長）の思维方式
- 深センの人才流出：北京・上海・杭州へ流れる研究者、資金、ユーザーの集中

### 広東の潜在力

- 互联网時代のBATで深セン企業は常に上位（腾讯 → 時代を越えて屹立）
- 各時代に深センから一家が資源虹吸効果を持つ企業が成長してきた歴史
- **「Realな問題を解決する」**実務的アプローチが広東の特徴：DeepSeek（算力コスト削減）、Kimi K3（位置エンコーディング革新）
- To VC / To Government / To Customers の創業パターン分類

> **出典**: ChinAI #370「Why is there No Star AI Company from Guangdong?」（陳彩娴/2026-08-10）

### 関連：トレーニングデータの地政学

詳細は[[china-ai-data-supply]]を参照。米国データラベリング企業が中国AI実験室に年間$5億を供給するサプライチェーンが初めて詳細報道された（Forbes/2026-08-10）。

## メガテック4社のAI戦略

### Baidu (百度) — 「AI First」の先駆者
- **核心モデル**: 文心一言 (ERNIE) 4.5
- **強み**: 検索エンジン（中国シェア70%+）、NLP技術の蓄積、百度Apollo自動運転
- **Agent戦略**: AgentBuilderプラットフォーム + 文心快码（コーディング助手）
- **課題**: モデル性能でQwen/DeepSeekに追いつかれつつある。スタートアップとの差別化が課題
- **2026焦点**: 検索×AI統合（AI Overwatch機能）、自動運転の商業化拡大

### Alibaba (阿里巴巴) — フルスタック垂直統合
- **核心モデル**: Qwen（通义千问）3.5/Coder
- **強み**: 阿里云（中国クラウドシェア1位）、Taobao/Tmall EC、Alipay決済、Ele.me配達
- **Agent戦略**: 百炼（Bailian）プラットフォーム + 通义灵码（コーディング）+ CodingPlan（サブスク）
- **課題**: ユーザーエンゲージメントでByteDanceに劣る。C向けAIアプリの存在感が薄い
- **2026焦点**: エンタープライズAI、Qwenオープンソースエコシステム拡大、OpenClaw統合

### Tencent (腾讯) — 社交×AI
- **核心モデル**: 混元 (Hunyuan) 大模型
- **強み**: WeChat（13億MAU）、QQ、ゲーム（世界最大）、微信支付
- **Agent戦略**: 腾讯元器（Agentプラットフォーム）+ WeChat×AI統合
- **課題**: AI技術の外部発信が弱い。「追従型」戦略との評価も
- **2026焦点**: WeChatエコシステム内AI機能拡充、ゲームAI、社交Agent

### ByteDance (字节跳动) — コンテンツ推薦のAI化
- **核心モデル**: Doubao（豆包）Seed-2.0
- **強み**: 推薦アルゴリズム、コンテンツエコシステム（Douyin/TikTok）、DAU規模
- **Agent戦略**: 扣子（Coze）プラットフォーム + MarsCode（コーディング）
- **課題**: 自社モデル技術がまだ成熟途上。外部モデルへの依存度高
- **2026焦点**: AI動画生成、Doubao 2.0リリース、Trae無料化で開発者コミュニティ獲得

## スタートアップ勢力図

| カテゴリ | 代表企業 | 強み | 2026注目 |
|----------|----------|------|----------|
| **LLM開発** | DeepSeek (深度求索) | MoEアーキテクチャ、コスト破壊力 | V4 1Tパラメータ |
| **LLM開発** | Moonshot (月之暗面) | 長コンテキスト200万token | K2.6 Agent版 |
| **LLM開発** | MiniMax | マルチモーダル生成、$100M ARR | M2.7セルフ進化 |
| **LLM開発** | 智谱AI (Zhipu) | GLMシリーズ、学術連携 | GLM-5 744B |
| **LLM開発** | 01.AI (零一万物) | 李开复率いる、Yiシリーズ | Yi-Lightning |
| **AI Agent** | 阶跃星辰 (StepFun) | Step 3.5 Flash、MTP-3並列予測 | Agent特化モデル |
| **LLM開発** | 星辰大模型（階躍星辰系） | Xing4.1-Preview、国産超節点 Day0 適配 | 12/3 active-crawl 新規追加 |
| **AIプラットフォーム** | Dify (开源) | LLMOps、GitHub 50k+ Star | エンタープライズ版 |
| **AIチップ** | 寒武纪 (Cambricon) | MLUシリーズ、NPU設計 | 590世代 |
| **AIチップ** | 壁仞科技 (Biren) | BR100 GPU、CUDA互換 | 量産フェーズ |
| **AIチップ** | 摩尔线程 (Moore Threads) | MTT S4000、ゲーミング→AI | 推論最適化 |
| **AI音声** | 科大讯飞 (iFlytek) | 音声認識・合成、教育AI | 星火大模型 |
| **AI画像** | 商汤科技 (SenseTime) | 画像認識・生成、自動運転 | 日日新モデル |

## エコシステムの相互作用

### モデル層
```
Megateck自社モデル (Qwen/ERNIE/Hunyuan/Doubao)
    ↓ 競争・共存
スタートアップモデル (DeepSeek/MiniMax/Kimi/GLM)
    ↓ API提供・OSS公開
開発者エコシステム (Dify/扣子/百炼/AgentBuilder)
```

### アプリケーション層
```
コンシューマー: ChatGPT代替 (Doubao/Kimi/文心一言)
    ↓
エンタープライズ: Agentプラットフォーム (Dify/扣子)
    ↓
開発者: コーディングAgent (通义灵码/CodeGeeX/MarsCode)
    ↓
インフラ: 本地部署 (Ollama/vLLM/llama.cpp)
```

### 規制層
```
算法备案 → データ安全審査 → 内容安全フィルター → 越境制限
    ↓
合规 = 競争優位性（2026年新潮流）
```

## 国際競争との関係

- **米国対中国**: GPT-4/Claude Opus vs Qwen3.5/DeepSeek-V4。性能差は縮小中だが、エコシステム規模で依然として米国が優位
- **オープンソース**: HuggingFace中国ミラー（ModelScope/魔搭）が国産OSSモデルのハブに
- **地政学**: 米国GPU輸出規制が中国AI開発のボトルネックに。国産チップ（昇騰/寒武纪/壁仞）への移行加速


## 2026年12月 Active Crawl 補足 — 星辰 Xing4.1-Preview の台頭

### 星辰大模型 Xing4.1-Preview と阿里云灵骏真武 M890 Day0 適配（2026-11-30）

阿里云公式アカウント（大数据AI技術、掘金 11/30、score 0・単一ソース）が、**灵骏真武 M890 超節点**での **星辰大模型 Xing4.1-Preview** の Day0 適配完了を公表。权重加載・算子性能・並行戦略・規模化在線サービスまでの全棧加速を主張。

- **位置づけ**: 中国AI全景のスタートアップ勢力図で阶跃星辰（StepFun）は Agent 特化欄にのみ記載されていたが、Xing4.1-Preview の登場と国産 GPU 超節点（真武 M890）との官民協調 Day0 適配は、星辰系が基礎モデル競争に復帰しつつあることを示す新規シグナルとして LLM開発欄に追加。
- **国産チップ適配の文脈**: Nvidia 依存脱却・国産チップ優先提供の流れ（本ページ「CUDA生態系からの脱却」節、昇騰/寒武紀/壁仞/摩爾線程の一覧）に、真武 M890 超節点が新たに加わった事例。他社最新モデルへの国産ハードウェア即日適配は、チップ側の実用性向上の末端観察でもある（主張レベル・未検証）。

> **出典**: 阿里云大数据AI技術（掘金 post/7713793847490854938、2026-11-30 収集・プレビューのみ本文断片）。単一ソース・未検証。2026-12-03 active-crawl 追記。


## 関連リンク

### 内部リンク
- [[china-ai-agent-ecosystem]] — Agentプラットフォーム詳細
- [[china-open-source-ai]] — OSS AIコミュニティ
- [[china-ai-regulation]] — AI規制フレームワーク
- [[qwen]], [[deepseek]], [[baidu-ernie]], [[tencent-ai]], [[doubao-bytedance]], [[minimax]], [[glm-zhipu]], [[kimi-moonshot]], [[iflytek]], [[sensetime]] — 各エンティティページ

### 外部ソース
| ソース | URL | ティア | 概要 |
|--------|-----|--------|------|
| 36kr — 中国AI全景 | [36kr.com](https://36kr.com) | T1 | エコシステム分析 |
| ChinAI #348 — Compute Year in Review | [chinai.substack.com](https://chinai.substack.com) | T1 | 年次レビュー |
| ModelScope — 开源モデル一覧 | [modelscope.cn](https://modelscope.cn) | T1 | 中国OSSモデル |
