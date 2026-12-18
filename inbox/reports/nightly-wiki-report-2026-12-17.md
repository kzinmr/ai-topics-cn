# 📚 中国AI Wiki 夜間レポート — 2026-12-17

## 🆕 新規ページ
なし（trending-topics 判定: 新規ページ推奨なし・新規 YAML 提案なし／steady state）

## 🔄 更新ページ
- **[[deepseek]]** — 12/14 の **DeepSeek-V4.1-Flash-1214** こっそり更新を観測。网页端・App・API（路由名 deepseek-flash）へシームレス切替。見出しの主張は **昇騰（Ascend）混訓＋訓練耗时半減**、ただし「差距也确实存在」＝NVIDIA 環境比の性能差も明示。配套观察:
  - 复测口径検証記事（星核0penstarry、五項基準全涨に対し框架加成/复测状态/子集口径の3点確認を要求）
  - GPT-6.3 Astra 対比の懐疑反応（甲维斯）vs 中転站の即日上架・闲时価格プロモ（V2EX t/1264800/t/1264723）＝出回り速度が需要の傍証
  - dsh Go クライアントが claude code / codex 接続対応＋モバイル利用可（V2EX t/1265322）— クライアント多様化アークの新段階
  - ⚠️ 全て単一ソース・プレビューのみ・未検証。切替後の評価分岐は 09-15 節の逆向き反応別と同型
  元記事: [3 分钟看懂 DeepSeek 1214：昇腾混训、耗时减半，但差距也确实存在](https://juejin.cn/post/7719089686044246050)（蝎子莱莱爱打怪・Juejin）
- **[[vibe-coding-china]]** — 11/24〜12/16 定着期継続を確認、新概念なし。新機軸は「エージェント実務のインフラ経済学」方向:
  - Claude Code キャッシュ算術で中転站の実質コストを分解（V2EX t/1265226・pureide・課金ログ分析・未検証）— cache_read 0.1x / creation 2x(1h窓)・1.25x(5分窓) を公式 Opus 料率で分解し、「低折扣中転が大項目で逆高くなる」構造を算術的に説明。400K 自動圧縮窓（約367K 作動）の実測も
  - 「大模型越来越强，我们还需要 Agent 吗？」（陈大鱼头、掘金 a5fa85dd、プレビューのみ）— 参照のみ、新概念ではない
  元記事: [算了一笔 Claude Code 缓存账](https://www.v2ex.com/t/1265226)（pureide・V2EX）
- **config/hot-topics.yaml** — last_crawled 更新: deepseek / vibe-coding-china / china-gpu-restrictions（昇騰混訓一手観察を notes 記録）

## 📊 トレンドランキング
trending-topics（12-14〜12-17 ウィンドウ）は **steady state**。ゼロボリューム記録は **68 日目**（12-15 補填済み、12-17 追加）。内訳: v2ex 84 / juejin 71 / 36kr 0 / zhihu 0 / **wechat 30（復旧）**。

source_count ≥ 3 の 20 トピック（DeepSeek / Qwen / Kimi / 豆包 / 混元 / MCP / Vibe Coding / Cursor / AI Agent / RAG / ローカルデプロイ / ChatGLM 等）はすべて既存ページが直接または間接カバー済み。全球エンティティ（Claude / OpenAI / GPT / Gemini / Cursor）は意図的未登録を維持。前日比の顕著な増減はなし（v2ex 83→84・juejin 88→71 はウィンドウずれによる増減、wechat は 0→30 に復旧）。

## 📥 元記事の動向（daily-digest-2026-12-17、計 30 件 — うち未トリアージ）
- **缓存出了一次问题，我的大模型 API 账单变成了 5 倍**（犀利豆、掘金 post/7720101450542071817）— vibe-coding のキャッシュ算術節と直接接続、翌 triage 第一候補
- **GPT-6.3 Astra 系**: 「半夜开持续模式写 3D 游戏…翻倍账单」（小酒星小杜 post/7719467001668091939）、「GPT6.3Astra 上线 plus139」（t/1265567）、「deepseek 豆包 kimi 千问多久能追上 gpt6.3？」（t/1265579）— gpt / model-pricing 側の動きとして監視
- **中转站为什么降智的少？**（t/1265568）— 中転品質論、vibe-coding / claude-code-router と接続候補
- **OpenAI Skydive 解説**（蝎子莱莱爱打怪 post/7719435503519891471）— 新製品解説、単発
- **Gemini 开始卡了？**（t/1265561）+ **谷歌AI家庭组和Antigravity地区问题终解！**（甲维斯 post/7720116681594830863）— gemini-google の 12-08 額度節の続報か
- **梁汝波：坚定投入AI**（火山引擎Agent社区 post/7720151528857714726）— doubao-bytedance 参照候補
- **Cursor 转 Codex 大半个月**（深小乐 post/7637856870833635343）— cursor-china-adoption の再クロール系

## 🔮 次回注目候補
- **缓存账单 5 倍記事**（犀利豆）が vibe-coding-china のキャッシュ算術節に恒久追記値打ちはあるか（他ユーザーの独立実測なら単一ソース連鎖を脱する）
- **V4.1-Flash-1214 の一次確認**（仕様表・公式ベンチ）が受領できれば deepseek 12-17 節を検証済みへ昇格。复测口径検証記事との対比が続くかは 09-15 逆向き反応別パターンの再現観察として注目
- Qwen / ChatGLM: 12/7 クロールから継続ウォッチ（3日ルール＋大型リリース待ちは 12-17 とも見送り）。GLM-5.4 未確認継続
- 36kr / zhihu の 0 件継続は監視対象（10/25 以来、trending ジョブ側で counter 管理）
- newsletter キューは空（最新ダイジェスト 12-11 処理済み、12-16 run no-op）

---
_レポート期間: 2026-12-17 triage 結果（active-crawl 手動トリアージ 2 本 + trending-topics 06:05 UTC）| 総 wiki ページ数: 200（entities+concepts+comparisons）| index 最終更新: 2026-12-17（Active Crawl: DeepSeek 1214 / Vibe-Coding 中転キャッシュ）_
