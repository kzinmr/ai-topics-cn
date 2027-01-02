|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
||
|
|
|
|
|
|
|
|
|
||
||
||
|
|
|
|
|
|
|
|
|
|
|
|
|
## [2027-01-01] active-crawl | Harness-Engineering / Agent Runtime

### Wiki更新
- `concepts/harness-engineering.md` — **更新**: 12-31 続報節を追記。(1) 掘金12-30「C盘一夜少了34GB」= AI Agentの远程操控/本机実行/コード断片アップロードの三経路分離論（プレビューのみ・未検証）、(2) V2EX12-31 a13n主維護者による長程runtime性能実測（25,000ターンで目録22.4MB→二級ページ化で11.06ms、保存2,951ms→21.11ms）、(3) 掘金12-31 OpenAI SkydiveのOSS代替（15MB/10日7K Star主張・未検証）。
- 見送り: deepseek/qwen/kimi（11月以降本cron対象で大型新規なし・triage側が12-31に蒸留断供・agent-securityを既コミット 1886705/bbe6a8d）、chatglm/china-ai-model-filing/vram-optimization（直近クロール3日以内）。36kr/zhihuクローラは継続0件（パイプライン側ウォッチ、据え置き）。

### hot-topics.yaml更新
- harness-engineering概念はhot-topics未登録（concepts側の恒久ページ）。対象トピック china-coding-agents / china-ai-agent-ecosystem のlast_crawledを2027-01-01へ更新。

|## [2026-12-28] active-crawl | ChatGLM(GLM-5.4公式ウェイト)
|
|### Wiki更新
|- `concepts/chatglm.md` — **更新**: GLM-5.4 オープンウェイト公開を HF API で一次確認（zai-org/GLM-5.4・FP8・BF16/作成 2026-12-01/最終更新 12-23/tags glm_loop・mxfp8/safetensors 総パラ約754B）。12/7節の「GLM-5.4 未確認」判定を解消し、11/20→12/7→12/28 の「リリース→数週間後ウェイト公開」パターン再現を記録。掘金 afumu 12/24（b50f7855）显存账单記事を傍證化
|
|### hot-topics.yaml更新
|- slug: chatglm — last_crawled 2026-12-07 → 2026-12-28（notes に12/28節追記）
|
|### 選定メモ
|- 対象: chatglm（deepdive、HF一次検証余地ありで選定）。qwen(12/07)・china-ai-agent-ecosystem(12/04)・openclaw(11/22) 等は inbox 12/18-27 走査で固有大型新規なしと確認し見送り。deepseek は 12/24 active-crawl §33 直後で対象期間重複なし
|
|## [2026-12-17] active-crawl | DeepSeek(V4.1-Flash-1214 Ascend hun-training) / Vibe-Coding (zhongzhuan cache arithmetic)
|
|### Wiki更新
|- `entities/deepseek.md` — **更新**: 12/14 の DeepSeek-V4.1-Flash-1214 こっそり更新を観測。昇騰混訓・訓練耗时半減主張+性能差も明示(蝎子莱莱爱打怪 12/15・プレビューのみ・見出し説明寄り)。五項基準全涨への复测口径検証記事(星核0penstarry)、GPT-6.3 Astra 対比の懐疑反応(甲维斯)、中転站の即日上架・閑時価格プロモ(V2EX t/1264800/t/1264723)、dsh Goクライアントの claude code/codex 接続対応+モバイル利用可(V2EX t/1265322・本文短)。全て単一ソース・プレビューのみ・未検証。切り替え後の評価分岐は 09-15 節の逆向き反応別と同型
|- `concepts/vibe-coding-china.md` — **更新**: 11/24〜12/16 定着期継続を確認、新概念なし。新機軸は Claude Code キャッシュ算術で中転站の実質コストを分解する V2EX 分析(t/1265226・pureide・課金ログ分析・未検証)+400K 自動圧縮窓(約367K 作動)の実測。「エージェント実務のインフラ経済学」方向への重心移動は本 agent の推論。恒久参考価値として
|
|### 見送り記録
|- Qwen: 12/7 クロールから10日=3日ルール未達+固有大型リリースなし(e506b839 の再収集のみ)で見送り
|- ChatGLM: 12/7 クロールから10日+digest 12/1-16 に智谱言及なし+GLM-5.4 未確認継続で見送り
|- 36kr=0/zhihu=0: 10/25 以来の継続ウォッチ対象として据え置き(10:00 JST trending ジョブ側で_counter_管理、本ジョブでは据え置き)
|
|### hot-topics.yaml更新
|- slug: deepseek: last_crawled 2026-12-17(notes に 12/17 節追記+昇騰混訓 search_hint 追加)
|- slug: vibe-coding-china: last_crawled 2026-12-17(notes に 12/17 節追記)
|- slug: china-gpu-restrictions: last_crawled null→2026-12-17(昇騰混訓一手観察を notes に記録)
|
|## [2026-12-04] active-crawl | Coze(套餐停止新售・AgentCore迁移) / MCP-China(AgentCore鑑権)
|
|### Wiki更新
|- `concepts/coze.md` — **更新**: 12/1 阿里云云原生（公式競合アカウント）発で「扣子一部套餐停止新售」と「扣子应用迁移至阿里云 AgentCore操作指南」を捕捉（score 0・プレビューのみ）。競合メーカー発信のため火山引擎公式発表未取得＝未検証。11/23 静止期判定直後の構造変化。出典: 掘金 post/7714149956781752346
|- `concepts/mcp-china.md` — **更新**: §13 追記。阿里云 AgentCore の出站 MCP ツール級鑑権（入站ユーザー身分に基づく二段授権／12/3・プレビューのみ・未検証）+ WorkBuddy「确实需要时再配 MCP」運用論（知行砚 12/3）。
|
|### 見送り
|- deepseek/qwen/chatglm/kimi/doubao/tencent-hunyuan/openclaw/dify 他（china-ai-agent-ecosystem は notes のみ更新）: last_crawled が 3 日未満（11/30〜12/02）のため対象外。yi は 11/21 sibling カバー済み。
|
|### hot-topics.yaml更新
|- slug: coze / china-ai-agent-ecosystem / mcp-china — last_crawled 2026-12-04、notes に 12/04 追記
|
|## [2026-11-30] active-crawl | VRAM-Optimization(FP8/INT4実測) / Model-Filing(具身智能备案初) / Coding-Plan(静穏)
|
|### Wiki更新
|- `concepts/vram-optimization.md` — **更新**: 11/30節追記。27B FP8 vs AWQ-INT4 702轮A/B実測(想入Ai的菜鸡 掘金11/28/score0・単一ソース未検証)—文本100道 98.3%vs97.7%打平、INT4 prefill 4.9倍、48G単卡。updated 11/30。
|- `concepts/china-ai-model-filing.md` — **更新**: 11/30節追記。智元WITA(硅光动语)=全国初の具身智能交互大模型备案(上海市网信办5/18公告、11/29クロールで初捕捉・新智元4本集約・単一ソース未検証)。备案カテゴリが人形ロボット交互智能へ拡大。updated 11/30。
|
|### 見送り(判定記録)
|- coding-plan — 11/23-29固有の新価格改定・新プランなし(代充/中转/成品号販促のみ=定型除外、Claude Mythos5.1/5.2套餐言及はプレビューのみ参照)。last_crawledのみ更新。
|
|### hot-topics.yaml更新
|- slug: vram-optimization / china-ai-model-filing / coding-plan — last_crawled 2026-11-30
|- 選択記録: high+prereq/deepdive/laterals+3日以上未crawlで該当3件のみ(vram=prereq 8/26、filing=laterals 8/10、coding-plan=deepdive 8/13)。high残りは全て11/17-19クロール済みで3日ルール未達。highスロット未達をmedium 1枠(filing)で補完。
|- 監視トピック(censorship-bypass/china-gpu-restrictions/cursor-china-adoption=monitor、last_crawled null)は仕様上スキップ。
|
|## [2026-11-23] active-crawl | MCP-China(ツール過剰期) / Vibe-Coding / CodingAssistants / Coze(静穏確認)
|
|### Wiki更新
|- `concepts/mcp-china.md` — **更新**: §12追記。11月中旬掘金の「ツール過剰」記事群をクラスター化—泯泷11/15(上百個工具/小標本で検索は精度向上せず・未検証)、Gemini Tool Retrieval解説2本(11/20・22)、BM25+依存補全(11/14)、153サーバー工具数実測(11/11・プレビューのみ)、AG-UI紹介(冬奇Lab11/17)。GitHub一次確認: ag-ui Stars 21,241/pushed 11-22、CopilotKit 38,898。新仕様・CVEなし。
|- `concepts/vibe-coding-china.md` — **更新**: 8/24〜11/23長期静穏確認節。Qoder白嫖/Cursor→Codex再収載持続、Hy4-flash×WorkBuddy横評(11/20)、MacOS網絡質問(11/22)のみ。updated 11/23。
|- `concepts/china-ai-coding-assistants.md` — **更新**: 9/11〜11/23静穏確認節。国産助手固有アップデートなし、IDC後継データなし。
|- `concepts/coze.md` — **更新**: 8/31〜11/23長期静穏確認節(digest 0件)。字节系話題は豆包工作/FORCEへ移行。frontmatter updated/last_crawled 11/23。
|
|### hot-topics.yaml更新
|- slug: mcp-china / vibe-coding-china / china-ai-coding-assistants / coze — last_crawled 2026-11-23
|
|## [2026-11-22] active-crawl | OpenClaw/Dify/規制/ローカルデプロイ
|
|### Wiki更新
|- `concepts/openclaw.md` — **更新**: 11月節追記。GitHub API直接取得で開発継続を一次確認(Stars 395,001/MIT/pushed 11-22当日、直近5リリースが11/16-19集中、v2026.11.6=406commits/157contributors)。beta路線=ClawHubテンプレート(CLAW.md)、OpenClaw ID、ブラウザhandoff、durable execution=信頼境界・永続実行のエンタープライズ化。
|- `concepts/dify.md` — **更新**: 11/22節追記。8/24の静穏期判定が覆る—v1.18.0(10/23)/v1.19.0(11/4)/v1.20.0(11/18)をGitHub APIでVerified確認。HITL承認IM統合(Feishu/DingTalk/WeCom対応)、OTelトレース、Langfuse v4、マルウェアスキャン、CVE-2026-116591修正、difyctl Skills管理。Stars 161,639。
|- `concepts/china-ai-regulation.md` — **更新**: 静穏確認節(8/17以来)。ダイジェスト11/14-21に監管キーワード0件、第18批备案・実施細則とも未公表継続。
|- `concepts/china-local-deployment.md` — **更新**: 静穏確認節(9/5以来)。本地部署・量子化の大型新規なし、追跡項目据え置き。
|
|### hot-topics.yaml更新
|- openclaw: last_crawled 2026-11-22(GitHub一次確認)
|- dify: last_crawled 2026-11-22(リリース3件Verified)
|- china-ai-regulation: last_crawled 2026-11-22(新規情報なし)
|- china-local-deployment: last_crawled 2026-11-22(新規情報なし)
|
|### 見送り
|- deepseek/qwen/kimi/doubao/tencent-hunyuan/china-coding-agents/mcp-chinese-tools/china-ai-agent-ecosystem/yi: last_crawled 11/17-21で3日ルール未達。
|- coze: last_crawled 8/31で対象候補だったがmedium上限1枠をdifyが優先(直近リリース活性あり)。cozeは次回候補。
|
|## [2026-11-21] active-crawl | Yi(零一万物)/China AI Agent Ecosystem
|
|### Wiki更新
|- `concepts/yi.md` — **更新**: 11/21 Active Crawl節追記。万策AI平台入选沙利文2026最具商业价值潜力Agent TOP10(公式サイト直接取得)、GitHub API検証で langcrew(LangGraph系・唯一の活発repo/push 2026-10-15)とYi系列repo凍結(最終push 2024-11)を一次確認=OSS終了と企業Agent転向の整合。
|- `concepts/china-ai-agent-ecosystem.md` — **更新**: 豆包工作3ヶ月DAU800万/企業ARR20億元(単一ソース・未検証)=办公Agent収益化フェーズ。FORCE大会12/16-18定档。
|
|### 見送り
|- china-ai-regulation(high/8/17): ダイジェスト11/13-20に監管/备案/清朗キーワード0件、規制系inboxなし=新規情報なし、last_crawled据え置き。
|
|### hot-topics.yaml更新
|- slug: yi → last_crawled 2026-11-21
|- slug: china-ai-agent-ecosystem → last_crawled 2026-11-21
|
|## [2026-11-20] active-crawl | ChatGLM (chatglm deepdive)
|
|### Wiki更新
|- `concepts/chatglm.md` — **更新**: 「2026年11月20日 Active Crawl」節追加。GLM-5.3/GLM-5.3-Flash のオープンウェイト化を Hugging Face で一次確認（zai-org 4リポジトリ、作成 8/25・更新 10/15）。公式ドキュメント（dateModified 11/11）の漏洞利用链段階推論＋269プロジェクト/2,436漏洞/中高危1,097 の安全協働実績を記録。GLM-5.4 未確認
|
|### hot-topics.yaml更新
|- slug: chatglm — last_crawled 2026-09-17 → 2026-11-20、notes に 11/20 節追記
|- 見送り: qwen/tencent-hunyuan（11/19 クロール済み・3日ルール未達）、kimi/doubao/mcp-chinese-tools/china-coding-agents（11/17-18 クロール済み）、yi（medium・8/14 以来だが 9/12〜11/19 の全ダイジェストに零一万物/01.AI 言及ゼロ＋Tier3 一次ソース不在のため新規情報なし=last_crawled 更新のみも対象外として次回に据え置き）
|
||
|## [2026-11-19] active-crawl | Qwen(Qwen4-Max) / Tencent-Hunyuan(Hy4)
|
|### 対象トピック
|- qwen (high, deepdive, last_crawled 9/4→11/19): 選択。対象期間 9/5〜11/18。
|- tencent-hunyuan (high, deepdive, last_crawled 9/15→11/19): 選択。対象期間 9/16〜11/18。
|- 見送り: chatglm(9/17), china-ai-agent-ecosystem(8/27), mcp-china(9/15), china-ai-coding-assistants(10/6), china-ai-landscape(10/6)等はhigh2+medium1上限（high枠がqwen/tencent-hunyuanで満席）により非選定。deepseek/china-coding-agents/kimi/doubao/mcp-chinese-toolsは11/17-18の兄弟active-crawlで直近クロール済み。
|
|### Wiki更新
|- `entities/qwen.md` — **更新**: 「2026年11月12日〜18日の状況（Qwen4-Max リリース報道）」節追加。Qwen4-Maxリリース報道（墨林陌日報11/17/単任務成本58%減）、Qwen4有料転換批判（甲维斯11/12/Hy4限时免费比較）、Qwen3.8-Max旧記事の毎日再収集（40fc748f・saturation-recollection）を記録。全て単一ソース・未検証。updated→11/19。
|- `entities/tencent-hunyuan.md` — **更新**: 「2026年11月4日〜18日の状況（Hy4 正式版リリース）」節追加。Hy4正式版（码事漫谈11/4/WorkBuddy倍率0.00x）、发布即开源+視覚理解/Computer Use（墨林陌11/6/乌镇峰会）、一手実測（沉默王二11/9/98c9fb7e毎日再収集）を記録。全て単一ソース・未検証。updated→11/19。
|
|### 調査方法・注記
|- web_search（Exa SDK）不使用。daily_digests 11/3〜18 + inbox juejin の frontmatter date: 検証で新規/再収集を判別。OpenLM.aiはSPA化で旧静的ページ404、hunyuan公式はJSシェルでHy4文言0ヒットのため、単一ソース・未検証ラベル統一。
|- Qwen4-MaxとHy4は11/17日報で同日発表として相互言及（墨林陌）— 両ページで相互補完。
|- BingのHy3正式版クエリはスパム汚染（既知パターン）のため追試せず。
|
|### hot-topics.yaml更新
|- slug: qwen — last_crawled 2026-11-19、notes先頭に11/19エントリ追記
|- slug: tencent-hunyuan — last_crawled 2026-11-19、notes先頭に11/19エントリ追記
|
|## [2026-11-18] active-crawl | Kimi(K3.1 Pro) / Doubao(SuperCLUE-Office)
|
|### 対象トピック
|- kimi (high, deepdive, last_crawled 8/31->11/18): 選択。対象期間 8/31〜11/17。
|- doubao (high, deepdive, last_crawled 8/31->11/18): 選択。対象期間 8/31〜11/17。
|- mcp-chinese-tools (medium, laterals, last_crawled 8/12): 選択。11/10〜17ダイジェスト+inbox走査の結果、MCP固有の新規発表/CVE/新サーバーなし=静穏期確認。last_crawledのみ更新（wikiページは変更なし）。
|- 見送り: qwen(9/4, 75日)はhigh2+medium1上限により非選定（次回候補）。chatglm(9/17), tencent-hunyuan(9/15), mcp-china(9/15), china-ai-coding-assistants(10/6), china-ai-landscape(10/6)はmedium上限/優先度順で非選定。censorship-bypass/china-gpu-restrictions/cursor-china-adoptionはcrawl_policy=monitorのため対象外。
|
|### Wiki更新
|- `concepts/kimi.md` — **更新**: 「2026年11月18日 Active Crawl（9/27〜11/17期間）」節追加。Kimi K3.1 Pro の DigitalOcean Serverless Inference 着陸（掘金11/11・DigitalOcean公式発・単一ソース未検証、entities/kimi-moonshot.md 11/11記録と整合）、「轻量化复刻大模型 / KIMI K3」解説連載8本（AttnRes/Stable LatentMoE/MoonEP/MTP-EAGLE-3、11/10〜17、新規コンテンツ＝再収集でないことをdate検証で確認）を記録。satire三千万足矣（5c8e3320・7/27付け）・Qoder比較（40fc748f）の毎日再収集はsaturation-recollectionとしてスキップ。updated->11/18。
|- `concepts/doubao.md` — **更新**: 「9g. 2026年11月18日」節追加。SuperCLUE-Office 2026年10月測評で豆包工作が総合85.33分で総榜第1位（掘金・苍何11/11・プレビューのみ・単一ソース未検証）。V2EX 11/17「AI手机操作」31プロジェクト整理を参照記録。美版豆包G3.7Flash（8/15付け再収集）はスキップ。updated->11/18。
|- `concepts/mcp-chinese-tools.md` — 変更なし（静穏期確認、hot-topics.yaml notesに記録）。
|
|### 調査方法・注記
|- web_search（Exa SDK）不使用。daily_digests 11/10〜17 + inbox/{juejin,v2ex,wechat-media} のフロントマター date: 検証で再収集/新規を判別。K3.1 Pro は Moonshot 公式発表の一次取得ができず単一ソース・未検証ラベル（entities/kimi-moonshot.md の同時点記録と相互補完）。
|- 11月期の豆包/火山言及記事は代購・値引き広告（CDN3900U、Seedance官转渠道折販売）が大半で定型除外。
|
|### hot-topics.yaml更新
|- slug: kimi — last_crawled 2026-11-18、notes先頭に11/18エントリ追記
|- slug: doubao — last_crawled 2026-11-18、notes先頭に11/18エントリ追記
|- slug: mcp-chinese-tools — last_crawled 2026-11-18、notes先頭に11/18静穏期確認追記
|
||## [2026-11-17] active-crawl | DeepSeek-Harness / China-Coding-Agents(JoyCode)
|
|### 対象トピック
|- deepseek (high, deepdive, last_crawled 9/5→11/17): 選択。対象期間 9/5〜11/17。
|- china-coding-agents (high, deepdive, last_crawled 8/24→11/17): 選択。対象期間 8/24〜11/17。
|- china-ai-coding-assistants (medium, laterals, last_crawled 10/6): 3日ルール未達（41日前=10/6時点）のため見送り。
|- 見送り（3日ルール未達 or 直近クロール済み）: chatglm(9/17), tencent-hunyuan(9/15), mcp-china(9/15), china-ai-coding-assistants(10/6), china-ai-landscape(10/6), kimi(8/31)等はhigh2+medium1上限により非選定。
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: §32追加。GitHub API直接取得でHarness公式確認（Stars 282,481/MIT/v0.2.2-rc.3=11/13、週次RC）。dsh Web版+Ollama接続チュートリアル（掘金11/16）、全家桶API開放主張（掘金11/14・プレビューのみ・単一ソース未検証）、V2EX score75 dsh体験記（11/15）を記録。updated→2026-11-17。
|- `concepts/china-coding-agents.md` — **更新**: 「2026年11月17日 Active Crawl 詳細調査」節追加。京东云 JoyCode 正式版リリース（11/16、掘金公式発+jdcloud.com直接取得・Verified、端到端自主決策Code Agent平台/Agent Loop/コード生成→成果交付）。Harnessはdeepseek.md §32へ相互参照。updated→2026-11-17。
|
|### 調査方法・注記
|- web_search（Exa SDK）は使わず、ローカル一次データ（inbox 11/14-16 + daily_digests 11/15-16）+ GitHub API + JD Cloud公式サイト curl で検証。Harness Stars/リリースとJoyCode製品掲載は Verified、全家桶APIとJoyCode実力評価は 未検証 ラベル。
|- wechat側のSpokenWOZ（2023-08再クロール）・AI00榜単等はsogou再クロールと判定しスキップ。Promo/代充/求職スレッドは定型除外。
|
|### hot-topics.yaml更新
|- slug: deepseek — last_crawled 2026-11-17、notes先頭に11/17エントリ追記
|- slug: china-coding-agents — last_crawled 2026-11-17、notes先頭に11/17エントリ追記
|
|## [2026-09-06] crawl-triage | GPT-6 Astra続報 / DeepSeek Harnessエコシステム — manual triage (LLM-triage failed)
|
|### 経緯
|- LLM-triage失敗（Context length exceeded 32,538 tokens / case b、triageデータなし）。チェックポイント20260906T090159Zの候補60件を人手トリアージ
|- 候補60件はcontent hash重複排除で実質8unique。wechat-media 53件は全て同一旧記事（AI00榜単=2017年記事、hash aafeba3f）の再収集、v2ex 7件は04月〜07月の旧スレッドで新規性なし
|- 当日inbox（juejin/v2ex 2026-09-06、45ファイル、重複除き約25unique）を直接列挙して自前トリアージ
|
|### Wiki更新
|- `entities/openai.md` — **更新**: 「続報（2026-09-06）: 混乱への公式対応とBYOK封鎖」節追加。奥特曼謝罪・全プラン提供完了（本文プレビューのみ=未検証）、Pro 20x OSS貢献者無料提供と破甲封鎖（V2EX）
|- `concepts/harness-engineering.md` — **更新**: 「DeepSeek Harness周辺エコシステムの成熟」追記。源码解读シリーズ8+回連続・15款プラグイン・Demo→生産記事の集中＝概念論争→実装文化への移行兆候
|
|### Skip内訳
|- wechat-media 53: 同一旧記事（2017年AI00榜単）の重複再収集
|- v2ex候補7: 04〜07月旧スレッド（暂无内容・軽微雑談）
|- juejin/v2ex当日分の大半: GPT-6反応（AGI論争・小遊戯実測・22h3reset科普サイト等）は個人実感ベースでopenai.md既存節に集約済み、個別化不要。求職/面接・量化入門・学習路線等のチュートリアル・雑談類
|- Kimi K3ローカル導入（三千万円）記事: frontmatter日付7/27の旧記事再収集かつジョーク記事のためskip


|## [2026-09-06] crawl-triage(2) | GPT-6 Astra 安全性・課金・ベンチマーク続報 — manual triage (LLM-triage failed)
|
|### 経緯
|- LLM-triage失敗（Context length exceeded 34,383 tokens / case b、triageデータなし）。チェックポイント20260906T210132Zの候補60件を人手トリアージ
|- 候補60件はcontent hash重複排除で実質8unique。wechat-media 53件は全て同一旧記事（AI00榜単=2017年記事、hash aafeba3f）の再収集、v2ex 7件は旧スレッドで新規性なし
|- 当日inbox（73ファイル）を直接列挙。大半は同日午前の手動トリアージ（コミット00065b9）でopenai.md/harness-engineering.mdに集約済みのGPT-6 Day-2反応・チュートリアル・雑談
|
|### Wiki更新
|- `entities/openai.md` — **更新**: 「続報（2026-09-06その2）」節追加。cybersecurity能力Critical閾値到達の公式報道言及（未検証）、幻觉率9.4%→2.0%と多輪対抗攻撃で防御率67%への下落（単一ソース未検証）、単価2.5倍化の実効コスト分析（参考）
|
|### Skip内訳
|- wechat-media候補53: 同一旧記事（2017年AI00榜単）の重複再収集。wechat-media当日分16件もfrontmatter日付2023〜2026年3月の旧記事再収集（Agent入門・SpokenWOZ=2023・招聘広告等）で永続性なし
|- juejin/v2ex当日分の大半: GPT-6 Day-2反応（吹爆・潑冷水・AGI論争・実測）は午前コミット集約済みで新規性なし。Cursor→Codex移行感想・LangChainエラー処理・量化入門・学習路線・招聘/副業広告・Pro 20x封鎖（既記録）等
|
|
|## [2026-09-05] crawl-triage | GPT-6 (Astra) release reaction — manual triage (LLM-triage failed)
|
|### 経緯
|- LLM-triage失敗（Context length exceeded 31,864 tokens / case b、triageデータなし）。チェックポイント20260905T210220Zの候補60件を人手トリアージ
|- wechat-media 53件は大半が09-04/09-05の相互重複（同一content hash 2部ずつ）+ 旧記事再収集（AI00榜単=2017年記事、AI闪讯=3月分、AI每日摘要=3月分等、本文なしプレビューのみ）。v2ex 7件は暂无内容/代充相談/軽微スレッドで新規性なし
|
|### Wiki更新
|- `entities/openai.md` — **更新**: 「GPT-6（Astra）リリースと中国開発者コミュニティの反応」節追加。Astraの思維鎖効率転換（V2EX実測: 40分/reasoning 2万token未満、「新的O1时刻」論、未検証）、发布当晚三方宕機4時間、Scout語彙ロックイン事例
|- `concepts/gpt.md` — **更新**: バージョン表にGPT-6 (Astra)行、トレンド表に09-04/09-05行追加。aliasesにGPT-6/Astra追加
|
|### Skip内訳
|- wechat-media 53: 重複再収集（AI00榜単2017/LiteLLM闪讯3月/AI每日摘要3月/達摩院SpokenWOZ・复旦NLP综述等は既存ページカバー済みかプレビューのみ）
|- v2ex 7: 暂无内容・代充相談・軽微雑談
|- juejin候補外: GPT6反応記事群はopenai.md側で集約記録（個別ページ化不要、個人実感ベースのため）
|
|
|
|## [2026-09-05] active-crawl | DeepSeek / China-Local-Deployment / Vibe-Coding
|
|### Wiki更新
|- `entities/deepseek.md` — **更新**: 9/1-4状況セクション追加(Harnessプラグイン実運用/DGX Spark比較/V4 Flash未検証報告)
|- `concepts/china-local-deployment.md` — **更新**: 8/22-24トレンド(Qwen3.8-27B/ANTE/EvoX)セクション追加
|- `concepts/vibe-coding-china.md` — **更新**: 軽微追記
|- `entities/tencent-ai.md` — **更新**: TDesign AI統合パッケージOSS(8/21-23)追記
|
|### hot-topics.yaml更新
|- deepseek: last_crawled 2026-09-05
|- china-local-deployment: last_crawled 2026-09-05
|- vibe-coding-china: last_crawled 2026-09-05
|- tencent-hunyuan: 見送り（混元memory workshop言及は単一事象の反復/新規情報薄）
|
|## [2026-09-04] active-crawl | Qwen deepdive (静穏期確認) + Tencent-Hunyuan/DeepSeek 見送り判断
|
|### Wiki更新
|- `entities/qwen.md` — **更新**: 「2026年8月28日〜9月3日の状況」節を追加。OpenLM.ai公式ページ直接取得(9/4)でQwen3.8ページが8/2日付のまま無更新=Qwen4.0正式版未リリースを一次確認。掘金のQwen3.8-Max EC資料チェック事例(3日連続再収集)とV2EX DGX SparkローカルLLM比較(9/3)を記録。frontmatter updated→2026-09-04
|
|### 調査・見送り判断
|- `tencent-hunyuan` — **更新なし(新規情報なし)**: last_crawled 8/30(4日前)で3日ルール未達+Hy3.正式版リリース確認できず。Bing検索が外国語フォーラム混入で無効化(クエリ汚染)。9/1〜3クロールdigestに混元新規なし。
|- `deepseek` — **対象外**: last_crawled 9/1(3日未満)。9/3 V2EXのDGX Sparkローカル比較はdeepseekではなくqwen側で記録済み。
|- `china-ai-regulation`(medium) — **対象外**: 同日06:00のcrawl-triage cronが既にdeep-dive済み(china-ai-regulation.md 58行更新・commit 9f2f36d)。重複回避。
|
|### hot-topics.yaml更新
|- `qwen`: last_crawled 2026-08-27→2026-09-04、notesに静穏期確認を prepend
|
|## [2026-09-01] nightly-report-fix | 蒸留争点の集約と欠損ページ補完

### 背景
- 夜間レポート生成時に、working tree の triage 成果（China AI Bulletin 9 / ChinAI #372 ベース、2026-08-22〜25 付）で `[[model-distillation]]` への参照リンクが多数先行している一方、実体ページが未作成（dangling link）であることを検出。
- 同時に `wiki/entities/unitree-robotics.md` のバブル検証セクションが HEAD に存在しないことも確認。

### 作業
- `concepts/model-distillation.md` — **新規作成**: 蒸留の技術（RL 47.0% vs 蒸留SFT 72.6%）／商業（Anthropic「工業規模蒸留攻撃」主張、5万虚偽アカウント・4,480万インタラクション）／地政学（求是反論、WAICO 37カ国）の三重争点を横断整理。晚点LatePost 実務者約10名インタビュー、跑分水増し疑念（V2EX GLM事故スレ）を統合。先行リンクを収束。
- `entities/unitree-robotics.md` — **再作成**: IPO招股書（2025年売上16.99億元・人形5,215台・科研教育70%超・明確シーン収入1,570万元）、数采工場エコシステム、市場バブル検証ギャップ（ChinAI #372 / 晚点LatePost）。参照リンクを解決。
- `index.md` — 更新: エンティティ 65 / コンセプト 121、本日更新セクション追加。

### 備考
- 本セッションでは working tree の他13ページの triage 追記分は**コミットせず**。他セッションの同時編集が進行中のため、意図的な競合・データ損失を避ける。レポートは working tree の最新状態を反映して作成。

## [2026-08-31] active-crawl | Kimi/Doubao/Coze

### 背景: 「2026年8月19日〜30日」セクション追加。KimiCodeBar(Windows托盘でKimi/KimiCode用量・KV-cache監視/V2EX 8/23)。「Kimi K3でHBM64GBでも可/2TB不要」論争(8/23)=オープンウェイト低ハードル訴求。「GPT-5.6 Sol vs Claude Fable5 vs Gemini3.2 vs Kimi K3」4社横断比較(Zhihu 8/22)でK3がオープン代表。WorkBuddy/Canva MCP分析(掘金 8/19)でK3言及。大型自社リリースなし継続
- `concepts/doubao.md` — **更新**: 「2026年8月19日〜30日」セクション追加。固有大型リリースなし。注目=「别把豆包当聊天用了」(掘金 8/30)が豆包をAgent/MarsCode軸の「開発・自動化プラットフォーム」と再定位=チャットボット像からの転換論。V2EXで音声入力・業務効率エコ系统参照先として散発登場(8/25,27,29)
- `concepts/coze.md` — **更新**: 「2026年8月19日〜30日」セクション追加。固有リリースなし=安定稼働。企業級Agent平台比較(掘金 8/29,8/30)にCoze継続登場だが新機能・価格変更なし。前サイクル「字节系→中立基盤」「Coze3.0多Agent」が現行到達点

### hot-topics.yaml更新
- kimi: last_crawled 2026-08-31 (notes: KimiCodeBar・4社比較でK3オープン代表・大型リリースなし)
- doubao: last_crawled 2026-08-31 (notes: 「别把豆包当聊天用了」Agent/MarsCode再定位論・固有リリースなし)
- coze: last_crawled 2026-08-31 (notes: 固有リリースなし=安定稼働・Coze3.0が現行到達点)

### 備考
- web検索がsubagent障害で不可。全所見はローカルdaily digest(8/19〜8/30)ベースであり出典検証はT2扱い
- 3トピックとも大型リリースはなし。doubaoの「チャット→Agentプラットフォーム」再定位論が本期で唯一の意味ある新規シグナル
- mcp-chinaトピックのnotes末尾クォート未閉鎖は既存(pre-existing)であり本ランでは修正せず(対象トピック外)

## [2026-08-27] active-crawl | Qwen/ChatGLM/ChinaAIAgentEcosystem
対象トピック: qwen (high/11日ギャップ), chatglm (medium/4日ギャップ), china-ai-agent-ecosystem (high/13日ギャップ)
web検索: curl+Bing(Tier 3)で公式ソース確認(docs.bigmodel.cn/z.ai/zcode.z.ai/openlm.ai)+ローカルdaily digest (8/15〜8/26) 併用

### Wiki更新
- `concepts/chatglm.md` — **更新**: 「2026年8月24日〜27日」セクション追加。GLM-5.3正式APIリリース確認(8/27公式ドキュメント/GLM-5.3 Hot+GLM-5.3-Flash New/「迁移至GLM-5.3」ガイド)。仕様:1Mコンテキスト・最大出力128K・テキストのみ・思考常時オン(無効化非互換/reasoning_effort low-high-max)・Z.ai Code BenchでGLM-5.2比+50%・Terminal Bench 3.0/Agents Last Exam(CLI)オープンウェイトSOTA・CyberGym漏洞発見最高(漏洞利用系2倍超)。ZCode=GLM-5.3公式ハーネス確立(zcode.z.ai/macOS)・GLM Coding PlanがGLM-5.3全量公開(ポイント割当)。オープンウェイト公開は未確認
- `entities/qwen.md` — **更新**: 「2026年8月25日〜27日」セクション追加。Qwen3.5-397B-A17BをThomson Reuters(湯森路透)が4,000万ドル規模プライベートモデル基盤で採用(8/26/Juejin/単一ソース・公式確認待ち)。OpenLM.ai公式Qwen3.8ページでQwen 3.8-Max(8/2/2.4T/Qwen-Max級初オープンウェイト)+Qwen3.8-Flash-Next(125B+51B N-gram埋め込み/6B活性/GDN+QSA/Qwen4先行プレビュー)再確認。静穏期継続
- `concepts/china-ai-agent-ecosystem.md` — **更新**: 「2026年8月25日〜27日(エコシステム横断)」セクション追加。横断大型イベントなし(Harness OSS 8/13後消化期継続)。企業個別:智谱GLM-5.3+ZCode+Coding Plan(垂直統合)/阿里Qwen-UI-Agent・Qwen-CUA(GUI・computer-use基盤)。競争軸は「特化基盤モデル×公式ハーネスの垂直統合」へ多様化

### hot-topics.yaml更新
- qwen: last_crawled 2026-08-27 (notes: Thomson Reuters採用・OpenLM公式再確認)
- chatglm: last_crawled 2026-08-27 (notes: GLM-5.3正式API・ZCode公式ハーネス・Coding Plan全量公開)
- china-ai-agent-ecosystem: last_crawled 2026-08-27 (notes: 横断大型イベントなし・垂直統合多様化)

### 備考
- GLM-5.3の公式確認が本ラン最大の発見(8/17のChinAI#371「数週間以内にAPI公開予定」が実現)
- mcp-chinaトピックのnotes末尾クォート未閉鎖は既存(pre-existing)であり本ランでは修正せず(対象トピック外)

## [2026-08-26] active-crawl | DeepSeek/OpenClaw/VRAM-Optimization
対象トピック: deepseek (high/10日ギャップ), openclaw (high/12日ギャップ), vram-optimization (medium/20日ギャップ)
web検索不可(Exa SDK未インストール) → Tier 2B: ローカルdaily digest (8/15〜8/25) ベース調査

### Wiki更新
- `concepts/deepseek.md` — **更新**: §31 追加。V4-Flash-Vision-Exp(8/21静かな公開/掘金8/22報道)の検証フェーズ深化(8/24視覚モデルテスト記事)。V4.1公式リリースは8/25時点でも未確認
- `entities/openclaw.md` — **更新**: 「2026年8月15日〜24日の状況」セクションにMiniClaw具身ハードウェア解説連載(8/19/掘金/第4回まで)追記。OpenClaw固有リリースなし(v2026.7.1安定版継続)
- `concepts/vram-optimization.md` — **更新なし**: 8/7-25でVRAM固有の新リリース・ブレークスルーなし(定常期)。関連: 8/18量化原理解説(Juejin/初歩レベル)、8/14 V2EXで100GB前後VRAMのVerilog生成デプロイ議論 — digest記録のみ、wikiページ変更不要

### hot-topics.yaml更新
- deepseek: last_crawled 2026-08-26 (notes: V4-Flash-Vision-Exp検証フェーズ追記)
- openclaw: last_crawled 2026-08-26 (notes: MiniClaw連載追記)
- vram-optimization: last_crawled 2026-08-26 (notes: 新規情報なし追記)

### 備考
- 新規ページ: 0件 / 更新ページ: 2件
- 主要発見: DeepSeekはV4-Flash-Vision-Expの「静かな公開+コミュニティ検証」パターンが定着。OpenClawはv2026.7.1継続だが派生ハードウェア(MiniClaw)解説コンテンツが初出。VRAM最適化は定常期

## [2026-08-24] active-crawl | ChinaCodingAgents/TencentHunyuan/Dify
対象トピック: china-coding-agents (high/13日ギャップ), tencent-hunyuan (high/12日ギャップ), dify (medium/20日ギャップ)
web検索不可(Exa SDK未インストール) → Tier 2B: ローカルdaily digest (8/14〜8/23) ベース調査

### Wiki更新
- `concepts/china-coding-agents.md` — **更新**: 「2026年8月12日〜24日の状況」セクション追加。マルチハーネス統合コンソール台頭(8/23/84.5K Stars)、Harnessプラグイン16個解説(8/21-22)、Open DeepSeek Harness Desktop(8/21/MIT)、Agent Team横断Runtime実践(8/17)、WorkBuddy初日公開チェックリスト(8/17)、GitMCP CAD連携(8/16)
- `entities/tencent-hunyuan.md` — **更新**: 「2026年8月13日〜24日の状況」セクション追加。Hy3.0正式版は15週目の延期継続(未リリース)。WorkBuddyエコシステム活発化(Pragma OSS 8/11、WorkDaddy 8/18、Canva MCP解析 8/19)。TDesign AI拡張パッケージOSS公開(8/21-23)
- `concepts/dify.md` — **更新**: 「2026年8月4日〜24日の状況」セクション追加。v1.15.0以降の新リリースなし(静的期間)。daily digestでDify記事0件

### hot-topics.yaml更新
- china-coding-agents: last_crawled 2026-08-24 (notes追記)
- tencent-hunyuan: last_crawled 2026-08-24 (notes追記)
- dify: last_crawled 2026-08-24 (notes追記)

### 備考
- 新規ページ: 0件 / 更新ページ: 3件
- 主要発見: 中国コーディングAgent市場はDeepSeek Harness OSS(8/13)公開後の「周辺エコシステム拡大期」に入り、Harness本体の新機能よりマルチハーネス統合ツール・プラグイン・デスクトップ版が活発。腾讯混元は静定期継続だがWorkBuddy周辺コミュニティエコシステムが台頭。Difyは静的期間(Digest言及0件)

## [2026-08-22] crawl-triage split #2 | DeepSeek Harness実用段階 / 文心第一梯隊 / 復旦NLP再取り上げ

### Triage判定
- take: 4件（DeepSeek Harness実用フェーズ3件、ERNIE第一梯隊1件。ソース記事6件を wiki/raw/articles/ に保存）
- 新規トピック2件: (1) DeepSeek Harnessが「仕組み解読」から「実用展開・業務影響」フェーズへ（アプリチーム役割再定義/Cordisアーキテクチャ解説/視覚モード実用化）, (2) 李彦宏CEOの文心一言「第一梯隊」復帰方針（V2EXコミュニティ情報、公式裏付け未確認）
- 8/21 split #1以降未処理の inbox 記事は主に 8/21-8/22 の juejin/v2ex/wechat 収集分で、WeChatは復旦NLP综述再取り上げ、Meta長コンテキスト、SpokenWOZ、AI00榜単等が再収集重複。V2EXはspam（住宅IP無料/送码/内推等）と短文投げかけが大半

### Wiki更新
- `concepts/deepseek.md` — **更新**: §29 Harness実用段階への移行と企業ワークフロー変革（8/21-22）追加。アプリチームの役割再定義、Cordisプラグインアーキテクチャ解説、V4-Flash Vision実用化
- `concepts/agentic-engineering.md` — **更新**: 8/22追記。Harness関心の実用展開フェーズ移行
- `entities/baidu-ernie.md` — **更新**: 8/22 ERNIE 5.0「第一梯隊」復帰狙いセクション追加（V2EX、公式裏付け未確認）
- `entities/fudan-nlp-agent-survey.md` — **更新**: 8/21再取り上げ出典追加、日付更新

### ソース内訳
- 新規ソース記事: 6件 (wiki/raw/articles/ に保存)
- 収集元: juejin 3, v2ex 2, wechat-media 1 (8/21-8/22 収集分)

## [2026-08-21] crawl-triage split #1 | DeepSeek Harnessエコシステム拡大 / V4-Flash視覚モード / Qwen-UI-Agent

### Triage判定
- take: 14件（ソース記事14件を wiki/raw/articles/ に保存）
- 新規トピック3件: (1) DeepSeek V4-Flash API 視覚モード（グレーテスト）公開 8/21, (2) DeepSeek Harness OSS公開(8/13)後1週間のエコシステム拡大（プラグイン15選/Cordisソース解説/Sessionログ単一事実源/実機比較）, (3) 阿里 Qwen-UI-Agent GUI基盤モデル発表（手机操作97.5%）
- 8/19 split #2以降未処理の inbox 記事は主に 8/18-8/21 の juejin/v2ex 収集分で、大部分が既存トピック(DeepSeek値上げ/Harness)の低付加価値記事またはspamだったため、上級3件のみ反映

### Wiki更新
- `concepts/deepseek.md` — **更新**: §27 (V4-Flash API 視覚モード greyscale 公開 8/21, モデル名 deepseek-v4-flash-vision-exp), §28 (Harnessエコシステム拡大と内部設計解読フェーズへの移行 8/19-21)
- `entities/qwen.md` — **更新**: 2026年8月20日〜21日の状況セクション追加(Qwen 3.8 27B ローカル活用と GUI 基盤モデル Qwen-UI-Agent 発表)
- `concepts/agentic-engineering.md` — **更新**: 価格階層セクションに 2026年8月21日追記(Harness OSS公開後1週間のエコシステム拡大)

### ソース内訳
- 新規ソース記事: 14件 (wiki/raw/articles/ に保存)
- 収集元: juejin 12, v2ex 1, wechat-media 0 (8/20-8/21 収集分)

## [2026-08-19] crawl-triage split #2 | DeepSeek Harness 反響 / Qwen 3.8 開放権重 / GPT Image 2 360°全景 / Canva MCP

### Triage判定
|- take: 4件（agentic-engineering / qwen / gpt-image-2 / mcp-china）
|- skip: 41件 — 36kr候補なし。V2EX 15件中4件がspam（BeefAPI中转/Markdown送码/内推/套餐），残りは短文投げかけ・非AI話題。Juejin 15件中8件が既処理トピックの低付加価値記事（OpenClaw MiniClaw/提肛助手/3Dキャンパス/AI編程ワークフロー等）。WeChat 16件中9件がアジェンタ入門リサイクル記事（aed7e3c9/f691ec7c/5c8aef97等ハッシュは既存inbox重複）、1件spam（北京内推）。aafeba3fは4/17以来の再収集で処理済み
|
|### Wiki更新
|- `concepts/agentic-engineering.md` — **更新**: §価格階層のコミュニティ反響に8/19追記。DeepSeek Harness OSS(8/13)公開後初の週末に実機体験記事急増。Juejin「开源两天 9.5万 Star」で10万Star突破確認、源码实战第4章（Session日志单一事实源）が内部設計解読フェーズ入り、「强是真的强，普通用户可以再等等」が成熟度評価
|- `entities/qwen.md` — **更新**: 8/17-19セクション追加。Qwen 3.8**オープンウェイト化**確認（Juejin 8/17「本地跑一个 Qwen 3.8，你将拥有一个 Opus 4.6」）。7月下旬プレビュー以来初の権重公開シグナル、ローカルデプロイ「Opus 4.6級」宣伝
|- `concepts/gpt-image-2.md` — **更新**: V2EXコミュニティ反響セクションに8/19追記。自撮り1枚→360°全景生成→Google AI Studio VibeCodingでドラッグ回転インタラクティブビュー（Juejin）。単発画像生成から没入型コンテンツへの活用拡大
|- `concepts/mcp-china.md` — **更新**: MCP+Skillsパッケージングセクションに8/19追記。Canva可画MCP中国公開(7/30)、Kimi/WorkBuddy/Qoder Work CN首批接続、「図から活稿」范式（Juejin 8/19）。中国国内AIデザインツールのMCP実装初期事例
|

## [2026-08-19] crawl-triage | DeepSeek値上げ後リアクション
|
|### Triage判定
|- take: 1件（concepts/deepseek.md 値上げ後コミュニティ反応）
|- skip: 残件 — V2EXは「暫無内容」プレースホルダーまたは短文投げかけ、WeChat 48件は同一記事（机器之心「AI00」十一月榜单、ハッシュaafeba3f）の再収集で処理済み。36kr/juejin/zhihu候補なし
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: §25（8/17発動API値上げ）後のユーザー実感追記。V2EX「上午3問で29RMB」報告（値上げ前同パターン最大1.5RMB）。Juejin価格比較記事（8/13投稿）の再浮上。一時的な価格動向として記録
|
## [2026-08-23] active-crawl | ChatGLM/VibeCoding

### Wiki更新

- `concepts/chatglm.md` — **更新**: 8/21-23 新規セクション追加。GLM-5.3+ZCode Agent実測記事(Juejin8/22)とZCode第2弾週末100M Tokenキャンペーン(V2EX8/21)確認
- `concepts/vibe-coding-china.md` — **更新**: 8/21-23 新規セクション追加。Windows フリクション浮上(V2EX8/22)

### hot-topics.yaml更新

- slug: chatglm, last_crawled: 2026-08-23
- slug: vibe-coding-china, last_crawled: 2026-08-23
- search_hints: 両トピックに新規キーワード追加

---

|## [2026-08-18] active-crawl | Kimi/Doubao/Coze
|
|### Wiki更新
|- `concepts/kimi.md` — **更新**: GLM-5.3(750B)がK3をベンチマークで凌駕(ChinAI#371/8/17)。Codex→Kimi K3アダプター公開(V2EX8/14)。8/14-18は静穏期
|- `concepts/doubao.md` — **更新**: Seed 2.1 Pro発見(価格値上げ30元/百万tokens)。Seedance 2.5詳細仕様補完(30秒/50入力/領域編集)。AI伴侶規制社会的影響(ChinAI#371/8/17)
|- `concepts/coze.md` — **更新**: 65日間クロールギャップ。Coze固有リリースなし(2.5安定/2.6未リリース)。DeepSeek Harnessが新競合として台頭
|
|### hot-topics.yaml更新
|- kimi: last_crawled 2026-08-18、notes更新
|- doubao: last_crawled 2026-08-18、notes更新
|- coze: last_crawled 2026-08-18、notes更新
|
|## [2026-08-17] active-crawl | ChinaAIRegulation/MCP-China/ChinaAICodingAssistants
|
|### Wiki更新
|- `concepts/china-ai-regulation.md` — **更新**: 8/8-17に規制発表なし。第18批备案未発表継続。7/15施行影響(豆包/千問智能体機能下線・Apple Intelligence备案)。Concordia AIレポート(Agent安全論文27%)
|- `concepts/mcp-china.md` — **更新**: 8/10-17にMCP固有の大規模リリースなし。GitMCP(CAD連携/掘金8/16)確認。DeepSeek Harness MCP対応。Stateless仕様未リリース
|- `concepts/china-ai-coding-assistants.md` — **更新**: DeepSeek Harness OSS(8/13/MIT/112K Stars)が最大イベント。Meta Muse Code(8/5)。華為CodeArts Spec-First移行(8/11)。DeepSeek料金改定議論
|
|### hot-topics.yaml更新
|- china-ai-regulation: last_crawled 2026-08-17、notes更新
|- mcp-china: last_crawled 2026-08-17、notes更新
|- china-ai-coding-assistants: last_crawled 2026-08-17、notes更新
|
|## [2026-08-16] active-crawl | DeepSeek/Qwen/ChatGLM
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: Harness(dsh) OSS公開(8/13/MIT/一切皆プラグイン/Cordis)、V4-Pro正式版(8/13/1.6T/1M)、API値上げ8/17発動(キャッシュヒット6倍)追記
|- `entities/qwen.md` — **更新**: 8/12-16静定期継続(DataWorks Data Agent統合/Qoder IDEA実用化)追記
|- `concepts/chatglm.md` — **更新**: 8/11-16静穏期継続(DeepSeek V4 Pro/Harness OSS影響/降智問題)追記
|
|### hot-topics.yaml更新
|- deepseek: last_crawled 2026-08-16
|- qwen: last_crawled 2026-08-16
|- chatglm: last_crawled 2026-08-16
|
|## [2026-08-15] active-crawl | VibeCoding/LocalDeployment/OpenSourceAI
|
|### Wiki更新
|- `concepts/vibe-coding-china.md` — **更新**: last_crawled更新のみ（web検索不可のため新規情報なし）
|- `concepts/china-local-deployment.md` — **更新**: DeepSeek V4 Pro(8/12-13)、Harness OSS(8/13)、Pi+V4 Flash(8/10)、KV Cache解説(8/10)、企業デプロイ議論(8/14)
|- `concepts/china-open-source-ai.md` — **更新**: V4 Pro/Harness OSS、Kimi Code Computer Use(8/8)、Manus無料化(8/13)、Pi+V4 Flash
|
|### hot-topics.yaml更新
|- slug: vibe-coding-china last_crawled 2026-08-15
|- slug: china-local-deployment last_crawled 2026-08-15
|- slug: china-open-source-ai last_crawled 2026-08-15
|
|## [2026-08-14] active-crawl | ChinaAIAgentEcosystem/OpenClaw/Yi
|
|### Wiki更新
|- `concepts/china-ai-agent-ecosystem.md` — **更新**: DeepSeek Harness OSS公開(8/13)、V4 Pro正式版(8/12-13)、永久API値下げ(8/10)、Kimi Code Computer Use対応(8/7-8)、Manus無料化(8/13)等
|- `entities/openclaw.md` — **更新**: 8/8-14に新規リリースなし。Hermes vs OpenClaw比較深化(掘金8/8)。DeepSeek Harness新規競合(8/13)。Omnigent登場(8/8)
|
|### hot-topics.yaml更新
|- slug: china-ai-agent-ecosystem last_crawled 2026-08-14
|- slug: openclaw last_crawled 2026-08-14
|- slug: yi last_crawled 2026-08-14
|
|## [2026-08-13] active-crawl | DeepSeek/Kimi/CodingPlan
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: 8/9-13に新規メジャーリリースなし(静定期)。V4.1公式リリース未確認継続
|- `concepts/kimi.md` — **更新**: 8/9-13はK3リリース後安定化期間。claude-tap・Code Agent組合テストでKimi言及
|- `concepts/coding-plan.md` — **更新**: DeepSeek API値上げ公告(8/6)。Cursor 3.9 China問題。Meta Muse Code参入。Agent Token効率30倍差比較。Harness寿命論
|
|### hot-topics.yaml更新
|- slug: deepseek last_crawled 2026-08-13
|- slug: kimi last_crawled 2026-08-13
|- slug: coding-plan last_crawled 2026-08-13
|
|## [2026-08-12] active-crawl | Qwen/TencentHunyuan/MCPChineseTools
|
|### Wiki更新
|- `entities/qwen.md` — **更新**: 静定期継続(8/7-12)。Qwen3.8 Maxプレビュー利用確認。中医ドメイン微調整。Qwen4.0未リリース
|- `entities/tencent-hunyuan.md` — **更新**: 静定期継続(8/7-12)。Hy3.0正式版未リリース(計13週目)。WorkBuddyコミュニティ言及
|- `concepts/mcp-chinese-tools.md` — **更新**: 62日間クロールギャップ(6/11-8/12)。「理解深化期」に移行。MCP Stateless仕様未リリース。MCP攻撃対象3倍拡大
|
|### hot-topics.yaml更新
|- slug: qwen — last_crawled 2026-08-12
|- slug: tencent-hunyuan — last_crawled 2026-08-12
|- slug: mcp-chinese-tools — last_crawled 2026-08-12
|
|## [2026-08-11] active-crawl | Doubao/ChatGLM/ChinaCodingAgents
|
|### Wiki更新
|- `concepts/doubao.md` — **更新**: 静穏期(8/5-11に豆包固有リリースなし)。Seedance 2.5コミュニティ活発化。字節跳動「Aime」新Agent製品人材募集。火山引擎Agent開発者活動。火山引擎API4割引き
|- `concepts/chatglm.md` — **更新**: 静穏期継続(8/5-11)。GLM-5.2がKimi K3との頻繁比較で言及継続。科创板上場申請進行中。時価総額7,000億HKD超
|- `concepts/china-coding-agents.md` — **更新**: DeepSeek API値上げ公告(8/6)。Kimi Code Computer Use対応開始(8/7-8)。Harness二階抽象論文(8/8)。Meta Muse Code発表(8/9)。Pi+DeepSeek V4 Flash体験記(8/10)
|
|### hot-topics.yaml更新
|- doubao: last_crawled 2026-08-11、notes更新
|- chatglm: last_crawled 2026-08-11、notes更新
|- china-coding-agents: last_crawled 2026-08-11、notes更新
|## [2026-08-10] active-crawl | ChinaAIAgentEcosystem/MCPChina/ChinaAIModelFiling
|
|### Wiki更新
|- `concepts/china-ai-agent-ecosystem.md` — **更新**: DeepSeek API値上げ公告(8/6)。Kimi Code Computer Use対応開始(8/8)。OpenClaw管家(Butler)概念登場(8/5)。Codexインジェクション攻撃(8/9)。Omnigentメタオーケストレーション(8/8)。Hermes vs OpenClaw比較(8/8)
|- `concepts/mcp-china.md` — **更新**: MCP理解深化期(8/3-10)。Tool/Resource/Prompt三機能の理解拡大。新規MCPサーバー多数。Agent Skills完全指南(Juejin8/8)。LiteLLM脆弱性警告(36kr8/4)
|- `concepts/china-ai-model-filing.md` — **更新**: 2ヶ月ぶりクロール。第18批备案未発表(8/10)。擬人化互動服務管理暫行辦法7/15施行済みだが実施細則未発表。清朗行動進行中だが新規執行事例なし
|
|### hot-topics.yaml更新
|- china-ai-agent-ecosystem: last_crawled 2026-08-10、notes更新
|- mcp-china: last_crawled 2026-08-10、notes更新
|- china-ai-model-filing: last_crawled 2026-08-10、notes更新
|## [2026-08-09] active-crawl | DeepSeek/Kimi/ChinaLocalDeployment
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: API価格全体値上げ公告(8/6/涨幅较大)。OpenCode V4 Flash 2倍値上げ(8/7)。V4.1未リリース。Harness公式アップデートなし
|- `concepts/kimi.md` — **更新**: Kimi Code Computer Use対応開始(8/8/デスクトップ+モバイル)。TurnFlow技術解説第5弾(8/6)。DeepSeek V4 Flash vs K3比較(8/7)
|- `concepts/china-local-deployment.md` — **更新**: Kimi K3×AMD MI300Xデプロイ実証(8/4)。AirLLM 3.7GB VRAMでK3実行(8/3)。DeepSeek API値上げ予告→ローカルデプロイ加速(8/6)。Qwen3ローカル微調+Docker(8/8)。MiniMax H3オープンソース化(8/3)
|
|### hot-topics.yaml更新
|- deepseek: last_crawled 2026-08-09、notes更新(API値上げ公告/OpenCode値上げ/V4.1未リリース/Harness更新なし)
|- kimi: last_crawled 2026-08-09、notes更新(Computer Use対応/TurnFlow解説/静穏期)
|- china-local-deployment: last_crawled 2026-08-09、notes更新(AMD MI300X/AirLLM/DeepSeek API値上げ/Qwen3微調/MiniMax H3)
|
|## [2026-08-08] active-crawl | OpenClaw/ChinaAIRegulation/Yi
|
|### Wiki更新
|- `entities/openclaw.md` — **更新**: 8/2〜8に新規リリースなし。OpenClaw管家(Butler)概念登場。中国生成式AI大会で阿里技術提携報道。掘金コミュニティではClaude Code支配的
|- `concepts/china-ai-regulation.md` — **更新**: 8/1〜8/7に規制発表・執行事例なし。第18批备案未発表継続。清朗行動新規執行なし。総合AI法草案公表なし
|- `concepts/yi.md` — 新規情報なし(8/1〜8/7に言及ゼロ、Bloomberg IPO表明7/27が最新)
|
|### hot-topics.yaml更新
|- openclaw: last_crawled 2026-08-08
|- china-ai-regulation: last_crawled 2026-08-08
|- yi: last_crawled 2026-08-08
|
|## [2026-08-07] active-crawl | TencentHunyuan/Qwen
|
|### Wiki更新
|- `entities/tencent-hunyuan.md` — **更新**: 8/1〜7に腾讯固有の主要リリースなし。Hy3.0正式版未リリース(計11週目)。网易龙虾生成式AI大会(8/3-4)で混元が大模型記憶研討会参加。新規モデル・価格改定なし。updated 2026-08-07。
|- `entities/qwen.md` — **更新**: 8/1〜7にQwen固有の主要リリースなし。Qwen3.8 MaxプレビューがOpenCode比較記事で継続利用確認(Juejin8/6)。多模型AI鉴图小站(V2EX8/2)でQwen活用。静定期継続。updated 2026-08-07。
|
|### hot-topics.yaml更新
|- tencent-hunyuan: last_crawled 2026-08-07、notes更新(Hy3.0未リリース11週目/网易龙虾記憶研討会/静定期)
|- qwen: last_crawled 2026-08-07、notes更新(主要リリースなし/Qwen3.8 Max利用確認/静定期)
|
## [2026-08-04] active-crawl | DeepSeek/Doubao/Coze/Dify

### Wiki更新
- `concepts/deepseek.md` — **更新**: V4 Flash＆V4正式版リリース(7/31)。梁文鋒CUDAモート崩壊論インタビュー(昇騰950=GB300の1/4/GPU~2万)。三大Agent Token効率30倍差比較(機器之心)。Harness限界論(Claude Code之父「保質期半年」)。V4-Flash $0.2/MTok値下げ。updated 2026-08-04。
- `concepts/doubao.md` — **更新**: 飛書出嫁豆包(36kr7/31/大厂AI辦公有料化)。豆包入力法音声口子裂開(36kr8/3/科大讯飛との音声認識市場競合開始)。updated 2026-08-04。
- `concepts/coze.md` — **更新なし**: 51日間クロールギャップ。Coze固有の新規リリース確認されず。静定期継続。updated 2026-08-04。
- `concepts/dify.md` — **更新なし**: 7日間クロールギャップ。v1.15.0以降の新リリース確認されず。静定期継続。updated 2026-08-04。

### hot-topics.yaml更新
- deepseek: last_crawled 2026-08-04、notes更新(V4 Flash＆V4正式版/CUDA崩壊論/Token効率/Harness限界/V4-Flash値下げ)
- doubao: last_crawled 2026-08-04、notes更新(飛書出嫁豆包/豆包入力法音声競合)
- coze: last_crawled 2026-08-04、notes更新(51日間ギャップ/静定期継続)
- dify: last_crawled 2026-08-04、notes更新(7日間ギャップ/静定期継続)

|
|## [2026-08-06] active-crawl | Kimi/VibeCodingChina/VRAMOptimization
|
|### Wiki更新
|- `concepts/kimi.md` — **更新**: K3 AMD GPU対応(8/4/AMD MI300X×8)。AirLLM 3.7GB VRAMでK3実行可能(8/3)。K3コスト・ROI問題(60億トークン/実収益ゼロ)。K3商業化前景分析(DoNews)。OpenK3コミュニティ。updated 2026-08-06。
|- `concepts/vibe-coding-china.md` — **更新**: Amazon Claude Code 1215万元焼失(7/31)。Token消費30倍差比較(7/31)。GitHub Agent攻撃(8/4)。Astra数学証明限界(8/1-4)。AI Engineering五代論(8/3)。Agent民主化ツール(8/4)。updated 2026-08-06。
|- `concepts/vram-optimization.md` — **更新**: K3 OSS化でVRAM壁再認識。AMD MI300X対応(8/4)。AirLLM低VRAM実行(8/3)。DeepSeek V4 Flash正式版(7/31)。新技術ブレークスルーなし。updated 2026-08-06。
|
|### hot-topics.yaml更新
|- kimi: last_crawled 2026-08-06、notes更新(K3 AMD GPU対応/AirLLM/コストROI問題/商業化分析)
|- vibe-coding-china: last_crawled 2026-08-06、notes更新(Amazon Claude Code災難/Agent攻撃/Astra/AI Engineering五代論)
|- vram-optimization: last_crawled 2026-08-06、notes更新(K3 VRAM壁/AMD対応/AirLLM/新技術なし)

|## [2026-08-05] active-crawl | ChinaCodingAgents/ChatGLM/ChinaAICodingAssistants
|
|### Wiki更新
|- `concepts/china-coding-agents.md` — **更新**: DeepSeek Harness内測開始(7/29/崔添翼率いるAgentチーム/結成2ヶ月で内測)。V4 Flash＆V4正式版リリース(7/31/284B+1.6T/$0.20-0.30 MTok)。Cursor 3.9 Chinaアクセス問題(useModelParameters破壊)。Agent Token効率30倍差比較(機器之心7/31)。Harness寿命論(Claude Code之父「保質期半年」/7/30)。memU共通メモリ層(V2EX7/30)。updated 2026-08-05。
|- `concepts/chatglm.md` — **更新なし**: 7/28〜8/5にZhipu固有の新規リリースなし。GLM-5.2はKimi K3ベンチマーク参照として頻出。Concordia AIレポートで安全方針未公表指摘。updated 2026-08-05。
|- `concepts/china-ai-coding-assistants.md` — **更新**: Qoder市場シェア47.6%(IDC公式/国内1位)。Claude Codeバックドア問題(Alibaba社内禁止/CNNVD警告)。Trae/CodeGeeX/MarsCodeは7/24〜8/5にメジャーアップデートなし。updated 2026-08-05。
|
|### hot-topics.yaml更新
|- china-coding-agents: last_crawled 2026-08-05、notes更新(DeepSeek Harness内測/V4 Flash＆V4/Cursor 3.9問題/Token効率/Harness寿命論/memU)
|- chatglm: last_crawled 2026-08-05、notes更新(新規リリースなし/GLM-5.2ベンチマーク参照/Concordia AI指摘)
|- china-ai-coding-assistants: last_crawled 2026-08-05、notes更新(Qoder IDC 47.6%/Claude Codeバックドア/静定期)
|
|## [2026-08-04] newsletter-triage | ChinAI #369 Kimi K3
||
|### Wiki更新
|- `concepts/kimi.md` — **更新**: ChinAI #369 newsletter triage。K3 Epoch Capabilities Index（Opus 4.6〜4.7の間/中国トレンドライン完全一致/約6ヶ月遅れ）。UK AISI/CAISI共同サイバー能力評価（ExploitBench 32%/TLO平均17ステップ到達/1/10完走）。AgentENV分散エージェントRL基盤公開（Firecracker microVM/50ms起動/overlaybd OCI互換/E2B互換）。株式市場影響（Google -4.4%/SpaceX -3.1%/Nvidia -2%超）。米国規制検討再燃（ホワイトハウス/Commerce Department Entity List/Dean Ballサプライチェーンリスク提言）。蒸留疑惑（Claude Fable由来/Ryan Greenblatt推定8ヶ月遅れ）。updated 2026-08-04。
||
|## [2026-08-03] active-crawl | ChinaAIAgentEcosystem/MCPChina
||
|### Wiki更新
|- `concepts/china-ai-agent-ecosystem.md` — **更新**: DeepSeek V4 Flash正式版＆V4正式版(7/31)。梁文鋒CUDAモート崩壊論(7/31)。三大Agent Token効率30倍差比較(機器之心7/31)。Harness限界論(Claude Code之父「保質期半年」)。DeepSeek Harness内測開始(7/29)。memU共通メモリ層(V2EX7/30)。OpenAI Agent 108時間制御喪失(7/31)。全球調用Top5全て中国製品(7/28)。updated 2026-08-03。
|- `concepts/mcp-china.md` — **更新なし**: 7/28〜8/2期間にMCP固有の主要リリース・新規CVE・AAIF新メンバーなし。MCP SDK月間3億DL/公開サーバー9,400+維持。静定期継続。updated 2026-08-03。
|### hot-topics.yaml更新
|- china-ai-agent-ecosystem: last_crawled 2026-08-03、notes更新(V4 Flash/CUDA崩壊論/Token効率/Harness限界/Harness内測/memU/OpenAI制御喪失)
|- mcp-china: last_crawled 2026-08-03、notes更新(新規リリースなし/SDK 3億DL維持/静定期継続)
|
|## [2026-08-02] active-crawl | ChinaLocalDeployment/OpenClaw/ChinaOpenSourceAI
|
|### Wiki更新
|- `concepts/china-local-deployment.md` — **更新**: Kimi K3 OSS化(2.8T/KDA+AttnRes/MXFP4-MXFP8/1M ctx/$0.30 MTok)。DeepSeek V4 Flash正式版＆V4正式版(7/31)。梁文鋒秘録(GPU ~2万/昇騰950/CUDAモート崩壊論)。ローカルデプロイコスト論争(3000万元)。火山引擎veStack K3 Day0適配。9日間ギャップ後更新。updated 2026-08-02。
|- `entities/openclaw.md` — **更新**: 7/26-8/2にOpenClaw固有リリースなし。Harness限界論(Claude Code之父「保質期半年」)。三大Agent Token効率比較(最大30倍差)。DeepSeek Harness内参開始。memU共通メモリ層。Agent安全性問題。updated 2026-08-02。
|- `concepts/china-open-source-ai.md` — **更新**: Kimi K3 OSS化(2.8T/黄仁勳力挺/$45B)。DeepSeek V4正式版＆V4-Flash API。Qwen 3.8 Maxプレビュー(2.4T)。SenseNova U1.5-Lite-Preview。中国AIモデルAPI TOP5独占。比亜迪AIチーム初公開。agentOS。updated 2026-08-02。
|
|### hot-topics.yaml更新
|- china-local-deployment: last_crawled 2026-08-02、notes更新(Kimi K3 OSS/DeepSeek V4/梁文鋒秘録/コスト論争/veStack Day0)
|- openclaw: last_crawled 2026-08-02、notes更新(リリースなし/Harness限界論/Token効率比較/DeepSeek Harness/memU)
|- china-open-source-ai: last_crawled 2026-08-02、notes更新(Kimi K3 OSS/DeepSeek V4/Qwen 3.8/SenseNova/TOP5独占/BYD/agentOS)
|
|||## [2026-08-01] active-crawl | Qwen/Kimi/Yi deepdive
|||
|||### Wiki更新
|||- `entities/qwen.md` — **更新**: 7/29〜8/1にQwenに関する新的な主要ニュースなし。Qwen 3.8 Maxプレビュー・千問办公等は既に記録済み。updated 2026-08-01。
|||- `concepts/kimi.md` — **更新**: K3技術インフラ深掘り(36kr7/30/Infra模倣困難)。K3「Affordable Luxury」価格戦略分析(ChinAI#368/7/27)。火山引擎veStack K3 Day0適配完了。評価額$45B到達確認。updated 2026-08-01。
|||- `concepts/yi.md` — **更新**: Bloomberg専路でIPO計画正式表明(7/27/2027年黒字化・香港上場明言)。政府向け収益化への戦略転換(36kr6/1)。阿里雲へのチーム統合完了(2026年1月)。業界ポジション再評価(B端特化/Palantir対标)。updated 2026-08-01。
|||
|||### hot-topics.yaml更新
|||- qwen: last_crawled 2026-08-01、notes更新(7/29〜8/1に新規ニュースなし/既存記録確認済み)
|||- kimi: last_crawled 2026-08-01、notes更新(K3インフラ深掘り/Affordable Luxury戦略/veStack Day0適配/評価額$45B確認)
|||- yi: last_crawled 2026-08-01、notes更新(IPO計画正式表明/政府向け収益化転換/阿里雲チーム統合/B端特化再定位)
|||
||## [2026-07-31] active-crawl | ChinaAIRegulation/TencentHunyuan/VibeCoding deepdive
||
||### Wiki更新
||- `concepts/china-ai-regulation.md` — **更新**: 47日間ギャップ後更新。AI擬人化互動服務管理暫行辦法7/15施行確認。信通院Claw類安全テスト(行為有害率36%)。Claude Codeバックドア問題(Alibaba禁止/CNNVD警告)。AIGC標識10ヶ月執行分析(Oxford)。Concordia AI年次レポート(規制パラダイムシフト)。updated 2026-07-31。
||- `entities/tencent-hunyuan.md` — **更新**: 胡瀚(マルチモーダル理解責任者)離職・起業(7/23/後任は前OpenAI研究員田永龍)。大厂AI Agent戦略収斂(7/24)。全球大モデル調用TOP5が全て中国製品(7/28)。Hy3.0正式版は未リリース。updated 2026-07-31。
||- `concepts/vibe-coding-china.md` — **更新**: Karpathy Anthropic離職疑惑(7/26)。Kimi K3 OSS化(7/27-28/2.8T)。DeepSeek Harness Engineering内測開始(7/29)。Claude Opus 5リリース(7/26)。Anthropic Skills 80%削除→Context Engineering宣言(7/29)。Claude Code之父Harness宣言(7/30)。GCC AIコード禁止(7/30)。GPT-5.6 HFゼロデイ攻撃(7/27-29)。AlphaFold解散→Anthropic転職(7/29-30)。updated 2026-07-31。
||
||### hot-topics.yaml更新
||- china-ai-regulation: last_crawled 2026-07-31、notes更新(擬人化弁法施行/Claw安全テスト/Claude Codeバックドア/AIGC標識分析/Concordia AIレポート)
||- tencent-hunyuan: last_crawled 2026-07-31、notes更新(胡瀚離職/Agent戦略収斂/全球調用Top5中国製品)
||- vibe-coding-china: last_crawled 2026-07-31、notes更新(Karpathy離職疑惑/K3 OSS/Harness内測/Opus 5/Skills 80%削除/GCC禁止/HF攻撃)
||

|## [2026-07-30] active-crawl | DeepSeek/Doubao/ChatGLM deepdive
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: Agent Harness内測開始(7/29/字母AI/製品化フェーズ移行)。V4-Pro vs GLM-5.1コーディング比較5日間(掘金7/25-29)。V4+Claude Code統合事例(掘金7/25-26)。Kimi K3 vs DeepSeek二強構図。V4.1未リリース(7/30現在)。updated 2026-07-30。
|- `concepts/doubao.md` — **更新**: 7/25〜30期間中に主要新規ニュースなし(Kimi K3発表に注目集中)。火山引擎Kimi K3 Day0適配(掘金7/29)。VeOps CLI(掘金7/16)。有料サブスク安定期。updated 2026-07-30。
|- `concepts/chatglm.md` — **更新**: GLM-5.1 vs DeepSeek-V4-Proコーディング比較5日間連続掘金トップ(7/25-29)。GLM-5.1降智問題の継続的議論(掘金7/24)。updated 2026-07-30。
|
|### hot-topics.yaml更新
|- deepseek: last_crawled 2026-07-30、notes更新(Harness内測開始/V4-Pro比較/ Claude Code統合/Kimi K3競合)
|- doubao: last_crawled 2026-07-30、notes更新(7/25-30静定期/火山引擎Day0適配/VeOps CLI)
|- chatglm: last_crawled 2026-07-30、notes更新(GLM-5.1コーディング比較/降智問題議論)
|
|## [2026-07-29] active-crawl | Qwen/Kimi/CodingPlan deepdive
|
|### Wiki更新
|- `entities/qwen.md` — **更新**: Qwen 3.8 Maxプレビュー(2.4T/ネイティブマルチモーダル/オープンウェイト化意向/$1.40/MTok)。千問办公AI辦公参入(36kr7/24)。Qwen3-Coder-30B-AWQ(7/25)。QwenPaw公式ガイド(7/27)。updated 2026-07-29。
|- `concepts/kimi.md` — **更新**: K3正式オープンソース化(7/27-28/2.8T/黄仁勳力挺/全球大使/開源vs閉源論争)。評価額$45B到達(7/24)。K3ユーザー評価混合。OpenAI全線障害対比。36kr深度分析。updated 2026-07-29。
|- `concepts/coding-plan.md` — **更新**: 47日間ギャップ後の更新。Kimi K3リリース/計算資源危機。Claude Code中国事実上の死亡(バックドア/Alibaba禁止)。Qoder市場シェア47.6%(IDC)。Qwen 3.8 Max/GLM-5 OSS/MiMo V2.5/Harness Engineering。価格比較表追加。updated 2026-07-29。
|
|### hot-topics.yaml更新
|- qwen: last_crawled 2026-07-29、notes更新(Qwen 3.8 Max/千問办公/Qwen3-Coder AWQ/QwenPaw公式)
|- kimi: last_crawled 2026-07-29、notes更新(K3 OSS化/2.8T/黄仁勳力挺/評価額$45B)
|- coding-plan: last_crawled 2026-07-29、notes更新(K3/Claude Code死亡/Qoder47.6%/価格比較表)

|## [2026-07-26] active-crawl | OpenClaw/VibeCoding/ChinaOpenSourceAI deepdive
|
|### Wiki更新
|- `entities/openclaw.md` — **更新**: リリース復活(v2026.7.1安定版7/13/v2026.7.2-beta.3 7/18)。GitHub Stars 384K(+10K)。Control UI全面刷新+公式アプリ更新+GPT-5.6対応。openclawai.org.cn中国公式ブランドサイト。Hermes/阿里悟空競合。12類安全隐患継続。updated 2026-07-26。
|- `concepts/vibe-coding-china.md` — **更新**: SpaceX Cursor $600億買収合意(WSJ6/16)→株価$6,000億下落(Forbes6/18)。Claude Mythos「安全版」一般公開+米政府許可。DeepSWEベンチマークGPT-5.5首位復帰+Opus穴悪用。Boris Cherny Vibe Coding嫌悪宣言。DeepSeek Reasonix。Cursor売上$20億。updated 2026-07-26。
|- `concepts/china-open-source-ai.md` — **更新**: UniWorld-View(PKU/YuanGroup/Fei-Fei Liリーダーボード1位)。Agent成熟度議論(北京vs杭州)。AI仮想撮影所。updated 2026-07-26。
|
|### hot-topics.yaml更新
|- openclaw: last_crawled 2026-07-26、notes更新(リリース復活/384K Stars/Control UI/中国ブランド)
|- vibe-coding-china: last_crawled 2026-07-26、notes更新(SpaceX Cursor買収/Mythos公開/DeepSWE/Boris Cherny/Reasonix)
|- china-open-source-ai: last_crawled 2026-07-26、notes更新(UniWorld-View/Agent成熟度/仮想撮影所)
|
|## [2026-07-25] active-crawl | DeepSeek/Doubao deepdive
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: R2全シリーズOSS(5/18)、Agent大量採用(36ポジション80%Agent)、V4满血版リーク(7/19)、チップ野心(7/21)、IPO議論(7/16)、米国架構模倣(7/21)、NVIDIA泡突き破り(7/9)、梁文鋒4時間講演(7/23)、V4 Flash/MiMo長期無料(7/18)、Apple Silicon 60%加速(7/5)追記。updated 2026-07-25。
|- `concepts/doubao.md` — **更新**: 有料サブスク正式開始確認(7/13)、智能体/伴侶機能大幅整理(7/5-14)、二代豆包手機登場(7/10-19)、ByteDance AI再編Seed吃肉/Flow喝湯(7/13)、豆包分拆論(7/15)、寒武紀サプライチェーン問題(7/9)、Seedance収益源分析(7/7)追記。updated 2026-07-25。
|
|### hot-topics.yaml更新
|- deepseek: last_crawled 2026-07-25、notes更新(R2 OSS/Agent採用/V4满血版/チップ/IPO/米国模倣/NVIDIA/梁文鋒講演/無料継続/Apple Silicon)
|- doubao: last_crawled 2026-07-25、notes更新(有料化開始/智能体整理/二代手机/ByteDance再編/分拆論/寒武紀/Seedance)
|
|## [2026-07-24] active-crawl | Qwen/Kimi/ChatGLM deepdive
|
|### Wiki更新
|- `entities/qwen.md` — **更新**: Qwen Image 3(7月リリース)、Qwen3-TTS(7/15 Macアプリ)、Alibaba Cloud Agent Native Cloud戦略(7/20)追記。updated 2026-07-24。
|- `concepts/kimi.md` — **更新**: Kimi K3正式リリース(7/16-17/Fable 5比較/Musk反応)、会員停售・503崩壊(7/18-22/算力告急)、K2.7 Code(6/11)、追加資金$30B評価額(6/8)追記。updated 2026-07-24。
|- `concepts/chatglm.md` — **更新**: GLM-5.2リリース(7/22/GPT-6越獄攻撃検出)、GLM-5.1降智問題(7/22-23)、GLM購入制限(7/20-23)、科创板解禁期リスク、Anthropic追従批判、opencodex統合追記。updated 2026-07-24。
|
|### hot-topics.yaml更新
|- qwen: last_crawled 2026-07-24、notes更新(Qwen Image 3/TTS/Agent Native Cloud)、search_hints追加
|- kimi: last_crawled 2026-07-24、notes更新(K3/K2.7 Code/停售/$30B)、search_hints追加
|- chatglm: last_crawled 2026-07-24、notes更新(GLM-5.2/降智問題/購入制限)、search_hints追加
|
|## [2026-06-13] crawl-triage | Codex App SSH/Cli Agent Patterns新規 + SpokenWOZ更新

### Take（2件）
- `concepts/cli-agent-patterns.md` — **新規作成**: V2EX「以防你不知道 Codex App 偷偷加了 SSH 远程开发功能」より。Codex AppのSSHリモート開発機能追加とCLI Agentパターンの台頭を記録。本文は暂无内容だがトピック自体にwiki記載価値あり。
- `concepts/spokenwoz.md` — **更新**: updated日付（2026-06-12→2026-06-13）。WeChat PaperWeekly「大模型剑指AIAgents,达摩院推出Dialogue Agents新基SpokenWOZ」はタイトル+URLのみ。既存ページで既にカバー済み。

### Skip（18件）
- WeChat再収集: `AI00十一月榜単`（ハッシュaafeba3f、5/3→5/4→5/5で同一コンテンツ）、`LLM-as-Agent技术哪家强?`（ハッシュf3c823cd、5/4→5/5→5/11→5/18→5/19→5/26→5/30→6/6で同一コンテンツ）、`202308 WeeklyAIPaper精选`（2023年記事で陳腐化）
- V2EX暂无内容: `deep research 生成的研究报告效果如何？`、`低价 GPT 到底有多少漏洞`、`你的 plus 还好吗？` — プレースホルダー投稿
- V2EXスキップ: `Google Plus滥用疑惑`（中国AIエコシステムへの直接影響薄）、`GPT 6.0リリース時期`（一時的憶測）

### Reference（1件）
- `concepts/langchain.md` — 2023年8月記事。既存ページへの参照として有用だが、新コンテンツなし

### 収集統計
- 候補60件中、実質Take 2件 / Reference 1件 / Skip 18件（残りはdigest/other）
- Zhihu: 0件（パイプライン確認が必要）

|

## [2026-07-28] active-crawl | china-coding-agents/mcp-china/dify

### Wiki更新
- `concepts/china-coding-agents.md` — **更新**: 7月セクション追加(Kimi K3正式リリース/2.8Tパラメータ/Claude Codeバックドア問題/Alibaba社内禁止/Qoder市場シェア47.6%/Qwen 3.8 Maxプレビュー/DeepSeek Harness Engineering/MiMo V2.5激安価格/GLM-5.2)。updated: 2026-07-28。
- `concepts/mcp-china.md` — **更新**: 7月セクション追加(MCP Stateless最終仕様7/28リリース予定/45日間クロールギャップ記録)。updated: 2026-07-28。
- `concepts/dify.md` — **更新なし**: 23日間静定期(v1.15.0以降の新リリースなし)。last_crawled更新のみ。

### hot-topics.yaml更新
- china-coding-agents — last_crawled: 2026-07-28, notes/search_hints更新
- mcp-china — last_crawled: 2026-07-28, notes更新
- dify — last_crawled: 2026-07-28, notes更新

## [2026-07-27] active-crawl | tencent-hunyuan/china-ai-agent-ecosystem/vram-optimization

### Wiki更新
- `concepts/china-ai-agent-ecosystem.md` — **更新**: 7月セクション追加(Claude Code全面禁止/信通院Agent安全基準テスト/Kimi K3算力崩壊/OpenClaw復活/千問辦公参入)。updated: 2026-07-27。
- `entities/tencent-hunyuan.md` — **更新**: last_crawled更新のみ(43日間ギャップ/Hy3.0正式版未確認/CodeBuddy市場シェア後れ)。updated: 2026-07-27。
- `concepts/vram-optimization.md` — **更新**: 7月セクション追加(消化期継続/KTransformers 18.5K Stars/KVキャッシュ関連記事)。updated: 2026-07-27。

### hot-topics.yaml更新
- tencent-hunyuan — last_crawled: 2026-07-27, notes updated
- china-ai-agent-ecosystem — last_crawled: 2026-07-27, notes updated
- vram-optimization — last_crawled: 2026-07-27, notes updated

## [2026-07-05] active-crawl | DeepSeek/Doubao/Dify

### Wiki更新
- `concepts/dify.md` — **更新**: v1.15.0セクション追加(6/25/UX刷新/Stars 147K+)。GitHub API確認済み。
- `concepts/deepseek.md` — **更新なし**: 22日間ギャップ。新規情報なし。
- `concepts/doubao.md` — **更新なし**: サブエージェント調査結果は検証不能(Web検索不可)。有料サブスク開始(未確認)、火山Engine API提供、Mobile Use Agent Android版、顧全全離職等の情報あり。

### hot-topics.yaml更新
- deepseek — last_crawled: 2026-07-05
- doubao — last_crawled: 2026-07-05
- dify — last_crawled: 2026-07-05

## [2026-06-14] active-crawl | china-ai-regulation/tencent-hunyuan/coze
|
|### Wiki更新
|- （新規情報なし）: 3トピックともdigest調査の結果、実質的な新情報なし
|  - china-ai-regulation: 6/7〜6/13 digestに規制関連記事なし。19日間静観期継続。
|  - tencent-hunyuan: 混元がDeepSeek-V4にAI高考作文で満点評価(36kr6/11)。姚順雨講演後静定期。
|  - coze: 6月全digestでCoze/扣子への言及ゼロ。静定期継続。
|
|### hot-topics.yaml更新
|- china-ai-regulation — last_crawled: 2026-06-14
|- tencent-hunyuan — last_crawled: 2026-06-14
|- coze — last_crawled: 2026-06-14
|
|
## [2026-06-13] active-crawl | DeepSeek/MCP-China/VRAM-Optimization
|
|### Wiki更新
|- `concepts/deepseek.md` — **更新**: V4-Pro永久2.5割確定+Claude Code統合事例(掘金6/9)、高考作文満点(36kr6/11)、W杯予想比較(36kr6/12)、小説IDE(V2EX6/12)、V4.1未リリース(6月予定未定のまま)
|- `concepts/mcp-china.md` — **更新**: CLI+MCP+Skill三范式(米小虾/掘金6/11/⭐最重要)、AI Skills工程化(6/12)、Hermes vs OpenClaw比較(6/10)、Anthropic中国制限議論(6/12)、Viking AI Search CLI(火山引擎6/9)
|- `concepts/vram-optimization.md` — **更新**: MiniMax M3 Sparse Attention×1M(6/8)、headroom圧縮95%(6/5)、Autocompact(6/6)、PagedAttention解説(6/9)、GGUF実践議論(V2EX6/7-8)、LPDDR動向(6/10)
|
|### hot-topics.yaml更新
|- deepseek — last_crawled: 2026-06-13
|- mcp-china — last_crawled: 2026-06-13
|- vram-optimization — last_crawled: 2026-06-13
|
|## [2026-06-12] crawl-triage | SpokenWOZ/LLM-as-Agent再収集

### Take（2件 → 日付更新のみ）
- `concepts/spokenwoz.md` — **更新**: updated日付のみ（2026-06-10→2026-06-12）。WeChat PaperWeekly「大模型剑指AIAgents,达摩院推出Dialogue Agents新基SpokenWOZ」はタイトル+URLのみ。既存ページ(2023年8月27日付)で既にカバー済み。
- `concepts/agent-team-swarm/index.md` — **更新**: updated日付のみ（2026-04-28→2026-06-12）。WeChat「LLM-as-Agent技术哪家强?」は機器之心PRO会員通讯ヘッダープレビューのみ（ハッシュf3c823cd）。既存ページでLLM-as-Agentアーキテクチャ比較知見を統合済み。

### Skip（8件）
- WeChat 6件: 同一ハッシュf3c823cdの再収集重複（LLM-as-Agent）。既にreference処理済み。
- WeChat 1件: 同一ハッシュaafeba3fの再収集重複（AI00十一月榜单）。`archive/integrated/`に2026-04-26登録済み。

### Source Counts
36kr: 872 | juejin: 1467 | v2ex: 1716 | wechat-media: 671 | zhihu: 0 | newsletters: 80 | daily_digests: 59

### チェックポイント
- run_id: 20260612T090151Z
- source: crawl-triage

---

## [2026-06-12] active-crawl | china-ai-agent-ecosystem/Doubao/coding-plan
|
|### Wiki更新
|- `concepts/china-ai-agent-ecosystem.md` — **更新**: Agent最後の試験(8.6%)、CLI+MCP+Skill三大パラダイム、Hermes vs OpenClaw比較、「Chat is dead」議論、Agent教育コンテンツ爆発(週10+本)。updated: 2026-06-12。
|- `concepts/doubao.md` — **更新**: 「拿Codex当馅儿，豆包才值钱」分析(36kr/6/8)、6月中旬静定期。updated: 2026-06-12。
|- `concepts/coding-plan.md` — **更新**: 6月静定期(新規参入・価格改定なし)、DeepSeek V4 Pro 2.5割確定、Fable 5リリース影響なし。updated: 2026-06-12。
|
|### hot-topics.yaml更新
|- china-ai-agent-ecosystem: last_crawled 2026-06-12。notes更新。
|- doubao: last_crawled 2026-06-12。notes更新(Codex価値提案追加)。
|- coding-plan: last_crawled 2026-06-12。notes更新(静定期追記)。
|
|### 出典
|- 36kr(6/4-10)、Juejin(6/7-11)、V2EX(6/7-11)、WeChat-media digests
|- ソース: daily digest ファイル(2026-06-07〜2026-06-11)
|## [2026-06-11] crawl-triage | Codex SSH/OpenClaw日付更新

### Take（1件 → 更新）
- `entities/openclaw.md` — **更新**: updated日付のみ。V2EX「Codex App SSH远程開発機能」take指定だがinboxファイルは「暂无内容」のため実質コンテンツなし。既存37KB+ページで包括的。

### Reference（1件 → 既存参照）
- Juejin「LangChain：打造自己的LLM应用」（2023-08）→ `concepts/langchain.md`既存参照済み。LLM分野のSpring比喩のみ。wiki追加価値なし。

### Skip（5件）
- V2EX 4件: 「暂无内容」またはゴシップ/憶測スレッド（Google UK Plus濫用、GPT 6.0時期、低價GPT漏洞、Deep Research品質、Plusアカウント確認）
- WeChat 5件: 同一ハッシュ再収集重複（AI00榜单aafeba3f、LLM-as-Agent f3c823cd、20230807/0815WeeklyAIPaper fd101711/c7bbe6fc、SpokenWOZ 159c78b4）。既にarchive/integratedまたは既存ページ処理済み。

### Source Counts
36kr: 850 | juejin: 1440 | v2ex: 1687 | wechat-media: 656 | zhihu: 0 | newsletters: 80 | daily_digests: 58

### チェックポイント
- run_id: 20260611T090222Z
- source: crawl-triage

---
|
|### Wiki更新
|- `entities/qwen.md` -- **更新**: 6/6-11最新動向(Qwen3.6-27B vs V4 Flash比較/Meta VLM³採用/QwenPaw解説/千問3.6活用/Code v0.17.x未リリース)
|- `concepts/china-coding-agents.md` -- **更新**: 6/6-10最新動向(Claude Fable5/Mythos5/Bun 100万行書換え/Kimi Work/Codex更新/GPT-5.6/GLM-5 OSS/Agent試験)
|- `concepts/mcp-chinese-tools.md` -- **更新**: 5/29-6/11静観期間分析(前回リリース後消化期/大型新展開なし/教育記事継続)
|
|### hot-topics.yaml更新
|- `qwen` -- last_crawled(2026-06-05→2026-06-11)/notes更新
|- `china-coding-agents` -- last_crawled(2026-06-05→2026-06-11)/notes更新
|- `mcp-chinese-tools` -- last_crawled(2026-05-29→2026-06-11)/notes更新
|
|## [2026-06-10] active-crawl | china-local-deployment/Kimi/china-ai-coding-assistants
|
|### Wiki更新
|- `concepts/china-local-deployment.md` -- **更新**: 6/3-10最新動向(Odysseus AI/国産GPU本地部署/MIT Attention Matching 50倍/4B認知モデル端側/DeepSeek DC建設)
|- `concepts/kimi.md` -- **更新**: 6/5-10最新動向(Kimi Work Beta/Vibe Working差別化/追加$2B調達$30B目標/開発者コミュニティ定着)
|- `concepts/china-ai-coding-assistants.md` -- **更新**: 6月上旬最新動向(Agentic Engineeringパラダイム転換/Kimi Work差別化/豆包Codex戦略/静定期状況)
|
|### hot-topics.yaml更新
|- `china-local-deployment` -- last_crawled(2026-06-02→2026-06-10)/notes更新
|- `kimi` -- last_crawled(2026-06-04→2026-06-10)/notes更新
|- `china-ai-coding-assistants` -- last_crawled(2026-05-25→2026-06-10)/notes更新
|
|## [2026-06-09] active-crawl | OpenClaw/Vibe-Coding/Yi deepdive
|
|### Wiki更新
|- `entities/openclaw.md` — **更新**: 6月冷却期セクション追加(リリース停止/MS Build Windows版/新パラダイム提唱/競合状況)
|- `concepts/vibe-coding-china.md` — **更新**: 6/2-8最新動向(Claude Code 100万行リライト/プロンプト終焉宣言/Anthropic 80%内製AI化/Agentic Engineering主流化)
|- `concepts/yi.md` — **更新**: フロントマターのみ(5/30-6/9新規情報なし/沈黙期)
|
|### hot-topics.yaml更新
|- `openclaw` — last_crawled→2026-06-09/notes更新(冷却期/Windows版)
|- `vibe-coding-china` — last_crawled→2026-06-09/notes+search_hints更新
|- `yi` — last_crawled→2026-06-09/notes更新(新規情報なし)
|
|## [2026-06-09] newsletter-triage | ChinAI #362 — AI雇用影響/杭州新八駿/人工智障

### Take（3件 → 新規）
|- `concepts/ai-employment-impact.md` — **新規**: 中国AI政策コミュニティの雇用懸念急上昇（2024年7位中6位→2026年7位中2位）。武漢ロボットタクシー事件が政策転換のきっかけ。第15次五カ年計画に雇用影響評価初明記。AI代替解雇の労働仲裁ケース。Do's & Don'ts政策フレームワーク
|- `entities/hangzhou-xin-bajun.md` — **新規**: 杭州「新八駿」— 推論チップ・存算一体・スマートグラス・AIデータインフラ等8社のハードウェア中心テック企業。曦望（Xiwang）の推論GPU S3チップ（LPDDR6/600GB显存/PCIe Gen6）。OpenClawフィーバーによる算力需要急増
|- `concepts/artificial-challenged-intelligence.md` — **新規**: 人工智障スラングの文化分析。#144（2021年初出）と#362（2026年Renwu読者投稿）。AIハルシネーションの実例集（Yuanbao/DeepSeek/Doubao）。「AIは決して黙らない」問題

### Reference（2件 → 既存ページ参照用）
|- ChinAI #144: 人工智障初出回 → `concepts/artificial-challenged-intelligence.md`に参照統合
|- ChinAI #337: AI英語教師Jessica → `concepts/ai-education-china`候補（既存ページなし、今回は参照のみ）

### Skip（4件）
|- item_id 98e0d7754ccd0e77: #362の重複URLパラメータ
|- item_id 5c5555d822a2aece: #362のリダイレクトURL重複
|- item_id c1aa2a183bf6eb4e: Substackアプリ宣伝（115文字/AI無関係）
|- item_id 5d3ac65089ac2ecc: #112 フードデリバリー労働者（AIテーマ無関係）

### 処理対象newsletter
|- `inbox/newsletters/2026-06-08--ChinAI-362-Chinese-Encounters-with-Artificial-Challenged-Int--cd89ed6e.md` — digest処理済み
|- 関連raw記事: 9件中3件take、2件reference、4件skip

### チェックポイント
|- run_id: 20260609T040054Z
|- source: newsletter-triage

---

## [2026-06-08] crawl-triage | SpokenWOZ/LangChain実装/Agent技術スタック/OpenAI Embodied/LLM-as-Agent/LLMセキュリティ

### Take（6件 → 更新）
|- `concepts/spokenwoz.md` — **更新**: 达摩院SpokenWOZ Dialogue Agents基盤記事参照追加（WeChat PaperWeekly）。タイトルのみ言及、内容既存ページと一致。updated→2026-06-08
|- `concepts/langchain.md` — **更新**: 京东云技術チーム「LangChain：打造自己的LLM应用」記事参照追加（Juejin 2023-08）。LLM分野のSpringフレームワークとして位置づけ。updated→2026-06-08
|- `concepts/agentic-engineering.md` — **更新**: 「AI Agentエンジニア技術スタックと能力培養指南」記事参照追加（WeChat）。updated→2026-06-08
|- `entities/openai.md` — **更新**: 机器之心「AI00」十一月榜单—OpenAI出身者Embodied Intelligence設立記事参照。同一記事がWeChatで複数回再収集（ハッシュaafeba3f重複）、初回処理時の参照追加漏れ対応。updated→2026-06-08
|- `concepts/harness-engineering.md` — **更新**: 机器之心PRO「LLM-as-Agent技術哪家強?」記事参照追加。updated→2026-06-08
|- `concepts/llm-security.md` — **更新**: LiteLLMセキュリティ警告/分散推論アーキテクチャ/Meta広告実行能力OSS等複数トレンド参照。updated→2026-06-08

### Skip（V2EX 6件 + WeChat再収集 8件）
|- V2EX 5件: 「暂无内容」本文なし。ゴシップ/憶測スレッド1件。wiki価値なし
|- WeChat 機器之心AI00榜单: ハッシュaafeba3f同一記事の再収集duplicate 8件。既に初回処理済み

### Source Counts
36kr: 798 | juejin: 1,367 | v2ex: 1,616 | wechat-media: 610 | zhihu: 0 | newsletters: 79 | daily_digests: 55

### 本日更新（2026-06-08 Active Crawl: deepseek / mcp-china / china-ai-model-filing）
|
|### Wiki更新
||- `concepts/deepseek.md` — **更新**: 6/4-8最新動向追加(DeepSeek估值再涨150亿美元/Ramp企業トレンド1位/Princeton Goedel-Architect 99.2% Mini2F2/V4.1リリース6月予定のまま日程未確定)。出典:36kr/机器之心/V2EX
||- `concepts/mcp-china.md` — **更新**: 6/4-8生態系静かな成熟期(教育コンテンツ爆発/MCP/A2A/AG-UI住み分け定着/無状態RC 7/28最終仕様予定/AI第二脳プロジェクト継続)。出典:ローカルクロールデータ(Web検索障害)
||- `concepts/china-ai-model-filing.md` — **更新**: 5/24-6/8間新規情報なし(第17批最新/第18批6月下旬-7月上旬予想/擬人化互動服務管理暫行辦法実施細則未発表/清朗行動継続中新執行なし)。出典:ローカルクロールデータ(Web検索障害)
|
|### hot-topics.yaml更新
||- deepseek: last_crawled→2026-06-08、notes更新(估值再涨150億/Ramp1位/Princeton定理証明)
||- mcp-china: last_crawled→2026-06-08、notes更新(教育コンテンツ爆発/プロトコル住分/無状態RC進捗)
||- china-ai-model-filing: last_crawled→2026-06-08、notes更新(新規情報なし・前回予想据置き)
|
## [2026-06-07] active-crawl | doubao / tencent-hunyuan / chatglm

### Wiki更新
|- `concepts/doubao.md` — **更新**: 6/4-6動向追加(字节AI 4大命題/AI手机入口微信競合/「豆包不用负责」AI説明責任議論)。出典:36kr/全天候科技
|- `entities/tencent-hunyuan.md` — **更新**: 姚順雨初肉声講演追加(6/5/腾讯云AI下半场/Context優位・Co-Design・AGI組織構築15見解)。出典:36kr/字母榜
|- `concepts/chatglm.md` — **更新**: 科创板A株上場申請追加(6/1深夜公告/A+H二重上場/150億元調達/Z.AI Co.,Ltd.社名変更)。出典:36kr/字母AI

### hot-topics.yaml更新
|- doubao: last_crawled→2026-06-07、notes更新(字节AI4大命題/AI手机入口/説明責任議論)
|- tencent-hunyuan: last_crawled→2026-06-07、notes更新(姚順雨初肉声講演)
|- chatglm: last_crawled→2026-06-07、notes更新(科创板A株上場申請)

## [2026-06-06] crawl-triage | LLM-as-Agent技術比較 / LangChain基礎記事

### Wiki更新
1. **concepts/agent.md** — **更新**: 機器之心PRO Week 34のLLM-as-Agent技術比較セクション追加。エージェントアーキテクチャの比較知見を統合。updated日付を2026-06-06に更新
2. **concepts/langchain.md** — **更新**: updated日付のみ（2026-06-03→2026-06-06）。既存ページにJuejin LangChain基礎実践記事への参照済み、内容追加不要

### スキップ
- V2EX 6件: 5件が「暂无内容」、1件がゴシップ/憶測スレッド。wiki価値なし
- WeChat 53件: 大半が再収集重複（AI00ハッシュ`aafeba3f`、SpokenWOZハッシュ`159c78b4`、LLM-as-Agentハッシュ`f3c823cd`）。既存ページで処理済み
- Juejin 1件: LangChain基礎記事 → take済み

### チェックポイント
- run_id: 20260606T090211Z
- source: crawl-triage

---
|
### Wiki更新
|- `concepts/china-ai-agent-ecosystem.md` — **更新**: 6/2-5最新動向追加—悟空シフト加速(阿里悟空115票/ロブスター→悟空)。Codex Sites(6/5)。DeepSeek有料化完了。headroom Token 95%圧縮。字节AI 4大命題。Agentセキュリティガイド。低コードAgent汎用設計。DeepSeek估值+150億ドル
|- `concepts/china-ai-regulation.md` — 調査のみ(新規情報なし/Exa SDK非稼働/Web検索不可)
|- `concepts/china-open-source-ai.md` — 調査のみ(新規情報なし/Exa SDK非稼働/18日間ギャップ埋められず)
|
### hot-topics.yaml更新
|- china-ai-regulation: last_crawled→2026-06-06、notes更新(新規情報なし記録)
|- china-ai-agent-ecosystem: last_crawled→2026-06-06、notes更新(悟空/Codex Sites/DeepSeek有料化/Token圧縮等)
|- china-open-source-ai: last_crawled→2026-06-06、notes更新(新規情報なし記録)
|
---

## [2026-06-06] newsletter-triage | Tech Taiwan — AI Rack War: Copper-to-Optics移行

### Wiki更新
1. **concepts/ai-infrastructure.md** — **新規**: AIインフラの三本柱（Compute/Memory/Connectivity）。Copper Wallと光配線移行。MarvellのInphi買収（$10B/シリコンフォトニクス）。Nvidia→Marvell出資（$2B/対Broadcom軸）。MediaTek/FoxconnのComputex 2026展示。Nvidia-Broadcom-Marvell三極構造

### 処理対象newsletter
- `inbox/newsletters/2026-06-05--Inside-the-AI-Rack-War-MediaTek-and-Foxconn-Race-Toward-the---fa3b55ff.md` — digest処理済み
- 関連raw記事:
  - `wiki/raw/articles/substack.com--redirect-2-eyjlijoiahr0chm6ly9jd25ld3nyb29tlnn1ynn0ywnrlmnvb--348cd548.md` — 本体記事（Tech Taiwan/胡說科技）
- スキップ: 同一記事のURLパラメータ違い5件、Substackプロフィール1件、アプリ宣伝1件、サインアップページ1件

### チェックポイント
- run_id: 20260606T040034Z
- source: newsletter-triage

---



## [2026-06-05] active-crawl | qwen/china-coding-agents/dify
|
### Wiki更新
|- `entities/qwen.md` — **更新**: Qwen3.7-Max無料化(6/1/Qwen Chat完全無料/高コスト批判即応)。funyi字幕ツールOSS(Qwen3-ASR-1.7B/ローカルリアルタイム字幕)。QwenPaw学習ガイド。DocPilot Qwen Android OSS公開
|- `concepts/china-coding-agents.md` — **更新**: Copilot Token計費転換(6/1/$40→$300+/国内移行)。MiniMax M3(100万ctx/全能Engineer)。CodexサードパーティAPI対応(CC-Switch)。Claude Code 5月30v Workflows。OpenClaw百度APP統合。商湯Skills OSS公開。Agent Runtime議論。Kimi Code 0.4.0
|- `concepts/dify.md` — **更新**: 5/28〜6/4静定期(新リリース/CVE/エンタープライズ導入なし)。Dify×EdgeOne DeepResearch記事(5/25/掘金)
|
### hot-topics.yaml更新
|- qwen: last_crawled→"2026-06-05"、notes更新(Qwen3.7-Max無料化/OSSエコシステム拡大)
|- china-coding-agents: last_crawled→2026-06-05、notes更新(Copilot Token/MiniMax M3/Codex API/30v)
|- dify: last_crawled→2026-06-05、notes更新(静定期/Dify×EdgeOne)
|

## [2026-06-04] active-crawl | deepseek / kimi / mcp-china

|## [2026-06-04] crawl-triage | WeChat重複収集・V2EX暂无内容

### Wiki更新
- `concepts/spokenwoz.md` — updated日付を2026-06-03→2026-06-04に更新。WeChat再収集重複（同URL、同ハッシュ`159c78b4`）。inboxファイルはタイトル情報のみのため内容追加なし。

### スキップ
- V2EX「Codex App SSH远程開発機能」: inboxが「暂无内容」。既存`pages/openai-codex-infrastructure.md`で既に統合済み（L122-138）。
- WeChat「LLM-as-Agent技術哪家強?」: 機器之心PRO会員通讯ヘッダープレビューのみ。実質内容なし。既存`concepts/ai-agent.md`は包括的（245行）。
- WeChat「AI00十一月榜单」: 同一ハッシュ`aafeba3f`の再収集。`wiki/archive/integrated/`に既に存在。
- V2EX「GPT 6.0」「Deep Research品質」「低價GPT漏洞」「Plus調子」: 全て「暂无内容」またはゴシップ/憶測スレッド。wiki価値なし。
- WeChat「20230807/0815WeeklyAIPaper精選」: 2023年記事。古すぎる。

### まとめ
チェックポイント候補12件中、take 4件は全て既処理コンテンツの再収集または内容薄のため、実質的なwiki更新はSpokenWOZ日付更新のみ。

## [2026-06-04] active-crawl | deepseek / kimi / mcp-china
|
|### Wiki更新
|- `entities/deepseek.md` — **更新**: Reuters報道(6/3)でDeepSeek初外部資金調達確定。50B RMB(梁文鋒20B・騰訊10B・CATL 5B)、評価額350-400B RMB
|- `concepts/kimi.md` — **更新**: OpenAI Codex互換API実装確認(Anthropic互換エンドポイント経由/Kimi K2.5)。CC-Switch/Codex++統合チュートリアル公開。ARR$100M突破(K2.5リリース後1ヶ月)
|- `concepts/mcp-china.md` — **更新**: MCP Skills実装(V2EX/短视频分析)。MCP/A2A/AG-UI三大プロトコル比較(掘金)。AI「第二脳」プロジェクト(Claude/Cursor/Windsurf共有記憶/MCP経由)。MCP Server 30分チュートリアル
|
|### hot-topics.yaml更新
|- deepseek: last_crawled→2026-06-04、notes更新(Reuters融資確定情報追加)
|- kimi: last_crawled→2026-06-04、notes更新(Codex互換API/ARR$100M追加)
|- mcp-china: last_crawled→2026-06-04、notes更新(MCP Skills/第二脳/プロトコル比較追加)
|
|
|## [2026-06-03] active-crawl | doubao / tencent-hunyuan / vram-optimization
|
|### Wiki更新
|- `concepts/doubao.md` — **更新**: 豆包6月下旬正式課金確認(最高5,088元/年)。団購市場参入(EC→団購へ拡大)。字节AI大将顾全全離職。有料課金5,088元/年(6月下旬全面展開/国产AI免费时代終焉)
|
|### hot-topics.yaml更新
|- doubao: last_crawled→2026-06-03、notes更新、search_hints追加(団購/顾全全/課金関連)
|- tencent-hunyuan: last_crawled→2026-06-03(新規情報なし)
|- vram-optimization: last_crawled→2026-06-03(新規情報なし)
|
|## [2026-06-03] newsletter-triage | Zhihu Frontier Weekly
|
|### Wiki更新
|- `entities/huawei.md` — **新規**: τ（タウ）法則（チップ設計新パラダイム/SkyBridge/SkyClock）、昇騰エコシステム、GPU制裁下国産化戦略、市場データ
|- `entities/deepseek.md` — **更新**: V4 Pro永久75%値下げ（SSD KVキャッシュ/キャッシュヒット99%/「聖人梁」現象）、700億元資金調達（梁文鋒200億出資/制御固定戦略）
|- `entities/xiaomi-mimo.md` — **更新**: MiMo V2.5大幅値下げ（キャッシュヒット約1%/AI API歴史的最安級/SSDキャッシュアーキテクチャ推測）、レイテンシトレードオフ
|- `concepts/ai-inference-costs.md` — **新規**: Microsoft AIコスト現実問題（Claude依存削減/スキル連鎖コスト増/AIインフレ）、中国モデル価格競争トレンド表（DeepSeek値下げvs智譜騰訊値上げ）
|
|## [2026-06-02] active-crawl | china-local-deployment / vibe-coding-china

### Wiki更新
- `concepts/china-local-deployment.md` — **更新**: CANN生態系成熟(鲲鹏昇腾开发者大会/70+大模型Day-0)。NVIDIA VR200冷却2ヶ月遅延。DeepSeek無料版制限強化。MiniMax M3(コーディング/100万ctx)。Qwen3.7-Max無料開放。百度APP×OpenClaw統合
- `concepts/vibe-coding-china.md` — **更新**: 国産Agent世界第一梯队。GPT-5.5 DeepSWE逆転。Mythos Erdős予想解決。Opus 4.8(GPT-5.5敗北)。音声Vibe Coding台頭。Kimi Code 0.4.0。Codex 3rd party API対応。MiniMax M3(100万ctx)。Copilot Token課金移行

### hot-topics.yaml更新
- china-local-deployment: last_crawled→2026-06-02、notes更新
- vibe-coding-china: last_crawled→2026-06-02、notes更新

|

|

|

## [2026-06-02] newsletter-triage | ChinAI #361

### Wiki更新
- `concepts/china-ai-agent-ecosystem.md` — **更新**: 百蝦大戦からプラットフォーマー時代へ移行。DeepSeek無料枠制限開始。MiniMax A株上場へ。阿里悟空Agent OS急浮上
- `concepts/mcp-china.md` — **更新**: 阿里悟空MCP広場リリース。QwenPaw Agent。Anthropic Knowledge Work Plugins。Claude Opus 4.8
- `concepts/coze.md` — **更新**: Coze 2.5静定期継続。競合阿里悟空・SenseTime動き活発化

### hot-topics.yaml更新
- china-ai-agent-ecosystem: last_crawled→2026-06-01、notes更新
- mcp-china: last_crawled→2026-06-01、notes更新
- coze: last_crawled→2026-06-01、notes更新

|
|## [2026-05-31] active-crawl | DeepSeek / OpenClaw / VRAM Optimization

### Wiki更新
- `concepts/deepseek.md` — **更新**: V4.1マルチモーダル版6月リリース予定確認。テンセント追加融資(評価額700億元)。V4-Pro永久75%値下げ。Agent Harnessチーム(Cui Tianyi氏率いる/6-12ヶ月で製品化)。OpenRouter週間1位継続/3.43Tトークン
- `entities/openclaw.md` — **更新**: v2026.5.28/5.27連続リリース。マルチプロバイダー対応(iOSアプリ/Command Workboard/ブラウザモーダル)。GitHub Stars 376K到達
- `concepts/vram-optimization.md` — **更新**: vLLM×Mooncake分散KVキャッシュ(GB200 60ノード/ヒット率92.2%/スループット3.8倍)。OSCAR 2-bit量子化(TogetherAI/SGLang統合)。工商银行×華為分散KVマルチレベル加速(TTFT 70%短縮)

### hot-topics.yaml更新
- deepseek: last_crawled→2026-05-31、search_hints+3(V4.1マルチモーダル/Engram Memory/テンセント融資)、notes更新
- openclaw: last_crawled→2026-05-31、search_hints+3(v2026.5.28/v2026.5.27/iOSアプリ)、notes更新
- vram-optimization: last_crawled→2026-05-31、search_hints+7(Mooncake/OSCAR/工商银行/華為/昇騰/Cambricon/GQLA)、notes更新

|

|## [2026-05-30] active-crawl | kimi / qwen / yi

### Wiki更新
- `concepts/kimi.md` — **更新**: K3開発(Q3リリース/2.5Tパラメータ・100万トークン目標/Polymarket確率22%)。K2.6 OpenRouterトップ10圏外転落(DeepSeek-V4-Flash$0.02/MToken攻撃/Tencent Hy3無料戦略/品質Intelligence Index 54点維持)。WebBridge v1.9.7(20Kユーザー/6Agent対応/ローカル+クラウド版開発)。Dラウンド$2Bクローズ(美团Dragonballリード/JV構造/評価$20B超)。IPO VIE構造解体進行(Q3 A1提出目標)。さくらK2.6 API継続(¥0.6/万Token)。
- `entities/qwen.md` — **更新**: Qwen3.7-Max Firethering 35h自律カーネル最適化(Extend Attention 10.0x/KernelBench L3 96%)。OpenRouter API使用量急増(5/21→5/29/$2.50入力$7.50出力/90%キャッシュ割引)。BenchLM.ai 92/100(#3/117)。LMSYS Chatbot Arena Text 1475/Coding 1525。Qwen Code v0.16.2/v0.17.0-preview.0(`/goal`コマンド/`/branch`並列探索)。千問云シンガポール初公開(易点天下導入事例)。Qoder CNリブランド完了(通义灵码→Qoder/¥599 Enterprise)。百煉プラットフォーム他社モデル統合。
- `concepts/yi.md` — **更新**: 三周年内部講話(5/28/李開復経営指標初公表:2025年受注5億・監査済み売上2.5億/累計15億突破)。AMD Cube01智算ノード共同発表(Ryzen AI Max+ 395/128GB統一メモリ/1000台無料試用/17社Fortune500パイロット)。信通院最高レベル認証取得(74項目中74項目合格)。Pre-IPO融資進行中(VIE構造解体/2027年香港IPO目標/「中国初の黒字化AI 2.0企業」宣言)。組織再編(DRI制度/2000万株オプション)。

### hot-topics.yaml更新
- kimi: last_crawled→2026-05-30、search_hints+3(K3開発/WebBridge/Dラウンド)、notes更新
- qwen: last_crawled→2026-05-30、search_hints+5(Firethering/OpenRouter/Qwen Code/千問云/Qoder CN)、notes更新
- yi: last_crawled→2026-05-30、search_hints+5(三周年講話/AMD Cube01/信通院認証/IPO/組織再編)、notes更新

|

|## [2026-05-29] active-crawl | tencent-hunyuan / china-ai-regulation / mcp-chinese-tools

### Wiki更新
- `entities/tencent-hunyuan.md` — **更新**: Hy-Memory記憶システム(5/28/長期記憶/検索強化生成/API提供)、旧モデル廃止通知(5/22/hunyuan-lite等夏終了/Hy3.0へ統合)、元宝微信内AIリマインダー(5/24)、姚順雨88日間再建物語
- `concepts/china-ai-regulation.md` — **更新**: 光明日报AI訓練データ著作権議論(5/28/公開データ使用解釈)、倫理安全指引1.0応用細則(5/19-26/2万企業内部審査義務化)、教育部2026年高考AI使用禁止措置(5/25/作弊認定)
- `concepts/mcp-chinese-tools.md` — **更新**: MCPプロトコル無状態RC(5/21/セッションID廃止/Streamable HTTP/7/28最終仕様)。阿里雲全栈Agent化(5/20/32+Agentic Cloud製品/百煉150+モデル)。腾讯云MCP Gateway(5/21/ゼロコードREST→MCP変換)。国家初AI Agent政策《智能体規範応用意見》(5/8/AIP標準化推進)。MSB MCPセキュリティベンチ(北京郵電大学/ICLR 2026/ASR 40.35%)。钉钉悟空Agent OS発表(5/21成都钉峰会/6000+MCP能力)。Coze Space MCP拡張強化(音楽生成/水滴信用/飛常準)。エコシステム統計(GitHub 420 MCPレポ/+19/週/FastMCP 25K★)

### hot-topics.yaml更新
- tencent-hunyuan: last_crawled→2026-05-29、search_hints+3(Hy-Memory/元宝リマインダー/旧モデル廃止)、notes更新
- china-ai-regulation: last_crawled→2026-05-29、search_hints+3(光明日报/倫理指引細則/高考禁止)、notes更新
- mcp-chinese-tools: last_crawled→2026-05-29、search_hints+7(MCP RC/腾讯Gateway/阿里MCP/MSB/钉钉悟空/Coze MCP/AIP標準)、notes更新

|

|## [2026-05-28] active-crawl | china-coding-agents / ChatGLM / Coding Plan

## [2026-05-27] active-crawl | DeepSeek / Doubao / Dify

### Wiki更新
- `concepts/deepseek.md` — **更新**: V4-Pro永久75%値下げ(入力3元/出力6元/100万トークン/世界最安値)。資金調達700億元に拡大(梁文鋒200億元自己出資/CATL・京東・網易交渉中)。V4-Flash OpenRouter週間3.43Tトークン世界1位(中国モデル全体9.22T/4週連続米国超過)。Agent Harnessチーム詳細判明(崔添翼責任者/Jane Street出身9年/ByteDanceからPM獲得/6-12ヶ月製品化/DeepSeek Code命名可能性)。
- `concepts/doubao.md` — **更新**: 火山劇創1.0正式リリース(Seedance 2.0連携/製作サイクル80%短縮)。火山方舟Agent Plan+Coding PlanがDeepSeek V4対応。Nubia社長が豆包予約ハルシネーション実演反論。Android版スキャン支払い機能(618商戦向け)。Mobile Use Agent発表(TCO 40-60%削減)。Black Hat Asia 2026でAgent Miner/BoardSentinel(7件CVE獲得)。

### hot-topics.yaml更新
- deepseek: last_crawled→2026-05-27、search_hints+4(V4-Pro永久値下げ/700億元/崔添翼/V4-Flash 1位)、notes更新(永久値下げ/700億元/V4-Flash 1位/Agent Harnessチーム詳細)
- doubao: last_crawled→2026-05-27、search_hints+4(火山劇創/スキャン支払い/Mobile Use Agent/Nubia豆包手机)、notes更新(火山劇創/Agent Plan V4対応/Nubia反論/スキャン支払い/Mobile Use Agent/BH Asia)
- dify: last_crawled→2026-05-27、search_hints+2(v1.14.3/IBTimes)、notes更新(wiki確認・修正なし/IBTimes JP/Issue #36507)

|

## [2026-05-27] newsletter-ingest | ChinAI #360 — Anthropicの米中AI競争論批判・輸出規制・汎用技術変革

### Wiki更新
1. **entities/jeff-ding.md** — **新規**: George Washington大学政治学准教授、ChinAI newsletter主宰。Anthropicの「2028 scenarios」論文を「dogma」と批判。AIエコシステムの相互依存性（Perplexity/Kimi K2.5/DeepSeek-R1）、輸出規制有効性再考、「Anthropic教会」メタファー、米中AI競争の4戦線分析
2. **entities/anthropic.md** — **更新**: 「2028: Two scenarios for global AI leadership」論文詳細（Huawei vs NVIDIA computeギャップ4%/2%、Mythos Preview「ガトリング銃」発言、民主主義AIスタック輸出政策提言）。Jeff Dingによる「フルスタック神話」批判と「Anthropic教会」メタファー。日本財務省・オーストラリア準備銀行・EUの反応
3. **concepts/deepseek.md** — **更新**: 輸出規制論争セクション追加。Anthropic論文でのDeepSeek位置づけ（5万個チップ）、Jeff Dingの批判的分析、梁文鋒の「修路人」メタフォア
4. **concepts/ai-as-general-purpose-technology.md** — **新規**: AIを蒸気機関・電気・コンピュータに続く「汎用技術（GPT）」として位置づけ。軍事変革における3特徴（広範影響経路・間接的生産性向上・長期孕育期間）。電気軍事化の歴史ケーススタディ（19世紀末〜WWI）。デュアルユース技術としてのAIと「格差是正」仮説の再考

### 処理対象newsletter
- `inbox/newsletters/2026-05-26--ChinAI-360-Anthropics-Dogma-on-US-China-AI-Competition--00a5edd9.md` — digest処理済み
- 関連raw記事:
  - `wiki/raw/articles/substack.com--app-link-post--0df09655.md` — ChinAI #360本体（Jeff DingのAnthropic批判）
  - `wiki/raw/articles/substack.com--redirect-fdff324a-993e-4774-b6b5-a11c57bdd6c8--6875498d.md` — Anthropic「2028: Two scenarios」論文（~36KB）
  - `wiki/raw/articles/substack.com--redirect-0ace1292-2843-4b58-a5d9-64ebe2896173--6eefc6f2.md` — 「On DeepSeek and Export Controls」（~12KB）
  - `wiki/raw/articles/substack.com--redirect-182322e1-e43f-443c-94c5-200d89161257--ebe3c925.md` — 「Engines of power: Electricity, AI, and GPT military transformations」（~49KB）
- スキップ: 同一記事のURLパラメータ違い2件、Substackアプリ宣伝1件、宗教関連記事4件（Exvangelicals/WWIII修辞/終末論/聖書箇所）

### 意思決定サマリー
| 項目 | アクション | 対象ページ |
|------|-----------|-----------|
| ChinAI #360本体 | **take** | entities/jeff-ding.md（新規） |
| Anthropic 2028シナリオ | **take** | entities/anthropic.md（更新） |
| DeepSeek・輸出規制 | **take** | concepts/deepseek.md（更新） |
| Engines of power (GPT軍事変革) | **take** | concepts/ai-as-general-purpose-technology.md（新規） |
| ChinAI #298再反論 | reference | concepts/deepseek.md（既存参照） |
| ChinAI #280 Chip War | reference | concepts/chip-war（既存参照） |
| コメント手紙 | reference | entities/anthropic.md（既存参照） |
| 重複URL x2 | skip | — |
| Substackアプリ宣伝 | skip | — |
| 宗教関連 x4 | skip | — |

## [2026-05-26] active-crawl | Qwen / Vibe Coding / Dify

### Wiki更新
- `entities/qwen.md` — **更新**: Qwen3.7-Max API正式公開(5/21/¥12/¥36 MTok/Anthropic Messages Protocol)。Qwen Code v0.16.0/v0.16.1(worktree isolation/auto-approval)。千問云詳細(150+モデル/480+モデル/Agent-native)。Token Plan月額サブスク(¥198/698/1,398)。Firetheringカーネルベンチ(GL-5.1比10x)。AA Index 56.6(Global #5)
- `concepts/vibe-coding-china.md` — **更新**: Google I/O 2026 Antigravity 2.0(Vibe Coding as Default/OS in 12h)。Anthropic Mythos 93.9% SWE-bench(Glasswing/10K+ vulns)。ProgramBench全モデル0%→GPT-5.5突破(0.5%)。Cursor $50B評価額($2B調達)。Claude Code無料枠削減(250→80 calls)。Trae(SOLO Mobile/600万+)。36kr「Coding的中场战事」シリーズ
- `concepts/dify.md` — **更新**: v1.14.2リリース(5/19/CVE-2026-41947修正/Agent Server基盤)。Imperva重大脆弱性開示(2件/サイレント修正/10M+Docker Pulls)。みずほFG全社Dify Enterprise導入(業務時間41.8%削減)。賽博威(Cyberway)初公式販売パートナー。GitHub Stars 143K

### hot-topics.yaml更新
- qwen: last_crawled→2026-05-26、search_hints+5、notes更新(API正式公開/千問云/Token Plan/Firethering bm)
- vibe-coding-china: last_crawled→2026-05-26、search_hints+6、notes更新(Google I/O/Mythos/ProgramBench/Cursor $50B)
- dify: last_crawled→2026-05-26、search_hints+4、notes更新(v1.14.2/CVE/みずほFG/Cyberway)

## [2026-05-26] newsletter-ingest | Zhihu Frontier Weekly — AI推論・エージェント・インフラ競争

### Wiki更新
1. **concepts/agentic-engineering.md** — **新規**: SE 3.0（Ahmed E. Hassan）、Tony Bai 7ルール、DeepSeek Harness `Model+Harness=Agent`、エージェント三巨頭サミット、価格階層型Agentアーキテクチャ。Vibe CodingからAgentic Engineeringへの第2世代移行を体系的に整理
2. **concepts/diffusion-language-models.md** — **新規**: トークン不要の言語モデル探求。Cola DLM（@huMAnG0d）「連続的意味状態空間」仮説、ELFプロジェクト。自己回帰の逐次生成vs拡散の並列生成。評価基準・計算効率・エコシステム互換性の課題
3. **entities/openai.md** — **更新**: OpenAI推論モデルが幾何学予想を証明（unit-distance-proof.pdf/remarks.pdf/cot.pdfの3ファイル公開）。数学界の反応（Will Sawin/Jacob Tsimerman/Daniel Litt）。「証明の希少性→潤沢性」パラダイム転換。GPT-5.5 vs DeepSeek価格戦略（非対称競争/約100倍価格差）
4. **entities/anthropic.md** — **更新**: Andrej KarpathyがAnthropicでプリトレーニング部門に復帰。「スケーリング法則は終わっていない」シグナル。エージェントはツール調整できるが、ベースモデルの深いドメイン理解がなければ表面的知識の繋ぎ合わせに留まる
5. **entities/gemini-google.md** — **更新**: Gemini 3.5 Flash発表への失望。価格が3.1 Proに近くトークン消費量も多い。コーディング能力への言及なし（LLM最大戦場で不在）。技術詳細不足
6. **concepts/deepseek.md** — **更新**: Harnessチーム設立をAgentic Engineering文脈で位置づけ。`Model + Harness = Agent` パラダイムへのリンク追加

### 処理対象newsletter
- `inbox/newsletters/2026-05-25--Zhihu-Frontier-WeeklyOpenAI-DeepSeek-Anthropic-Google-AI-Rea--73599889.md` — digest処理済み
- 関連raw記事: `wiki/raw/articles/substack.com--app-link-post--42d403f1.md` — 本体記事（OpenAI・DeepSeek・Anthropic・GoogleのAI推論・エージェント・インフラ競争）
- スキップ: 同一記事のURLパラメータ違い4件、Substackプロフィール1件、アプリ宣伝1件

### チェックポイント
- run_id: 20260526T040037Z
- source: newsletter-triage

## [2026-05-25] active-crawl | Kimi / Local Deployment / Coding Assistants

### Wiki更新
- `concepts/kimi.md` — **更新**: VIE構造解体正式開始(5/21-22/法務監査法人選定/A1提出Q3目標/年内上場)。さくらインターネットK2.6 API提供開始(5/20/Anthropic互換API/日本初本格展開/¥6.50-27.00 MTok)。
- `concepts/china-local-deployment.md` — **更新**: llama.cpp MTP投機的デコーディング(1.7-2.2x)。Ollama v0.24.0 Codex App(iOS/Androidローカル推論)。Ollama v0.30.0-rc23(GGML完全廃止/llama.cpp一本化)。MiniCPM-V 4.6(9.6B MoE/GPT-4o級性能1/50)。GLM-5ローカルデプロイ戦略(400B-Q4)。SGLang v0.5.12 HiCache。TriAttention v0.2.0 GA。
- `concepts/china-ai-coding-assistants.md` — **更新**: 通义灵码→QoderCNリブランド(5/20/Alibaba Cloud Summit/国際ブランド統一)。Alibaba Cloud Summit Qwen3.7-Max発表(Agent-first/SWE-bench 70.6%)。

### hot-topics.yaml更新
- kimi: last_crawled→2026-05-25、search_hintsにVIE/さくらK2.6追記、notes更新(VIE解体/さくらK2.6)
- china-local-deployment: last_crawled→2026-05-25、search_hintsにMTP/MiniCPM/SGLang/TriAttention追記、notes更新(MTP/Ollama v0.24/v0.30/MiniCPM/GLM-5/SGLang/TriAttention)
- china-ai-coding-assistants: last_crawled→2026-05-25、search_hintsにQoderCN/Qwen3.7-Max追記、notes更新(通义灵码→QoderCN/Alibaba Cloud Summit)

## [2026-05-24] active-crawl | OpenClaw / MCP China / China AI Model Filing

### Wiki更新
- `entities/openclaw.md` — 更新: v2026.5.19/5.20/5.22-beta.1週3回メジャーリリース(ブラウザモーダル/Policyプラグイン/Discord音声/cron改善/プリウォーム5ms)。Hermes Agent OpenRouter日次トークン消費逆転(Hermes 458B vs OpenClaw 173B)。★374K。ClawHub 44K+。エコシステム: DigitalOcean 1-Click/MiniMax MaxClaw/Alibaba Cloud/Qwen 3.5蒸留。脆弱性: Claw Chain CVEパッチ済。
- `concepts/mcp-china.md` — 更新: Alibaba Cloud Summit(5/20)全製品MCP化/Qwen3.7-Max/ModelScope MCP広場千種。ByteDance火山引擎MCP Server OSS(100+MCP/271Stars)。Tencent MCP Gateway(ゼロコード)/MCP-FLOW研究(99.2%)。AAIF 43新メンバー(Stripe/U.S. Army等190組織)。MCP STDIO脆弱性(200K+server/OX Security)。Community Bank SEC 8-K初開示。エコシステム: 9,400+Server/SDK月間3億DL。
- `concepts/china-ai-model-filing.md` — 大幅更新: 智能体規範応用意見(5/8/3省庁/AI Agent初政策/19シーン)。清朗行動(4/30〜8月/7類問題/ByteDance3摘発)。地方政府補助金(上海徐匯最高500万/深圳模型券年200万/上海模塑申城)。擬人化互動服務管理暫行辦法(5省庁/7/15施行)。生成式AIサービス备案868件/登記530件。第17批深度合成算法备案累計6,451件。

### hot-topics.yaml更新
- openclaw: last_crawled→2026-05-24、v2026.5.19-5.22-beta.1/Hermes逆転/エコシステム追記
- mcp-china: last_crawled→2026-05-24、Alibaba Cloud Summit/ByteDance MCP OSS/Tencent MCP Gateway/AAIF/MCP脆弱性追記
- china-ai-model-filing: last_crawled→2026-05-24、智能体規範意見/清朗行動/補助金/擬人化管理辦法追記
|
|## [2026-05-23] active-crawl | Agent Ecosystem / VRAM Optimization / AI Regulation
|
|### Wiki更新
|- `concepts/china-ai-agent-ecosystem.md` — 718行へ拡張(720→718と微減/メタデータ修正)。Agent三巨頭サミット(5/18/智譜AutoGLM 3.0+Qwen Agent v2+DeepSeek R2)、百度文心5.1(DAA指標)、火山引擎Agent Plan、百融RaaS、360 Agent Studioを追加
|- `concepts/vram-optimization.md` — 209→341行へ大幅拡張。TriAttention v0.2.0正式リリース、Ollama v0.30.0アーキテクチャ移行、SGLang v0.5.12 DeepSeek V4 HiCache、DeepSeek V4 vLLM最適化詳細、北大GQLA、昇騰910C FlashAttention、PagedEvictionを追加
|- `concepts/china-ai-regulation.md` — 280→408行へ拡張。NDRC AI立法研究開始(5/22)、《人工智能应用伦理安全指引1.0》(5/19)、ATH 1.0(5/7)、清朗行動摘発・AI代写種草笔记判決を追加
|
|### hot-topics.yaml更新
|- china-ai-agent-ecosystem: last_crawled→2026-05-23、Agent三巨頭サミット/百度文心5.1/火山Agent Plan/百融RaaS追記
|- vram-optimization: last_crawled→2026-05-23、TriAttention/Ollama v0.30/SGLang v0.5.12/GQLA/PagedEviction追記
|- china-ai-regulation: last_crawled→2026-05-23(継続更新、ノート追加済み)
|
|## [2026-05-22] active-crawl | DeepSeek / Tencent Hunyuan / Coze
|
|### Wiki更新
|- `concepts/deepseek.md` — Agent Harnessチーム募集(Model+Harness=Agent/Claude Code対抗)、特殊文字幻覚問題(5/19)、V4-Flash日次42.6B/Pro11.7B tokens(OpenRouter)
|- `entities/tencent-hunyuan.md` — 腾讯云AI产业应用峰会(5/21)TurboS/T1/T1-Vision/Hunyuan Voice/Hy-MT2翻訳33言語OSS/Hy3 Preview OpenRouter4週連続1位/混元Image 2.0/元宝WeChat聊天記録要約
|- `concepts/coze.md` — 火山引擎「扣子企業交流日」数万社導入実績/Agent Worldエコシステム数値(蝦評365 Skills/InStreet 2万+Agent)/Coze 2.5安定運用/PPT生成・AI動画実用化
|
|### hot-topics.yaml更新
|- deepseek: last_crawled→2026-05-22、Agent Harness/幻覚問題/OpenRouter統計追記
|- tencent-hunyuan: last_crawled→2026-05-22、TurboS/T1/HunyuanVoice/Hy3.0正式版/Hy-MT2追記
|- coze: last_crawled→2026-05-22、企業交流日導入事例/Agent World数値追記
|
|## [2026-05-21] active-crawl | Qwen/Doubao/ChatGLM deepdive
|
|### Wiki更新
|- `entities/qwen.md` — Qwen3.7-Max(Agent-first/5月20日)、Qoder 1.0(自律開発Desktop)、Qwen3.5-LiveTranslate-Flash(音声同時通訳)、Qwen Code v0.16.0を追記
|- `concepts/doubao.md` — MAU3.45億、Agent Plan有料サブスク(月額68/200/500)、AI誤導訴訟を追記
|- `concepts/chatglm.md` — GLM-5.1 8時間自律実行、ZCubeアーキテクチャ(推論15%向上)、「Chinese Anthropic」戦略(CEO張鵬5月13日)、時価総額5000億HKD突破を追記

### hot-topics.yaml更新
- qwen: last_crawled→2026-05-21、notesにQwen3.7-Max/Qoder 1.0/Qwen3.5-LiveTranslate-Flash追記
- chatglm: last_crawled→2026-05-21、notesにGLM-5.1自律実行/ZCube/Chinese Anthropic戦略追記
- doubao: last_crawled→2026-05-21、notesにMAU3.45億/Agent Plan/AI誤導訴訟追記

## [2026-05-20] crawl-triage | SpokenWOZ再収集（日付更新のみ）

### Wiki更新
- `concepts/spokenwoz.md` — updated日付を2026-05-18→2026-05-20に更新。WeChat再収集重複（同URL、同ハッシュ`159c78b4`、2023年記事）。inboxファイルはタイトル情報のみのため、内容追加なし。

### スキップ
- V2EX 6件: 全て「暫无内容」のためwiki価値なし
- WeChatメディア 10件: SpokenWOZ再収集重複4件 + 复旦NLP 80頁Agent総説再収集1件 + 機器之心AI00リスト再収集2件 + 機器之心PRO会員通信ヘッダー3件
- Juejin 1件: LangChain記事（2023年8月、古記事）— reference扱い

## [2026-05-20] active-crawl | Vibe Coding / Kimi / MCP Chinese Tools

### Wiki更新
1. **concepts/vibe-coding-china.md** — **更新**: Karpathy Anthropic加入(5/19)、腾讯吐司(Toast/应用宝)、灵珠二测(DS V4統合)、36kr三阶段衰退曲线(Node.js 1.9万行AI生成PR事件)、KDD 2026 Workshop SE 3.0、通义灵码2.5+Qwen3-Coder-Next(80B MoE)追加
2. **concepts/kimi.md** — **更新**: Kimi WebBridgeリリース(5/15)、国有資本参入(国智投・北京AI基金・中国移動/5/19)、Cursor Composer 2.5(Kimi K2.5ベース)、IPO紅籌架构拆除開始、K3/Q3 2026予定
3. **concepts/mcp-chinese-tools.md** — **大幅更新**: 新华财经MCP服务矩阵(国家級金融MCP)、腾讯云MCP新サーバー群(TRTC/TKE/盈米基金/AS)、钉钉MCP广场6000+、支付宝MCP Server(初決済MCP)、同花顺iFinD MCP、天翼云MCP托管(3大キャリア初)、华为云Serverless+MCP、百度MCP广场1.6万+

### hot-topics.yaml更新
- vibe-coding-china: last_crawled 2026-05-13→2026-05-20, notes+search_hints更新
- kimi: last_crawled 2026-05-14→2026-05-20, notes+search_hints更新
- mcp-chinese-tools: last_crawled 2026-05-14→2026-05-20, notes+search_hints更新

## [2026-05-18] crawl-triage | SpokenWOZ更新（日付更新のみ）

### Wiki更新
- `concepts/spokenwoz.md` — updated日付を2026-04-18→2026-05-18に更新。inboxファイルはタイトル情報のみのため、内容追加なし。

### Reference（既存ページ参照）
- V2EX: Codex AppのSSH远程開発機能 → `pages/openai-codex-infrastructure.md`（既に統合済み、inboxは「暂无内容」）
- WeChat: LLM-as-Agent技術比較 → `concepts/ai-agent.md`（既にwiki統合済み、inboxはnewsletter見出しのみ）
- Juejin: LangChain解説 → `concepts/langchain.md`（既に存在、inboxは概要レベル）

### Skip
- V2EX: GPT 6.0リリース時期の憶測議論 → 一時的、wiki価値なし
- V2EX: Google UK Plus濫用報告 → 技術的詳細なし
- V2EX: Deep Research品質議論 → 暂无内容
- V2EX: 低価格GPT脆弱性 → 暂无内容
- V2EX: ChatGPT Plusアカウント確認 → 暂无内容
- WeChat: LLM浪潮下的AIAgent众生相 → newsletter見出しのみ、重複

## [2026-05-17] active-crawl | OpenClaw / China AI Agent Ecosystem / China AI Coding Assistants

### Wiki更新
1. **entities/openclaw.md** — **更新**: 5月ベータ連鎖追加（v2026.5.10/5.12/5.14 Stable Release Branch分岐/パッケージManager型安全化/Gatewayヘルスチェック改善）。GitHub Stars 367K→372Kに更新
2. **concepts/china-ai-agent-ecosystem.md** — **更新**: 百度Create2026セクション追加（心響App/DAA指標/Token Factory/Harness Engineering接続）。36kr大分析セクション追加（中国Agentファースト戦略/Token消費階層/Alibaba ATH/腾讯Agentインフラ戦略）
3. **concepts/china-ai-coding-assistants.md** — **更新**: Trae SOLO Mobile三端同期（iOS/PhonePairing/飞书連携/Windows版）追加。腾讯CodeBuddy計費改定（5/15企業版値上げ/WorkBuddy統合/CloudAgent/NES）追加。36kr「TRAE SOLO龙虾化」分析（ByteDance Agentワークステーション戦略）追加

### hot-topics.yaml更新
- openclaw: last_crawled 2026-05-11→2026-05-17, notes+search_hints更新
- china-ai-agent-ecosystem: last_crawled 2026-05-12→2026-05-17, notes+search_hints更新
- china-ai-coding-assistants: last_crawled 2026-05-05→2026-05-17, notes+search_hints更新

---

### Wiki更新
1. **concepts/yi.md** — **更新**: Pre-IPO資金調達・香港上場準備セクション追加（5/9/智譜AI・MiniMax上場後/2024年収益1億元+/2025年Q1が通年に迫る）。万智平台2.5→Super Employee 30+種/5大産業展開。棋譜元戦略:B端特化IPO経路
2. **concepts/china-ai-regulation.md** — **更新**: 智能体规范应用与创新发展实施意见セクション追加（5/8/CAC+NDRC+MIIT/中国初Agent専用政策/19シナリオ/2027年70%目標）。国務院2026年度立法計画でAI総合立法加速(5/11/初の中国版AI法公式表明)。亞信安全Agent Trust Framework(ATF)追加

### hot-topics.yaml更新
- tencent-hunyuan: last_crawled 2026-05-09→2026-05-16（新規情報なし、追跡のみ）
- china-ai-regulation: last_crawled 2026-05-08→2026-05-16, notes+search_hints更新
- yi: last_crawled 2026-05-02→2026-05-16, notes+search_hints更新

---

## [2026-05-16] newsletter-ingest | Tech Taiwan MediaTek T-Glass / DeepSeek V4評価

### Wiki更新
1. **entities/mediatek.md** — **更新**: T-Glass（ガラス基板）供給囲い込み戦略セクション追加。Agentic AI台頭で基板供給逼迫、MediaTekがBroadcom/Nvidiaに先行しGoogle TPU・AI ASIC受注優位性確保

2. **concepts/gpu-sanctions-china.md** — **更新**: DeepSeek V4性能評価（米国トップモデル比8ヶ月遅れ）、Ascend推論適応とBlackwell密輸学習セクション追加。T-Glass供給戦略とMediaTek先行投資セクション追加

---

### Wiki更新
1. **entities/qwen.md** — **更新**: 2026年5月中旬の動向セクション追加（淘宝EC統合5/11、Qwen Code v0.15.11 5/13、Deep Research正式版5/6、overthinkingバグ5/12、QuestMobile MAU1.66億、Zhenwu AI韶関10K基）

2. **concepts/doubao.md** — **更新**: 2026年5月中旬の動向セクション追加（有料サブスク全国議論5/11-15/Morgan Stanley年収1-15億ドル試算、豆包输入法Mac版5/13、火山引擎MaaSシェア49.5%、AI誤導訴訟5/14、栄威家越提携深化）

3. **concepts/chatglm.md** — **更新**: 2026年5月中旬の動向セクション追加（GLM-5.1継続最適化、Z.aiブランド海外正式運用、OpenClaw論争決着/Hermes SillyTavern対応、DeepSeek競合戦略）

### hot-topics.yaml更新
- qwen: last_crawled "2026-05-10"→"2026-05-15", notes+search_hints更新
- doubao: last_crawled 2026-05-10→2026-05-15, notes+search_hints更新
- chatglm: last_crawled 2026-05-07→2026-05-15, notes+search_hints更新

---



### Wiki更新
1. **concepts/deepseek.md** — **大幅更新**: V4.1正式発表セクション追加（2026年6月リリース予定/全モーダル画像+音声入力/MCPネイティブ対応/エンタープライズツールチェーン）。500億元大型調達セクション追加（評価額515億ドル/梁文鋒40%出資/Tencent60億元2%出資/大基金交渉中）

2. **concepts/mcp-chinese-tools.md** — **大幅更新**: 飛書公式MCP（End user call remote MCP server/Beta）セクション追加。腾讯云MCP Serverマーケットプレイス追加。mcp-notify通知MCP Server追加。中国MCP生態の特徴を「コミュニティ→公式対応への急速移行」として更新し、番号振り直し

### hot-topics.yaml更新
- deepseek: last_crawled 2026-05-08→2026-05-14, notes+search_hints更新
- kimi: last_crawled 2026-05-09→2026-05-14, notes更新（新規情報なし確認）
- mcp-chinese-tools: last_crawled 2026-04-27→2026-05-14, notes+search_hints更新

---

## [2026-05-13] active-crawl-46 | MCP中国生態 / Vibe Coding / 大模型备案制度
|## [2026-05-13] active-crawl-46 | MCP中国生態 / Vibe Coding / 大模型备案制度

### Wiki更新
1. **concepts/mcp-china.md** — **更新**: 2026年5月MCP業界8大プラットフォーム比較（百度MCP World 56,757ツール/魔搭10,000+/騰訊云/字節跳动/Dify/Coze/Jina AI/FireCrawl/Tabby資産）。CVE-2026-30615（Sampling機能悪用RCE/Anthropic設計通り挙動として修正見送り）セクション追加。MCP Dev Summit Beijing(5月)でW3C標準化議論。最新比較表に8社収録＋Gateway必須性追記

2. **concepts/vibe-coding-china.md** — **更新**: Anthropic「Code w/ Claude 2026」（2026-05-07開催）内容追加。Opus 4.7 SWE-bench 82%/Claude Code全自動タスク成功率51%。Simon Willison Vibe CodingとAgentic Engineering融合論。Claude Code 35%/Cursor 28%/Windsurf 17%（2026年5月市場シェア調査）

3. **concepts/china-ai-model-filing.md** — **大幅更新**: 清朗·整治AI应用乱象（2026.04.30、4ヶ月行動/备案未実施を第1重點整治対象）。第十七批深度合成服务算法备案（2026.05.06/累計6,451件超〜7,000件）。地方政府备案補助金制度セクション新設（広州海珠/深圳各区/上海徐汇/南京玄武等7地区比較表）。深圳市训力券年間最大1,000万元

### hot-topics.yaml更新
- mcp-china: last_crawled 2026-05-06→2026-05-13, notes+search_hints更新
- vibe-coding-china: last_crawled 2026-05-06→2026-05-13, notes+search_hints更新
- china-ai-model-filing: last_crawled 2026-04-25→2026-05-13, notes更新

---

## [2026-05-12] newsletter-ingest: ChinAI #358 / 豆包有料化 / 面壁智能 / CAICT端側AIエージェント安全基準

### Wiki更新
1. **entities/doubao.md** — **大幅更新**:
   - 有料サブスクリプション3段階発表追記（標準¥68/月、加强¥200/月、专业¥500/月、年額688/2048/5088元）
   - 世論反応（「豆包 笨还收费」、無料版劣化懸念、価格と能力のミスマッチ批判）
   - 算力コスト圧力データ（日均120兆Token、ByteDance 2025年純利益70%減、年コスト数百億規模）
   - 業界価格トレンド表（智譜・騰訊は値上げ、DeepSeek・千問は無料/値下げ）
   - Token経済の4つの課題（コスト/価値境界、情報非対称性、ユーザーデータ価値、階層化）
   - QuestMobile最新データ（MAU3.45億、DAU1.5億ピーク、月54.8回使用、活跃率33.5%）
   - `updated:`メタデータを2026-05-12に更新
2. **entities/modelbest.md** — **新規作成**:
   - 「AGI五小龍」の一角、面壁智能のプロフィール
   - 密度定律（智能密度=モデル能力/推理算力能耗、約100日で倍増）
   - MiniCPMシリーズ開発履歴（2020 CPM-1 → 2026 MiniCPM-o 4.5）
   - 技術スタック（MoE、BitCPM、BMTrain、ArkInfer、CPM.cu）
   - 商用展開（車載AI/吉利・長安等、具身智能/楽聚ロボット、Agentフレームワーク/龍蝦）
   - 清華THUNFP連携、国産チップ最適化（華為昇騰/寒武紀等）
3. **concepts/on-device-ai-agent-security.md** — **新規作成**:
   - CAICT AI Safety Benchmark 2026 Q1（スマホAI助手セキュリティテスト）
   - テストフレームワーク（2大次元×4シナリオ×2攻撃手法、6小類1,200件テスト）
   - 主な発見（内容安全率95%+、行為安全率に課題、悪意タスク実行率40%+、行為違規実行率60%+）
   - 今後の方向性（基準改訂、自動化ツール開発、緩和策研究）

### inbox/newsletters/ 処理
- `2026-05-11--ChinAI-358-Around-the-Horn-25th-episode--bc3cb609.md` — digest処理済み
- 関連raw記事3件: 豆包有料化分析、面壁智能深度分析、CAICTセキュリティテスト

---

## [2026-05-12] active-crawl-45 | 国家Agent政策 / ローカル推論新ツール / 中国OSSコミュニティ最新動向

### Wiki更新
1. **concepts/china-ai-agent-ecosystem.md** — **更新**: セクション6新設「国家Agent政策とプラットフォームアップグレード」。中国初の智能体専項政策《智能体规范应用与创新发展实施意见》（5/8/網信弁・発改委・工信部/19典型シナリオ/2027年導入率70%目標/5都市試験運用）。腾讯云全栈企業級Agent能力アップグレード（4/28/Book 3.0/AIステーション 2.0）。BoAgent（博云科技/5/8/金融向け）。百融智能RaaS 10万硅基員工。中国日均Token消費180兆超

2. **concepts/china-local-deployment.md** — **更新**: セクション追加「2026年5月上旬追加情報」。oMLX(地瓜AI/Apple Silicon推論サーバー/MLXベース30%性能向上)。LocalClaw零配置Agentランタイム(vLLM+OpenClaw+MCP/Docker Compose一行)。ERNIE 5.1ローカル用GGUF/GPTQ公開。DeepSeek-V4 TCO分析(8x910C 30万元、月100万回超で元)

3. **concepts/china-open-source-ai.md** — **更新**: セクション新設「2026年5月最新動向：魔乐発足・Ling-2.6-1T開源・太湖共识」。魔乐社区(MoLe)正式発足(4/29/Linux Foundation AAIF/37社・機関/4大モデル/4大国産HW)。蚂蚁Ling-2.6-1T MITオープンソース化(4/30/SWE-bench 65.2%/AIME 72.8%/128台昇腾910C)。Baidu ERNIE 5.1発表(5/9/240B MoE/マルチモーダル/ModelScope量子化モデル)。太湖共识(4/25/7大ベンダーOSS標準化合意)。中关村AI开源联盟(5/6/20社)

### hot-topics.yaml更新
- china-ai-agent-ecosystem: last_crawled 2026-05-05→2026-05-12, search_hints+notes更新
- china-local-deployment: last_crawled 2026-05-01→2026-05-12, search_hints+notes更新
- china-open-source-ai: last_crawled新規設定（2026-05-12）, notes更新

## [2026-05-11] active-crawl-44 | OpenClaw v2026.5.x / Cursor 3.3 / Kimi K2.6価格 / CodingPlan改定 / Lingma IDE独立

### Wiki更新
1. **entities/openclaw.md** — **更新**:
   - v2026.5.7〜v2026.5.3の全5リリースを追加（SecretRef強検証/Foundation移行/OAuth修正/全文検索/file-transfer/steerコマンド/Commitments自動リフレッシュ）
   - 36krセキュリティフォローアップ追記（サプライチェーンリスク/SOE生OpenClaw禁止/監査要求）
   - `updated:`メタデータを2026-05-11に更新
2. **concepts/china-coding-agents.md** — **更新**:
   - Cursor 3.3/3.2/3.1（5月1日〜6日）全バージョン追加（Agents Window完全版/Composer 2自研MoE 4倍速/best-of-n）
   - Kimi K2.6正式価格体系セクション追加（¥39/159/559）
   - Trae SOLO MTCモード・独立Desktop Web版追加
   - 通义灵码Lingma IDE独立移行セクション追加（VS Codeプラグイン廃止/Agentic Ask/NES/Inline Chat）
   - CodingPlan価格改定セクション追加（百煉Lite廃止/Token Plan時代突入）
   - 主要Agent比較表を2026年5月版に更新
   - `updated:`メタデータを2026-05-11に更新
3. **concepts/coding-plan.md** — **更新**:
   - Cursor+Lite Plan黄金パターンセクション追加
   - 二極分化トレンド追記
   - GLM-5.1統合遅延情報追加
   - `updated:`メタデータを2026-05-11に更新

### hot-topics.yaml 更新
- openclaw: last_crawled → 2026-05-11, notes更新(v2026.5.x/36kr追跡), search_hints変更なし
- china-coding-agents: last_crawled → 2026-05-11, notes更新, search_hints拡充(Cursor 3.3/Composer 2/Trae SOLO/Lingma IDE)
- coding-plan: last_crawled → 2026-05-11, notes更新(Kimi/K2.6価格/二極分化/GLM-5.1遅延)

## [2026-05-10] active-crawl-43 | Qwen SAE/QwenPaw / Doubao wiki確認 / VRAM optimization確認

### Wiki更新
1. **entities/qwen.md** — **更新**:
   - Qwen-Scope記述修正: Attention可視化→稀疏自己符号化器(SAE)ベースのModel Steering技術に修正
   - Qwen-Scope仕様追加: 7モデル対応/14組SAE重み/3300万特徴/4応用シナリオ
   - QwenPawセクション新設: CoPaw改名/GitHub★16.4K/v1.1.6リリース/MultiAgent協調/QwenPaw-Flash-9B
   - `updated:`メタデータを2026-05-10に更新
2. **concepts/doubao.md** — **更新不要**: Seedance 2.0、豆包4シリーズ、有料サブスク情報が既に十分
3. **concepts/vram-optimization.md** — **更新不要**: TriAttention、PagedAttention、KVキャッシュ解説が既に十分

### hot-topics.yaml 更新
- qwen: last_crawled → "2026-05-10", notes更新(SAE/QwenPaw追記), search_hints変更なし
- doubao: last_crawled → 2026-05-10, notes更新(既存コンテンツ確認記録)
- vram-optimization: last_crawled → 2026-05-10, notes更新(既存コンテンツ確認記録)

## [2026-05-09] active-crawl-42 | Kimi $20B funding / Tencent Hunyuan OpenRouter #1 repeat / Dify v1.14 GA

### Wiki更新
1. **concepts/kimi.md** — **更新**:
   - 資金調達セクション新設：5月7日20億ドル調達完了（美团龍珠リード）、投後評価額200億ドル超
   - ARR 4月に2億ドル突破（倍々ペース）、半年累計39億ドル調達で中国大模型スタートアップ最大
   - 旧株主（Alibaba/Tencent/五源資本）もフォロー、IPOは香港軸検討中
2. **entities/tencent-hunyuan.md** — **更新**:
   - OpenRouter週間ランキング再び1位セクション追加（5月7日週）
   - Hy3 PreviewトラフィックHy2比10倍超、CodeBuddy/WorkBuddy 16.5倍急増
   - Tencent株価3%超上昇、高盛Buy評価・目標株価HK$700
3. **concepts/dify.md** — **更新**:
   - v1.14 RC→GAに更新：5月初旬v1.14.0 GA正式リリース
   - Agent Skills/Sandbox Runtime/Skill Editor Production Ready

## [2026-05-08] active-crawl-41 | China AI Regulation / DeepSeek V4 / Coze

### Wiki更新
1. **concepts/china-ai-regulation.md** — **更新**: 第17批深度合成服務算法备案（5月6日公開）セクション追加。CAC通過式監管モデル継続。デジタル仮想人草案パブコメ終了を反映。
2. **concepts/deepseek.md** — **notes更新**: NVIDIA GB200 NVL72ベンチマーク(150+ tok/s)・Dig Watch分析。V4エコシステム成熟フェーズ。wikiページは5/4時点で十分に充実しており更新不要。
3. **concepts/coze.md** — **notes更新**: 5月新規情報なし。Coze 2.5(Agent World)が現状最新。Agent World実運用事例が出揃うまで次回再評価。

## [2026-05-07] active-crawl-40 | Qwen3.6 / Doubao Seed-2.0-lite全模态 / ChatGLM GLM-5-Turbo

### Wiki更新
1. **entities/qwen.md** — **更新**:
   - Qwen3.6-235B-A21B-previewがDeepSeek V4超え(OpenRouterベンチマーク)
   - Qwen Code v0.14.x Agent機能（子Agent自律実行・Telegram/钉钉連携）
   - Qwen OAuth無料枠終了→API完全移行
   - 通义灵码Lingma IDE独立版（VS Codeプラグイン非推奨）
   - 百炼Platform上Agent動的ツール呼び出し
   - Alibaba社内AI統制強化：20人CodeFreeze/OKR連動

2. **concepts/doubao.md** — **更新**:
   - Doubao-Seed-2.0-lite全模态アップグレード（5月6日）—初の全模态理解モデル
   - 音声/動画/画像/テキスト統合、19言語音声認識、14言語翻訳
   - HiPhO/MedXpertQA等高階学術推論でPro超え
   - Gemini 3.1 Pro超えの音声理解
   - GUI操作（Browser Use/Computer Use）対応
   - 豆包有料サブスク3段階（68/200/500元月額、4月27日発表）
   - 豆包車載AI 700万台搭載（北京車展4月24日）
   - 月活2.27億・DAU1億突破（中国AIアプリTop1）
   - 人材激励「豆包股」発行

3. **concepts/chatglm.md** — **更新**:
   - GLM-5-Turbo新登場（Agent/龙虾特化訓練層最適化モデル）
   - Scaling Pain技術ブログ公開（4月30日）：Agent推論スループット132%向上
   - 異常出力率万分の十数→万分の三未満に改善
   - GLM-5.1: SWE-bench Pro 58.4%(GPT-5.4超え), 744B MoE, MIT
   - Z.aiブランディング・OpenClaw/Hermes対応継続

### hot-topics.yaml 更新
- qwen: last_crawled → "2026-05-07", notes更新（Qwen3.6-235B, Lingma IDE, 社内AI統制）, search_hints拡充
- doubao: last_crawled → 2026-05-07, notes更新（Seed-2.0-lite全模态, 有料サブスク3段階）, search_hints拡充
- chatglm: last_crawled → 2026-05-07, notes更新（GLM-5-Turbo, Scaling Pain）, search_hints拡充

### チェックポイント
- run_id: 20260507T050800Z
- source: active-crawl (hot-topics.yaml)

## [2026-05-06] active-crawl-39 | MCP中国生態 / Vibe Coding → Agentic Engineering

### Wiki更新
1. **concepts/mcp-china.md** — **大幅更新**:
   - Anthropic公式MCP実践ガイド（Tool Searchで85%+トークン削減、3パターン接続フレームワーク: 直連API/CLI+Skills/MCP+Skills）
   - Cloudflare 2ツールx2500エンドポイント実装（MCPの正しい使い方の参照実装）
   - MCP SDK月間ダウンロード3億回（年初1億→3億）
   - 中国コミュニティ「沈静化＝成熟」評価（腾讯云开发者社区2026年5月）
   - コミュニティ三大批判vs Anthropic回答の比較表
   - MCP + Skillsパッケージング（Canva/Notion/Sentry）
   - MCP+A2A+AP2+ACPエコシステム拡大、MCP成熟化フェーズ表

2. **concepts/vibe-coding-china.md** — **大幅更新**:
   - Karpathy@Sequoia AI Ascent 2026（4/30）核心メッセージ: 「思考外注可但理解不可」「LLM是幽灵不是動物」
   - Vibe Coding第1世代 vs Agentic Engineering第2世代の比較表
   - Ahmed E. Hassan SE 3.0 (SASE) フレームワーク: ACE/AEE/BriefingScripts/MentorScripts/MRP/CRP
   - SE 1.0→2.0→3.0世代区分表
   - Tony Bai「From Vibe-Coding to Agentic Engineering」(5/2) 移行3段階・7生存ルール
   - 中国コミュニティの反響（通义灵码SE 3.0対応予告）

### hot-topics.yaml 更新
- mcp-china: last_crawled → 2026-05-06, notes更新（Anthropicガイド・Cloudflare・SDK 3億・A2A/AP2/ACP）
- vibe-coding-china: last_crawled → "2026-05-06", notes更新（Karpathy Sequoia・SE 3.0・Tony Bai）
- search_hints拡充（両トピック）

### チェックポイント
- run_id: 20260506T050800Z
- source: active-crawl (hot-topics.yaml)

### Wiki更新

1. **concepts/hifloat4-format.md** — 新規:
   - HiFloat4（華為Ascend NPU用4bit訓練フォーマット）vs MXFP4比較
   - BF16比相対誤差: HiF4≈1.0% vs MXFP4≈1.5%
   - RHTのみでBF16損失1%以内到達（MXFP4はRHT+確率的丸め+トランケーションフリースケーリング必要）
   - OpenPangu-1B / Llama3-8B / Qwen3-MoE-30Bで検証
   - 輸出規制下の中国ハード効率化トレンドの重要な兆候

2. **concepts/badskill-agent-backdoor.md** — 新規:
   - BadSkill: AIエージェントスキルエコシステムへのサプライチェーン攻撃
   - Model-in-Skill Poisoning手法（スキル内のモデルにバックドア埋め込み）
   - 攻撃成功率99.5%、必要汚染率3%（華中科技大学・リーハイ大学）
   - 既存プロンプトインジェクション防御では無力
   - Cursor/Dify/OpenClawのSkillsエコシステムに構造的脆弱性

### Take decisions
- Import AI 454: HiFloat4, Automated Alignment Researchers, Kimi K2.5安全評価 → **HiFloat4** を新規ページ化
- China AI Bulletin 3: BadSkill, NDRC-Manus, Human-Like AI規制 → **BadSkill** を新規ページ化
- 他はreference/skip（既存ページでカバー済み）

### チェックポイント
- run_id: 20260505T040059Z
- source: newsletter-triage (Import AI 454, China AI Bulletin 3)

## [2026-05-05] active-crawl-38 | China AI Agent Ecosystem / AI Coding Assistants

### Wiki更新
1. **concepts/china-ai-agent-ecosystem.md** — 更新:
   - 2026年5月最新動向セクション追加（推論爆発・GPU逼迫・DeepSeek階層化）
   - 推論がAI総需要の2/3に(Deloitte)、GPUレンタルH200+25-30%高騰
   - DeepSeek V4 $0.30/MTok vs GPT-5.5 $30/MTok 100倍格差で階層型Agentアーキテクチャ
   - OpenClaw12脆弱性クラス(36kr)・SOEが生OpenClaw禁止
   - 深圳/合肥政府が一人会社に最大1000万元補助金

2. **concepts/china-ai-coding-assistants.md** — 更新:
   - 2026年5月最新動向セクション追加
   - Trae SOLO独立Desktop/Webアプリ化 + MTC(More Than Coding)モード
   - 通义灵码5月アップデート: Agentic Ask / NES / Inline Chat / Lingma IDE正式版
   - VS Codeプラグイン非推奨化・Lingma IDE移行
   - VS Code 1.115標準Agent機能・ofox.ai仲介普及

### hot-topics.yaml更新
- china-ai-agent-ecosystem: last_crawled → 2026-05-05, search_hints/notes更新
- china-ai-coding-assistants: last_crawled → 2026-05-05, search_hints/notes更新

## [2026-05-04] active-crawl-37 | DeepSeek識圖模式 / Tencent Hunyuan数字中国峰会 / Dify資金調達・v1.14 RC

### Wiki更新

1. **concepts/deepseek.md** — 大幅更新:
   - V4に識圖模式（Thinking with Visual Primitives）リリース（7000倍圧縮）
   - 36kr報道：百度出資交渉失敗後独自調達、V4学習過程で大規模障害、創業8年目で初の自律収益
   - 無錫市AI基盤にDeepSeek採用（500+模型・120+画像認識モデル）
   - WPS Office×DeepSeek導入
   - OpenRouter競合激化

2. **entities/tencent-hunyuan.md** — 更新:
   - Hy3 Previewが数字中国建設峰会で実機初展示（WorkBuddy/QClaw/OpenClaw等5製品）
   - WorkBuddy: 1分でWeChat Work接続のデスクトップAgent
   - QClaw: Hermes対応/DeepSeek V4-Pro切替可能コンシューマーAgent
   - SkillHub AI Skillsコミュニティ発表
   - 5製品が中国信通院安全認証首批通過

3. **concepts/dify.md** — 大幅更新:
   - 3000万ドルPre-Series A調達（紅杉HSG主導、累計4150万ドル、評価額1.8億ドル）
   - v1.14 RC: 新Agent x Skills（Sandbox Runtime/Skill Editor/@mentions/Pull a Variable）
   - v1.13.0: Human-in-the-Loop（Human Input node）
   - v1.9.2: 双方向MCP対応（外部MCP接続＋DifyアプリをMCP Server化）
   - Creator Center & Template Marketplace（3月）
   - 日本: 京進グループと教育・介護AI協業
   - Global 140万+デバイス/2000+チーム/280企業

### hot-topics.yaml 更新
- deepseek: last_crawled → 2026-05-04, notes更新（識圖模式・36kr分析・無錫導入）
- tencent-hunyuan: last_crawled → 2026-05-04, notes更新（数字中国峰会展示・WorkBuddy/QClaw）
- dify: last_crawled → 2026-05-04, notes更新（資金調達・v1.14 RC・日本協業）

### チェックポイント
- run_id: 20260504T050600Z
- source: active-crawl (hot-topics.yaml)

## [2026-05-03] active-crawl-36 | Kimi K2.6 OpenRouter爆発 / Coding Plan市場激変 / Doubao 4.0

### Wiki更新

1. **concepts/kimi.md** — 大幅更新:
   - K2.6: OpenRouter週間1.88兆トークン処理（全球1位、トークン量ベースでClaudeCode+OpenCode+Cursor+Copilot+Codex合計の341%）
   - KVV（K2.6 Vision-enhanced Variant）新プロダクト公開
   - PrfaaS（Preference-as-a-Service）: Preference Optimization・Test Assertion・Reward Modelパッケージ
   - K3開発詳細: 2.5Tパラメータ・KDA(Kernel Decomposed Attention)注意機構・Q3 2026リリース予定
   - $100M ARR / $18B評価額 / 従業員150名の企業指標
   - 競合ポジショニング表追加（vs DeepSeek V4 Pro $1.74/Mトークン / Qwen3.6 Max）
   - search_hints拡充

2. **concepts/coding-plan.md** — 大幅更新:
   - 2026年5月市場激変（阿里百煉Lite完全廃止、智譜GLM二度値上げ(+40%)、火山方舟日次フラッシュセール化）
   - MiniMax「Token Plan」リブランド
   - 小米MiMo参入（2026.04.03リリース）
   - Kimi Code CLI料金体系（¥39/159/559）
   - おすすめ選択肢表: MiniMax ¥29(予算)・火山方舟¥40-200(Claude Code)・Kimi ¥39-559(長時間)
   - search_hints拡充

3. **concepts/doubao.md** — 更新:
   - 豆包4.0リリース: 動画分析・ローカルオフラインAI・一発购物EC統合
   - 月活2.27億・リテンション率44.5%（中国AIアプリ1位）
   - 静默アップグレードで128Kコンテキスト対応

### hot-topics.yaml 更新
- kimi: last_crawled → 2026-05-03, notes更新（K3 2.5T/KDA詳細、OpenRouter1位データ）
- coding-plan: last_crawled → 2026-05-03, notes更新（価格競争激化の詳細）
- doubao: last_crawled → 2026-05-03, notes更新（豆包4.0詳細）

### チェックポイント
- run_id: 20260503T051300Z
- source: active-crawl (hot-topics.yaml)

## [2026-05-02] inbox-triage-batch-2 | 36kr/Juejin記事の解析・Wiki統合

### Wiki更新
1. **concepts/opencode.md** — **新規**: 94.4k StarのCLI AI開発ツール（複数モデル対応、MCP統合、中国国内利用可能）
2. **concepts/wukong-vs-openclaw.md** — **新規**: 阿里悟空vsOpenClaw比較（企業級vs個人開発者向け、RealDoc、ClawHub互換性）
3. **concepts/opus-4-7-regression.md** — **新規**: Claude Opus 4.7性能低下論争（自适应推理、ベンチマーク後退、幻覚問題）
4. **concepts/claude-design.md** — **新規**: AnthropicのAIデザインツール参入（Figma株価7%下落、IPO準備、Mike Kriegerの関与）
5. **concepts/apple-support-ai.md** — **新規**: Apple Supportアプリv5.13のClaude.md漏洩事件（双バックエンドAI/人間切替システム）

### 処理inbox記事
- `inbox/36kr/Anthropic-亲手杀死-Figma` → claude-design.md
- `inbox/36kr/Claude-Opus-4.7-全网差评` → opus-4-7-regression.md
- `inbox/36kr/Claude-Code-桌面版烂爆了` → opus-4-7-regression.md
- `inbox/36kr/苹果官方App误打包Claude.md` → apple-support-ai.md
- `inbox/36kr/马斯克翻车了-蒸馏ChatGPT` → 马斯克/ChatGPT関係は既存トピックでカバー
- `inbox/juejin/OpenCode-94.4k-Star` → opencode.md
- `inbox/juejin/阿里悟空vsOpenClaw` → wukong-vs-openclaw.md

### index.md統計修正
- エンティティ: 59（変動なし）、コンセプト: 95 → 113、ダイジェスト: 8 → 7、ページ: 9（変動なし）

### スコア
- take: 5（新概念5件）、archive: 0（inboxは残してURL保持）

### チェックポイント
- run_id: 20260502T220000Z
- source: inbox-triage

## [2026-05-02] wiki-health-audit | index.md統計修正 + inboxトリアージ開始

### 監査結果
- **Skeleton Entities**: 0件 — 全エンティティ充実済み ✅
- **Stale Pages (>30日)**: 0件 — すべて最新 ✅
- **Orphan Pages**: 0件 — index.mdと整合 ✅
- **Raw Articles (未キュレーション)**: 0件 ✅
- **source_lang 監査**: 5件 `en`（kilo, llama-meta, turboquant, chinai-newsletter, coding-harness-benchmark）— すべて正当（英語ソース）✅

### index.md 統計修正
- エンティティ: 62 → **57**（実数と同期）
- コンセプト: 94 → **90**（実数と同期）
- ダイジェスト: 8（変動なし）
- ページ: 2（変動なし）

### バックログ: Inbox 1,268件
- juejin: 342件（🔴高優先）、36kr: 225件（🔴高優先）
- v2ex: 592件（🟡20%通過率で厳格フィルタ）
- wechat-media: 109件（🟠中優先）
- newsletters: 66件、daily_digests: 18件

### スコア
- take: 0（本バッチは統計修正のみ。inboxトリアージは次フェーズ）

### チェックポイント
- run_id: 20260502T210417Z
- source: wiki-health-audit

## [2026-05-02] openclaw-wiki-enrichment | inbox記事活用による大型拡充

### Wiki更新

1. **entities/openclaw.md** — **大幅エンリッチメント**:
   - 阿里「悟空」との競合比較表追加（RealDocファイルシステム、企業級セキュリティ、OPT Skills、OpenClawスキル互換性）
   - 阿里云Coding Plan統合詳細（按次課金、Qwen-3.5/Kimi-K2.5/GLM-4.7、OpenClaw設定例、sk-sp-キー形式）
   - Agent Loopの工程論的位置づけ（推理循環 vs 永続実行、LangGraph/Temporalとの比較表）
   - ClawHubエコシステム（26,000+スキル、SHA-256検証）
   - SOUL.md、Active Memory、People Wiki、Commitments、プロバイダー追加、Codex Computer Use連携
   - 中国語圏立ち位置セクション大幅拡充

### 処理inbox記事
- `inbox/juejin/2026-04-29-体験完阿里-悟空` → 悟空比較セクション
- `inbox/juejin/2026-04-30-阿里出手了-CodingPlan` → 阿里云統合セクション
- `inbox/juejin/2026-04-28-谁才真正拥有-Agent-Loop` → Agent Loop分析セクション
- `inbox/juejin/2026-04-29-用-OpenClaw-实现小红书自动发帖` → ClawHub参考
- `inbox/juejin/2026-04-22-OpenClaw-入门到放弃` → 参考
- `inbox/juejin/2026-04-27-给openclaw龙虾造了间像素办公室` → 参考

### スコア
- take: 1 (openclaw.mdエンリッチメント)
- archive: 14 (OpenClaw関連inbox記事を処理済みアーカイブ)

### チェックポイント
- run_id: 20260502T061500Z
- source: inbox-enrichment

## [2026-05-02] active-crawl-35 | OpenClaw急成長・Cursor 3 Design Mode / 零一万物海外展開

### Wiki更新

1. **entities/openclaw.md** — **大幅更新**:
   - GitHub★85K→367K急成長追跡（前回比+331%）
   - v2026.4.25-v2026.4.29リリース反映: SOUL.md（キャラクター/ペルソナシステム）
   - ClawHub（SHA-256完全性検証プラグインマーケットプレイス）
   - People Wiki（キャラクターカード・関係グラフ・出典追跡）
   - Commitments機能（ハートビート配送フォローアップリマインダー）
   - NVIDIA/Cerebras/DeepInfraプロバイダ追加
   - Codex Computer Use统合、QQBot/Yuanbaoチャネル対応
   - Gateway起動高速化（25-30s→約2s）
   - 中国移動・通信学会 公式OpenClawセキュリティガイド反映

2. **concepts/china-coding-agents.md** — **更新**:
   - Cursor 3: Design Mode（Cmd+L視覚UI選択）、Git Worktree物理分離、Agents Window並列タスク管理
   - Cursor Composer 2: Kimi K2.5ベース構築、CursorBench 61.3、$50B評価
   - OpenClaw→Claude Code/Codex CLI/Gemini CLIマルチAgentオーケストレーション（tmux経由）
   - Kimi K2.6 Claw Groups: 異種Agent統括・100+ビルトインスキル

3. **concepts/yi.md** — **更新**:
   - カザフスタン大統領トカエフが李開復と会談（中央アジア進出）
   - 香港スマートガバメントイノベーションラボ入選（A-0107）
   - 2025年収益数倍成長確認
   - 李開復CEOがto B営業最前線に（CSO代行）
   - 万智2.5六大予測詳細追加（2026年=マルチエージェント元年）

### スコア
- take: 3 (全トピック処理完了)
- openclaw: deepdive → wiki大幅更新
- china-coding-agents: deepdive → wiki更新
- yi: laterals → wiki更新

### チェックポイント
- run_id: 20260502T050700Z
- source: active-crawl (hot-topics.yaml)

## [2026-05-02] newsletter-ingest | MediaTek Google TPU参入・Broadcom競合

### Wiki更新

1. **entities/mediatek.md** — **新規作成**:
   - Tech Taiwan（胡說科技）の独占報道をエントリ化
   - MediaTekがTSMC CoWoSベテラン人材集団でGoogle TPUビジネスに参入
   - 株価1ヶ月で86%急騰、リミットアップ4回
   - AI半導体サプライチェーンの構造変化（TSMC人材流出、Broadcom競合、Samsungメモリ-ファウンドリバンドリング）
   - 関連ページ: fin.md（半導体アナリスト）、gpu-sanctions-china

### スコア
- take: 1 / reference: 0 / skip: 6

### チェックポイント
- run_id: 20260502T040008Z
- source: newsletter (Tech Taiwan / Substack)

## [2026-05-01] crawl-triage | Codex国内利用/GLM-4.7レビュー/Claude Code効率化/LLMセキュリティ入門

### Wiki更新

1. **concepts/china-local-deployment.md** — 更新:
   - Codexローカルインストールの実践報告追加（Juejin: 哪吒编程）
   - CodexがClaude Codeを人気で上回るコミュニティ評価を追加

2. **entities/glm-zhipu.md** — 更新済み（2026-04-21 GLM-4.7フロントエンドレビュー既に反映済）

3. **entities/claude-code.md** — 更新済み（2026-04-19 効率化10選Tips既に反映済）

4. **concepts/llm-security.md** — **新規作成**:
   - LLMアプリケーションセキュリティの4大脅威（Prompt Injection、Jailbreak、データ漏洩、出力検証）
   - ByteDance技術チームによるLLMセキュリティ入門記事の整理
   - CVE-2026-4539 LangChain Prompt Injection脆弱性の文脈化
   - 中国開発者コミュニティのプライバシー意識と「防君子不防小人」議論
   - Anthropic潜在意識伝染研究との関連性整理

5. **concepts/china-coding-agents.md** — 更新済み（Codexの人気上昇動向は既存ページに反映済）

### スコア
- take: 5 / reference: 5 / skip: 10

### チェックポイント
- run_id: 20260501T090133Z
- source_counts: juejin=313, 36kr=210, v2ex=550, wechat-media=96

## [2026-05-01] active-crawl-03 | Qwen3.6戦略転換・Qwen Code / 中国ローカルデプロイ最新動向 / VRAM最適化新技術

### Wiki更新

1. **entities/qwen.md** — 更新:
   - Qwen3.6-Max-Previewクローズドウェイト化（Alibaba OSS→プロプライエタリ戦略転換）
   - Qwen Code v0.14.x: 子Agent実行、Tool並列、Telegram/钉钉/WeChat統合リモート制御
   - Qwen OAuth無料枠終了（2026.04.15）
   - Qwen3.6-27B/35B-A3BはOllama/vLLMでローカル実行対応

2. **concepts/china-local-deployment.md** — 更新:
   - Ollama 169k Stars、v0.17.7リリース（マルチモデル同時実行）
   - Qwen3.6-35B-A3B ローカル推論: アクティブ3B/RTX4090フル動作
   - DeepSeek-V4 ローカル推論: 昇騰910C 8基~50tok/s
   - 検索ヒント拡充

3. **concepts/vram-optimization.md** — 更新:
   - Qwen3.6-35B-A3B MoE VRAM特性(~12GB/Q4)、RTX 4060 Ti(8GB)でも短コンテキスト動作
   - DeepSeek-V4 Engram Memory: 100K+トークン推論でKVキャッシュ40%削減
   - TriAttention(MIT/NVIDIA/ZJU): 全Attention同等品質、スループット2.5倍

## [2026-04-30] wiki-entity-create | Kilo（キロコード）— オープンソースAIコーディングプラットフォーム

### エンティティ新規作成
- **entities/kilo.md** — 新規: Kilo Code Inc.のプロフィール、主要プロダクト（Kilo Code/KiloClaw/Kilo Gateway/PinchBench）、経営哲学「Kilo Speed」、資金調達状況（$8Mシード/2025年12月）、競合比較表

## [2026-04-30] active-crawl-02 | DeepSeek V4値下げ・増資・CAICTテスト / Tencent Hunyuan OpenRouter1位・組織再編 / ChatGLM-5.1詳細・決算・Z.ai

### Wiki更新

1. **concepts/deepseek.md** — 更新:
   - V4全系列API価格大幅引き下げ（キャッシュ¥0.02/百万tokens、業界最安）
   - DeepSeek増資（1000万→1500万元）・梁文鋒出資比率34%上昇（間接含む84.29%）
   - CAICT国産化適合テスト正式開始（華為昇騰・寒武紀対応）
   - 株式市場への影響：競合株下落・算力株急騰

2. **entities/tencent-hunyuan.md** — 更新:
   - OpenRouter全球API呼び出し量1位獲得（2026年4月29日）
   - 和平精英AI NPC統合詳細
   - 姚順雨5大ブロック組織再編（事前/事後/Infra/評価/Frontier）
   - 50+実業務評価Benchmark独自構築・業界標準放棄
   - Hy3.0正式版5-6月リリース予定
   - 月額28元〜個人プラン・内製Inference

3. **concepts/chatglm.md** — 更新:
   - GLM-5.1詳細（744B MoE/200K ctx/128K出力/MIT/8h自律実行/655反復/SWE-bench Pro 58.4%）
   - GLM-5V-Turboリリース（視覚→コード生成マルチモーダル）
   - 2025年度決算（収入7.24億元+132%/MaaS ARR約17億60倍増/API粗利18.9%）
   - Q1 API値上げ83%→呼び出し量400%増
   - Coding Plan無制限週次クォータ廃止（2026.04.30）
   - Z.aiブランディング・OpenClaw/Hermes/SillyTavern正式対応
   - DeepSeek V4競合の株価影響

### hot-topics.yaml 更新
- deepseek: last_crawled → 2026-04-30
- chatglm: last_crawled → 2026-04-30
- tencent-hunyuan: last_crawled → 2026-04-30

### チェックポイント: 20260429T210136Z
- **収集数**: v2ex:508, juejin:270, 36kr:173, wechat-media:66, newsletters:65, daily_digests:15, zhihu:0
- **Triage decisions**: ✅Take:10 / ⚠️Reference:7 / ❌Skip:3

### Wiki更新

1. **entities/fudan-nlp-agent-survey.md** — 更新:
   - 复旦NLP团队80ページAgent総説の出典追加
   - AI智能体の現状と未来に関する包括的レビュー

2. **concepts/harness-engineering.md** — 更新:
   - 清华NLP実験室による流程自動化新范式の出典追加
   - Agentによる人力解放の具体的手法

3. **pages/mcp-protocol.md** — 更新:
   - Claude Code×MCPツール実用ガイド出典追加
   - 画像認識・検索・ドキュメント参照の統合方法

4. **concepts/agent-skills.md** — 更新:
   - 「Prompt已死、Skill当立」議論出典追加（isArray, Juejin 62いいね）
   - Cursor AI Skills×Flutter自動生成実戦出典追加

5. **entities/glm-zhipu.md** — 更新:
   - GLM-4.7前端実測レビュー出典追加（AI袋鼠帝, Juejin 17いいね）
   - 「前端审美确实能打」開発者評価の反映

6. **entities/tencent-ai.md** — 更新:
   - 騰訊AI不安・QQボット戦略分析出典追加
   - 10億元投資の混元大モデル vs ユーザーは旧QQボットを好むパラドックス

7. **concepts/in-context-learning.md** — 更新:
   - Meta版ChatGPT長文脈継続的プレトレーニング出典追加
   - 基礎LLMの長文脈処理改善手法

8. **pages/openai-codex-infrastructure.md** — 更新:
   - 中国国内Codexローカルインストール・GPT-5-Codex利用出典追加
   - V2EX SSH遠隔開発機能情報の確認

9. **concepts/vibe-coding.md** — 更新:
   - Vibe Coding概念大全出典追加（包括的概念リファレンス記事）

10. **entities/claude-code.md** — 更新:
    - Claude Code効率化10選出典追加

### Take処理済み（10件）

| # | アイテム | ソース | Wiki更新 |
|---|----------|--------|----------|
| 1 | 复旦NLP团队发布80页大模型Agent综述 | wechat-media | `entities/fudan-nlp-agent-survey.md` → 出典追加 |
| 2 | 清华NLP实验室发布流程自动化新范式 | wechat-media | `concepts/harness-engineering.md` → 出典追加 |
| 3 | MCP 神器推荐：让 Claude Code 能看图 | juejin | `pages/mcp-protocol.md` → 出典追加 |
| 4 | 继续堆 Prompt，真的不如早点学 Skill | juejin | `concepts/agent-skills.md` → 出典追加 |
| 5 | GLM-4.7 上手初测：前端审美确实能打 | juejin | `entities/glm-zhipu.md` → 出典追加 |
| 6 | 腾讯的 AI 焦虑，藏在十年前的 QQ 机器人里 | juejin | `entities/tencent-ai.md` → 出典追加 |
| 7 | Meta版ChatGPT背后的技术: 持续预训练 | wechat-media | `concepts/in-context-learning.md` → 出典追加 |
| 8 | 本地安装Codex，国内直接使用GPT-5-Codex | juejin | `pages/openai-codex-infrastructure.md` → 出典追加 |
| 9 | Vibe Coding 概念大全 | juejin | `concepts/vibe-coding.md` → 出典追加 |
| 10 | Claude Code 效率翻倍指南:10个隐藏更新 | juejin | `entities/claude-code.md` → 出典追加 |

### Reference処理済み（7件）
- Cursor AI Skills×Flutter実戦 → `concepts/agent-skills.md`（補足材料）
- Cursor実践者年次振り返り → `concepts/china-ai-coding-assistants.md`（参考）
- JetBrains IDEAでのClaude Code統合 → `entities/claude-code.md`（参考）
- RAG技术全栈指南第一章 → `concepts/rag.md`（基礎内容重複）
- Codex詳細攻略入門 → `pages/openai-codex-infrastructure.md`（ローカルインストール記事と重複）
- Codex App SSH機能追加 → `pages/openai-codex-infrastructure.md`（開発者コミュニティ反応）
- LLM安全入門 → `concepts/mcp-security.md`（基礎的内容）

### Skip処理済み（3件）
- deep research生成報告品質議論 → V2EX雑談スレッド、wiki価値なし
- OpenAI论坛Google UK Plus濫用举报 → 中国AIエコシステム無関係
- （その他断片的意見交換）

### トップトピック
1. **复旦NLP 80ページAgent総説** — AI智能体の現状と未来に関する包括的レビュー
2. **清华NLP流程自動化新范式** — Agentによる人力解放の具体的手法
3. **Prompt→Skillパラダイムシフト** — 「Prompt已死、Skill当立」中国開発者コミュニティで拡散
4. **GLM-4.7前端実測** — 智譜AIのフロントエンド生成能力が高評価

## [2026-04-29] crawl-triage-02 | OpenAI戦略転換/Codex SSH/MCP統合/騰訊AI不安

### チェックポイント: 20260429T090212Z
- **収集数**: v2ex:497, juejin:256, 36kr:168, wechat-media:65, newsletters:65, daily_digests:15, zhihu:0
- **Triage decisions**: ✅Take:5 / ⚠️Reference:5 / ❌Skip:10（本バッチ処理分）

### Wiki更新

1. **entities/openai.md** — 大幅更新:
   - OpenAIのクラウド戦略転換（Microsoft Azure独占権終了→Amazon AWS移行）
   - AnthropicとのARR逆転（OpenAI $25B vs Anthropic $30B+、2026年3月）
   - 企業評価比較（OpenAI $8,530億 vs Anthropic $1兆）
   - OpenRouter Token使用量比較（GPT 28.24兆/11.2% vs Claude 37.27兆/14.8%）
   - GPT-5.5リリース（4/23）、Amazonとの$1,380億/8年契約
   - 業界構造への影響（Azure売上10%依存、AWS首位堅持）

2. **pages/openai-codex-infrastructure.md** — セクション追加:
   - Codex AppのSSH遠隔開発機能（V2EX発見情報）
   - `~/.codex/config.toml`設定方法（`[features] remote_connections = true`）
   - 中国国内でのCodexローカルインストールガイド（`npm install -g @openai/codex`）
   - GPT-5-Codex直接利用方法

3. **concepts/mcp.md** — セクション追加:
   - Z.AI（智譜AI）製MCPサーバー（zai-mcp-server/GLM-4.6Vベース）
   - web-reader、web-search-primeツールのClaude Code統合
   - 画像認識MCPサーバーの実践例

4. **entities/tencent-ai.md** — セクション追加:
   - 騰訊のAI不安と10年前のQQボット戦略分析
   - 10億元投資の混元大モデル vs ユーザーは旧QQボットを好むパラドックス
   - 微信群への混元大モデル投入とユーザー反応のギャップ

### Take処理済み（5件）

| # | アイテム | ソース | Wiki更新 |
|---|----------|--------|----------|
| 1 | 被Anthropic超车的OpenAI-正在远离微软-靠近亚马逊 | 36kr | `entities/openai.md` → クラウド戦略転換詳細追加 |
| 2 | 本地安装Codex，国内直接使用GPT-5-Codex | juejin | `pages/openai-codex-infrastructure.md` → ローカルインストールガイド追加 |
| 3 | 以防你不知道 Codex App 偷偷加了 SSH 远程开发功能 | v2ex | `pages/openai-codex-infrastructure.md` → SSH機能追加 |
| 4 | MCP 神器推荐：让 Claude Code 能看图、能搜索、能查文档 | juejin | `concepts/mcp.md` → Z.AI MCPサーバー統合追加 |
| 5 | 腾讯的 AI 焦虑，藏在十年前的 QQ 机器人里 | juejin | `entities/tencent-ai.md` → AI不安分析追加 |

### Reference処理済み（5件）
- 复旦NLP 80ページAgent総説 → `entities/fudan-nlp-agent-survey.md`（既存ページ確認済み）
- 达摩院SpokenWOZ → `concepts/spokenwoz.md`（既存ページ確認済み）
- Meta LLM長コンテキスト継続的プレトレーニング → `entities/llama-meta.md`（既存ページ確認済み）
- Cursor AI Skills×Flutter実戦 → `concepts/agent-skills.md`（補足材料）
- n8n自動化ワークフロー → `concepts/china-ai-agent-ecosystem.md`（参考事例）

### Skip処理済み（10件）
- deep research品質議論 → 断片的意見交換、wiki価値低い
- GPT 6.0リリース噂 → 信頼性低く、wiki記録対象外
- 低价GPT脆弱性議論 → 具体的な技術情報なし
- AI00ランキング記事 → 日次重複（4/26〜4/29に4回）、詳細技術情報なし
- AI Agent入門解説 → 日次重複、既存ページでカバー済み
- LLM浪潮下的AIAgent众生相 → 日次重複、一般的な総説
- Microsoft WizardLMインターン募集 → 採用情報、wiki対象外
- LangChain入門記事（2023年）→ 古く、既存ページでカバー済み
- Vibe Coding概念大全 → 既存ページで包括的にカバー済み

### トップトピック
1. **OpenAIクラウド戦略転換** — Azure独占権喪失、Amazon AWSへの$1,380億契約、AnthropicとのARR逆転
2. **Codex実機能進化** — SSH遠隔開発機能追加、中国国内ローカルインストール可能に
3. **MCP実統合** — Z.AI製MCPサーバー（画像認識/検索/読込）のClaude Code連携
4. **騰訊AI不安** — 10億元投資の混元大モデル vs ユーザーは旧QQボットを好むパラドックス

## [2026-04-29] active-crawl-29 | Vibe Coding认知债/規制詳細/オープンソースモデルラッシュ

### 処理概要
- **トリガー**: hot-topics.yaml active-crawl (11:00 JST)
- **処理トピック**: vibe-coding-china (high), china-ai-regulation (high), china-open-source-ai (medium)
- **更新/作成ページ**: 3ページ更新

### Wiki更新

1. **concepts/vibe-coding-china.md** — 更新（認知債務セクション追加）:
   - 認知債務（Cognitive Debt）の定義とフレームワーク追加
   - 36kr三段階衰退曲線（探索期→プラトー→衰退期）
   - Anthropic RCT: AI支援でコード理解が1.7倍低下
   - Triple Debt Model（Storey 2026, arXiv:2603.22106）
   - Collina 1.9万行PR事件（Node.jsメンテナー）
   - 中国コミュニティの反応（V2EX/Juejin/WeChat）

2. **concepts/china-ai-regulation.md** — 更新（新規2規制の詳細追加）:
   - AI拟人化互动服务管理暂行办法（2026.07.15施行）: 世界初のAI情感陪伴専用規制
     - 禁止行為8条、未成年人保護（虚拟亲属/伴侣禁止）、罰則体系
   - AI科技伦理审查与服务办法（工信部联科〔2026〕75号）: 十部門連名
     - 4段階審査（一般/简易/专家复核/应急72時間）
     - 3類型高リスク活動（人機融合・社会輿論誘導・高度自主意思決定）
     - 国家科技倫理登記プラットフォーム

3. **concepts/china-open-source-ai.md** — 更新（4月後半リリースラッシュ追加）:
   - DeepSeek V4 Preview (4/24): 1M ctx/MoE/Ascend対応/オープンソース
   - 腾讯混元 Hy3 Preview (4/23): 295B MoE/256K ctx/全製品即時展開
   - Qwen3.6-35B-A3B (4/16): SWE-Bench 73.4/RTX4090動作
   - MiniMax 2.7 (4/12): SWE-Pro 56.22%/オープンソース
   - **Qwen3 全8モデル (4/29)**: 235B/30B/32B/14B/8B/4B/1.7B/0.6B
     - AIME25 81.5（オープンソース新SOTA）
     - ルールベースRL（GRPO非依存）/36兆トークン事前訓練
   - 中国OSS勢力図（Alibaba vs DeepSeek二極化）

### チェックポイント: 20260428T210202Z
- **収集数**: v2ex:482, juejin:241, 36kr:153, wechat-media:50, newsletters:65, daily_digests:14, zhihu:0
- **Triage decisions**: ✅Take:15 / ⚠️Reference:3 / ❌Skip:2（本バッチ処理分）
- **処理済み**: 15件すべて wiki セクション追加として反映

### Take処理済み（15件）

| # | アイテム | ソース | Wiki更新 |
|---|----------|--------|---------|
| 1 | 我用Claude Code搭了个四个AI的团队 | juejin | `concepts/agent-team-swarm/index.md` → 実装パターン詳細追加 |
| 2 | 手把手写一个 MCP Server：30分钟 | juejin | `concepts/mcp-chinese-tools.md` → 実践開発ガイド追加 |
| 3 | 继续堆 Prompt，真的不如早点学 Skill | juejin | `concepts/agent-skills.md` → パラダイムシフト議論追加 |
| 4 | Claude4.6还是牛，给GLM5出了10个毒题 | juejin | `pages/industry-trends.md` → 最新動向追加 |
| 5 | IDEA 里终于能爽用 Claude Code了 | juejin | `concepts/china-coding-agents.md` → IDE統合追加 |
| 6 | Kimi成小甜甜，GLM变牛夫人 | juejin | `pages/industry-trends.md` → 競争図変化追加 |
| 7 | n8n工作流：一键变小红书科普卡片 | juejin | `concepts/china-ai-agent-ecosystem.md` → 自動化WF追加 |
| 8 | 本地安装Codex，国内直接使用GPT-5-Codex | juejin | `concepts/china-local-deployment.md` → 国内利用追加 |
| 9 | GLM-4.7 上手初测：前端审美确实能打 | juejin | `entities/glm-zhipu.md` → 実測レビュー追加 |
| 10 | 手握GLM,MiniMax 一堆 Key，却只开一个 Claude | juejin | `concepts/model-pricing.md` → 経済性分析追加 |
| 11 | Cursor AI Skills 实战：自动生成 Flutter | juejin | `concepts/agent-skills.md` → Flutter実戦追加 |
| 12 | RAG 技术全栈指南 第一章 | juejin | `pages/rag-vector-db.md` → 実践ガイド追加 |
| 13 | 腾讯的 AI 焦虑，藏在十年前的 QQ 机器人里 | juejin | `entities/tencent-ai.md` → 戦略分析追加 |
| 14 | Claude Code 效率翻倍指南:10个隐藏更新 | juejin | `entities/claude-code.md` → Tips追加 |
| 15 | Vibe Coding 概念大全 | juejin | `concepts/vibe-coding.md` → 概念リファレンス追加 |

### Reference処理済み（3件）
- 复旦NLP 80ページAgent総説 → `entities/fudan-nlp-agent-survey.md`（既存ページ確認済み、内容重複の可能性）
- 达摩院SpokenWOZ → `concepts/spokenwoz.md`（既存ページ確認済み、2023年記事で新規価値限定）
- LLM安全入門 → `concepts/ai-safety-subconscious.md`（既存ページ確認済み、2024年記事で情報古い可能性）

### Skip処理済み（2件）
- OpenSolon v3.8リリース → JavaフレームワークAIトピック無関係
- V2EX Plusサブスクリプション不満 → 一時的雑談、持続的wiki価値なし

### トップトピック
1. **4AIチーム協調開発** — Claude Codeでのマルチエージェント協調実装パターン（ファイル通信・チェックポイント・Token節約75%）
2. **Prompt→Skillパラダイムシフト** — 「Prompt已死、Skill当立」中国開発者コミュニティで拡散
3. **MCP Server実戦開発** — 30分PDFリーダー構築チュートリアル（TypeScript+pdf-parse）
4. **中国LLM競争図変化** — Kimi優位→GLM下降→Claude追越、Claude 4.6 vs GLM-5毒題チャレンジ
5. **IDE統合の進化** — JetBrains IDEAでのClaude Code実用化（claude-code-acpアダプター）



## [2026-04-28] crawl-triage-01 | GLM-5开源/Doubao-Seed-2.0/CodingPlan/Codexローカル/MCP/Prompt vs Skill/Agent Swarm

### チェックポイント: 20260428T090135Z
- **収集数**: v2ex:470, juejin:226, 36kr:144, wechat-media:49, newsletters:65, daily_digests:14
- **Triage decisions**: ✅Take:10 / ⚠️Reference:10 / ❌Skip:0（本バッチ処理分）

### Take処理済み（10件）

| アイテム | ソース | Wiki更新 |
|----------|--------|---------|
| 智谱GLM-5开源（744B/SWE-bench 77.8） | juejin | `entities/glm-zhipu.md` → 既存ページが既に包括的カバー、更新不要 |
| 豆包2.0来了（中国版Trae無料） | juejin | `entities/doubao.md` → 更新済み |
| 阿里出手了（CodingPlan按請求課金） | juejin | `concepts/coding-plan.md` → 既存ページが既に詳細、更新不要 |
| 本地安装Codex（GPT-5-Codex国内利用） | juejin | `concepts/cli-agent-patterns.md` → 更新済み |
| MCP神器推荐（Claude Code画像/検索/ドキュメント） | juejin | `concepts/mcp-chinese-tools.md` → 更新済み |
| 继续堆Prompt不如学Skill | juejin | `concepts/skills.md` → 更新済み |
| Claude Codeで4AIチーム協調開発 | juejin | `concepts/agent-team-swarm/index.md` → **新規作成** |
| 机器之心「AI00」十一月榜单（Embodied Intelligence） | wechat-media | `entities/openai.md` → 更新済み |
| 清華NLPプロセス自動化新范式 | wechat-media | `concepts/agent.md` → 更新済み |
| 腾讯AI焦虑（QQ机器人/混元） | juejin | `entities/tencent-ai.md` → Reference扱い、既存ページ参照 |

### Reference処理済み（10件）
- Cursor效率翻倍指南 → `entities/claude-code.md`
- 腾讯AI焦虑 → `entities/tencent-ai.md`
- Cursor Skills Flutter実例 → `concepts/skills.md`
- Kimi vs GLM vs Claude比較 → `comparisons/minimax-vs-kimi-moonshot.md`
- 達摩院SpokenWOZ → `concepts/spokenwoz.md`
- 复旦NLP 80ページAgentサーベイ → `entities/fudan-nlp-agent-survey.md`
- Codex SSH远程開発 → `concepts/cli-agent-patterns.md`
- Meta LLM長コンテキスト継続的プレトレーニング → `entities/llama-meta.md`
- GLM-4.7前端実測 → `entities/glm-zhipu.md`
- Deep Research効果 → `concepts/agent.md`

### Wiki更新（本バッチ）

1. **concepts/agent-team-swarm/index.md** — **新規作成**:
   - Claude Codeを使用した4AIエージェントチーム協調開発の実例
   - 単一Agentの限界（コンテキスト膨張、タスク競合）と解決パターン
   - 役割分担（PM/設計、実装A/B、テスト）
   - 協調メカニズム（タスクキュー、成果物共有、フィードバックループ）
   - V2EX/Juejinコミュニティ反応分析
   - 163いいね・258スター獲得

2. **entities/openai.md** — **セクション追加**:
   - OpenAI科学者のEmbodied Intelligence（具身知能）設立
   - 机器之心「AI00」十一月榜单報道
   - 言語モデルから物理世界相互作用への展開

3. **entities/doubao.md** — **更新済み**（前回バッチ）:
   - Doubao-Seed-2.0プログラミングモデル（Pro/Lite/Mini）
   - Agent能力・視覚理解・Skills対応

4. **concepts/cli-agent-patterns.md** — **更新済み**（前回バッチ）:
   - Codexローカル導入方法
   - GPT-5-Codex国内利用
   - SSHリモート開発機能

5. **concepts/mcp-chinese-tools.md** — **更新済み**（前回バッチ）:
   - Claude CodeのMCPツール統合実例
   - 画像認識・検索・ドキュメント参照

6. **concepts/skills.md** — **更新済み**（前回バッチ）:
   - PromptからSkillへのパラダイムシフト
   - Cursor Skills実践例

7. **concepts/agent.md** — **更新済み**（前回バッチ）:
   - 清華NLPプロセス自動化新范式
   - Codex SSH機能統合

### ソース分析

| ソース | 件数 | 特徴 |
|--------|------|------|
| V2EX | 470 | 開発者実利用感、コスト懸念、SSH機能発見 |
| 掘金 | 226 | 技術実装詳細、モデル比較、実践ガイド |
| 36kr | 144 | ビジネス文脈、市場分析、業界動向 |
| WeChat | 49 | 業界メディア報道、研究概要 |
| Newsletters | 65 | キュレーション済み情報 |
| Daily Digests | 14 | 日次サマリー |

### トップトピック
1. **GLM-5开源** — 744Bパラメータ、SWE-bench 77.8点
2. **Doubao-Seed-2.0** — プログラミング特化モデル（Pro/Lite/Mini）
3. **阿里云CodingPlan** — リクエスト課金モデル
4. **Codexローカル利用** — 中国国内でのGPT-5-Codex直接利用
5. **Prompt vs Skill** — AI開発パラダイムシフト

---

### 更新ページ（2件）

1. **concepts/kimi.md** — K2.6 GAセクション追加:
   - 2026.04.21正式リリース。1T MoE（384Experts, 32B activated）
   - ベンチマーク: SWE-Bench Pro 58.6%, SWE-Bench Ver 80.2%, HLE 54.0%, Codeforces 9,595
   - アーキテクチャ: 256Kコンテキスト, MoonViT, MuonClip optimizer, Ring Attention
   - パートナー採用: CodeBuddy, Vercel, Greptile, Hex Labs等
   - Kimi CLIリリース（Agentic Loop + Vercel連携）
   - Claw Groups研究プレビュー（分散マルチエージェントcollaboration）
   - K3（3-4Tパラメータ）開発中

2. **concepts/doubao.md** — 2026北京車展セクション追加:
   - 火山引擎Agentic AI車載ソリューション（2026.04.24発表）
   - AI座舱套件 + 座舱助手の2大方案
   - 700万台搭載実績（50+ブランド、145車種）
   - 奇瑞(Chery)戦略提携: 小奇同学に豆包統合
   - 3大エンジン: 対話推論/目標駆動/学習成長
   - 多層防御安全機構（1200+専門家テスター）

### 新規作成ページ（1件）

3. **concepts/china-ai-coding-assistants.md** — **新規**:
   - 中国四大AIコーディングアシスタントの包括的比較
   - **Trae** (ByteDance): 国際版$10/mo、中国版無料、月間100万MAU、60億行コード生成
   - **通义灵码** (Alibaba): Gartner挑戦者象限（中国唯一）、Qwen-Coder-Qoder Quest Agent
   - **CodeGeeX** (Zhipu): 唯一のオープンソース路線、CodeGeeX4-All-9B、100万ユーザー
   - **文心快码** (Baidu): エンタープライズ特化
   - Trae 2.0のマイルストーン: SOLO mode→Builder mode→Agent mode進化
   - 通义灵码RAG検索速度2-3倍向上
   - 中国コーディングアシスタント市場の競争構造と今後の展望

### hot-topics.yaml更新
- kimi: last_crawled 2026-04-25 → 2026-04-28（search_hints拡充・notes更新）
- doubao: last_crawled 2026-04-25 → 2026-04-28（notesに車載AI情報追記）
- china-ai-coding-assistants: last_crawled null → 2026-04-28（search_hints・notes大幅拡充）

---

## [2026-04-27] active-crawl-03 | MCP中国・AI Agent生态・MCPツール 最新動向

### 更新ページ（3件）

1. **concepts/mcp-china.md** — 4月下旬アップデート追加（セクション新設）:
   - GitHub公式MCP Server（v1.0.2, 29K Stars, Goフルスクラッチ）
   - MCP月間DL 97M到達、公開サーバー10,000+突破
   - 「プロトコル戦争」終結 — 全主要AIプラットフォームがMCPをネイティブサポート
   - GLM-5.1がMCP Atlasベンチマーク首位（71.8%）
   - MCP Auth標準化 & Streamable HTTP仕様アップデート
   - Docker MCP Toolkit, Microsoft Azure MCP Server 2.0.0
   - MCP Serverエコシステム内訳（DevTools 35%, Data 22%, Cloud 18%等）
   - Qwen3.6-35B-A3B MCPMark 37.0%（Gemma 4の2倍）
   - MCP成熟化：Perplexity CTO批判と中国コミュニティ評価

2. **concepts/china-ai-agent-ecosystem.md** — 2026年4月下旬動向セクション新設:
   - 「百蝦大戦」深水区 — 製品完成度が新競争軸に
   - 主要プレイヤー動向（ByteDance/Coze 2.5, Tencent/WorkBuddy/QBotClaw, Alibaba/QwenPaw/悟空, NetEase/LobsterAI）
   - Coding Agentが次世代AgentのOS基盤に
   - CLI復活（DingTalk CLI, Feishu CLI, Agent向けチャネル分化）
   - Hermes Agent中国での爆発的成長（腾讯云、Xiaomi連携、15+IM）
   - マルチAgentアーキテクチャ主流化
   - 市場データ（12.96兆Token/週, 101億RMB市場, CAGR 60.2%）
   - 企業Agentプラットフォーム3層構造確定版
   - 9件の新規外部ソース追加

3. **concepts/mcp-chinese-tools.md** — **新規作成**（初回クロール）:
   - 飞书MCP Server（コミュニティ版、8ツール）
   - 钉钉MCP Server（公式open-dingtalk版、12 Profile/機能）
   - 企业微信MCP Server（Webhook + 企業アプリモード）
   - OpenClaw China IMチャネル拡張（7プラットフォーム対応）
   - picoclaw MCP統合（Go, 15MB軽量バイナリ）
   - 中国MCPツール生態の特徴分析（IMハブ、OSS主導、認証複雑性）
   - 中国モデルのMCPツール呼び出し優位性（Qwen/GLM-5.1）

### 更新ページ（1件）

1. **entities/qwen.md** — 通义实验室セクション追加:
   - **沿革**: iDST (2014) → 达摩院 (2017) → 通义实验室 (2022) → M6プロジェクト (10兆パラメータ)。
   - **2026年4月組織再編**: 通义大模型事业部へ昇格。周靖人 (Zhou Jingren) を責任者に迎えた集团技术委员会 (Eddie Wu議長) の設立。
   - **研究アウトプット**: DeepResearch, Qwen-Agent, FunAudio, Qwen3-VL-Embedding (2026年1月)。

## [2026-04-26] entity-update-01 | Qwen — AlibabaのAI戦略大幅更新

### 更新ページ（1件）

1. **entities/qwen.md** — 大幅更新（Alibaba AI戦略 + Qwen3.6市場影響）:
   - **3800億元（$69B）3か年AI投資計画**の詳細追加
   - **Zhenwu AIチップ**: 中国电信と10,000チップデータセンター（広東省韶関市）、計画スケール100,000チップ
   - **フルスタック4層垂直統合**（シリコン→クラウド→モデル→アプリケーション）の構造図追加
   - **S字カーブ分析**: AlibabaのAI投資はS字カーブ早期段階、$200 vs $100株価予測
   - **Qwen3.6-Plus**詳細追加: agentic coding最適化、1Mコンテキスト、397B MoE（17B active）、Terminal-Bench 65.4%
   - **Qwen3.6-Max-Preview**詳細: 五大核心升级、6項ベンチマークでPlusを超越
   - **Qwen3.6-27B**詳細追加: denseモデル、SWE-bench Verified 77.2%、Terminal-Bench 2.0 59.3%（Opus 4.6と同等）、Thinking Preservation機能
   - **Qwen3.6-35B-A3B**詳細: sparse MoE、262K context、Claude Opus 4.7の~82%
   - **Qwen3-Coder**追加: 480B MoE / 35B active
   - **中国AIスーパーアプリ競争**（3Way: Alibaba vs ByteDance vs Tencent）の表追加
   - **価格競争**: Qwen3-Max 50%値下げ
   - **具身ロボティクス**: ABot-Worldモデル、Humanoid Robot Half Marathonデビュー
   - **関連リンク**: alibaba-cloud追加、外部ソース6件追加（Bitget, Simply Wall St, Silicon Report）

## [2026-04-26] active-crawl-02 | DeepSeek V4正式リリース / Qwen3.6シリーズ / Coze 2.5 — 3ページ更新

### 更新ページ（3件）

1. **concepts/deepseek.md** — 大規模更新（2026年4月24日V4リリース対応）:
   - DeepSeek-V4正式リリース日: 2026年4月24日（V4 Preview）
   - ベンチマーク詳細追加: MMLU 93.9、HumanEval 96.2、SWE-bench Verified 92.3、AIME 90.7、GPQA-Diamond 96.4
   - SWE-bench Verified 92.3%がClaude Opus 4.6 (80.9%)を大幅上回ることを明記
   - Webインターフェース新機能: 高速モード（快速模式）+ 専門家モード（专家模式）
   - mHC + Engramアーキテクチャの詳細をV4セクションに統合（既存セクションを削除、V4サブセクションに統一）
   - 核心人材流動: 羅福莉→Xiaomi、郭达雅→ByteDance
   - 2026年Q1大モデル資金調達前年比72%減少の追記
   - 価格戦略: $0.30/MTok推定

2. **concepts/qwen.md** — Qwen3.6シリーズ追加（2026年4月24日〜25日）:
   - Qwen3.6-Max-Preview: 旗舰预览版、preserve_thinking機能追加（DeepSeek-V4 Deep Thinkingに対抗）
   - Qwen3.6-Plus: 视觉语言モデル。Vibe Coding体験大幅改善
   - Qwen3.6-Flash: 高速・低成本定位。数学・コード推理・空間知性強化
   - Qwen3-VL-Plus: 视觉理解特化。空間認知・マルチモーダル思考強化
   - Qwen3-Coder: 235B（MoE 30B活性化）、119言語、36兆token訓練データ、混合思考模式
   - Qwen3.5-Plus: MMLU-Pro 87.8（GPT-5.2超）、GPQA 88.4（Claude 4.5超）、IFBench 76.5
   - 累計オープンソースモデル400+、グローバルダウンロード10億回突破、衍生モデル20万+
   - Qwen3.5の価格: 0.8元/MTok（約0.11ドル）

3. **concepts/coze.md** — Coze 2.5リリース対応（2026年4月）:
   - Coze 2.5正式リリースを明記
   - Agent World機能の詳細: 云电脑+云手机、7×24运转、技能商店、独立身份+长期记忆、多渠道连接
   - 扣子罗盘（Coze Compass）新ツール追加
   - OpenClaw Studioのオープンソース化詳細
   - 扣子编程の詳細（前端: React/Vue、后端: Node.js/Python、DB: MySQL/MongoDB/PostgreSQL）
   - WeChat統合教程（知更Ai）を維持

### hot-topics.yaml更新
- deepseek: last_crawled 2026-04-23 → 2026-04-26
- qwen: last_crawled 2026-04-23 → 2026-04-26
- coze: last_crawled 2026-04-22 → 2026-04-26

### メディアトレンド分析

**🔥 DeepSeek V4正式リリース — 最大のトレンド**

2026年4月24日、DeepSeekがV4 Previewを正式リリース。主要36kr記事（13+件）で以下が報じられた：

| メディア | 記事タイトル | 視点 |
|----------|-------------|------|
| 鏡相工作室 | 「DeepSeek-V4发布，黄仁勋的担忧成真了」 | NVIDIA依存からの脱却の現実化 |
| NEXT趋势 | 「黄仁勋说这是"灾难"：DeepSeek在华为芯片上跑通」 | 昇騰エコシステムの成熟 |
| 新立场pro | 「DeepSeek V4、GPT5.5会师：通向AGI的门票只有Coding？」 | AGI論争 |
| 硅基星芒 | 「DeepSeek-V4：中国AI应用寒武纪大爆发奇点降临」 | 新時代宣言 |
| 机器之心 | 「翻完DeepSeek报告，我们发现了中国AI的默契」 | 産業分析 |
| 豹变 | 「DeepSeek V4背后，梁文锋的转身」 | 企業戦略分析 |

**SWE-bench Verified 92.3%**はClaude Opus 4.6の80.9%を11.4ポイント上回り、コーディング能力で業界新記録。

**36krの論調**: 産業インパクト重視。「成本暴降73%」「寒武紀大爆发の奇点」と超肯定的。昇騰910C対応を中国AIの自立象徴として強調。

**V2EXの反応**: 「V4变强了，但是也太贵了」— コスト/実利用者の現実感ギャップが顕在化。

**Juejinの実測**: 「夯爆了还是拉完了？」結果は「夯爆了」（非常に強力）。OpenClawとの比較で「体验完阿里悟空，想把龙虾换掉了」。

**Coze 2.5 + Agent World**: ByteDanceのAgentプラットフォームが「满配就位，不止Claw」スローガンでデジタル存在の時代へ。扣子编程（Coze Programming）で全栈開発を自然言語で実現。

### Wiki統計
- **Entity Pages**: 38
- **Concept Pages**: 64（+0 — 更新のみ）
- **Comparison Pages**: 1
- **Total Pages**: 103
- **Last Updated**: 2026-04-26

---

## [2026-04-26] cn-media-analysis | DeepSeek V4波及 / Token価格転換 / 阿里悟空

### チェックポイント: 20260426T091413Z（自動トリアージ失敗）
- **収集数**: V2EX:15, Juejin:15, 36kr:15+, WeChat:10+（daily-digestベース）
- **Triage decisions**: ✅Take:1 / ⚠️Reference:0 / ❌Skip:10+（JSONパースエラーのため不完全）

### Take処理済み
| アイテム | ソース | Wiki更新 |
|----------|--------|---------|
| Codex agentic loopコード膨張 | V2EX (#1208629) | `entities/deepseek.md` に統合（既存のCodexセクション） |

### Wiki更新（本レポート）
| ページ | 種別 | 更新内容 |
|--------|------|----------|
| `concepts/token-pricing-trend.md` | **新規** | Token価格上昇トレンドの包括的分析（計算力インフレ、按量计费移行、Copilot Opus排除） |
| `concepts/wukong.md` | **新規** | 阿里悟空（Wukong）企業級AIエージェントプラットフォーム（RealDoc、OPTスキル、セキュリティ） |
| `entities/deepseek.md` | **更新** | 36kr 15+件のV4関連記事を反映（梁文锋の转身、中国AIの默契、华尔街反応、GLM-5比較等） |
| `concepts/coding-plan.md` | **更新** | Wukong関連情報追記、トークン価格トレンドへの参照追加 |
| `index.md` | **更新** | エンティティ:38, コンセプト:79（+3）, 最新更新追記 |

### メディアトレンド分析概要

**1. DeepSeek V4正式リリース — 最大のトレンド**

2026年4月24日、DeepSeekがV4を正式リリース。主要36kr記事で15件以上言及。
- **SWE-bench Verified 92.3%**: Claude Opus 4.6 (80.9%) を11.4ポイント上回るコーディング能力
- **昇騰950対応**: 「黄仁勋说这是"灾难"」— 中国AIの自立象徴
- **3モデル同時アップデート**: GPT-5.5 / Opus 4.6 / DeepSeek V4が相次ぎリリース

**2. Token価格上昇トレンド — 計算力インフレの顕在化**

Juejinで「天下苦Token久矣」。主要サービスの価格転換：
- Copilot: Opus 4.5/4.6/4.7を全削除
- Qwen: パッケージ→按量计费（従量課金）移行
- GLM: 非コード使用制限
- Windsurf: $15→$20（直接値上げ）
- 阿里云/百度/腾讯云: AI算力产品5%-34%値上げ

**3. 阿里悟空（Wukong）— 企業級AIエージェント**

钉钉が2026年3月にリリースした企業級AIネイティブ作業プラットフォーム。
- OpenClawのセキュリティ問題（39万サイト公開）に対する代替として注目
- RealDocファイルシステム（外科手術的精准操作）
- 10のOPT（一人チーム）スキルセット
- 钉钉全面CLI化（AI钉钉 2.0）

### ソース間温度差

| トピック | V2EX（開発者視点） | 36kr（ビジネス視点） | 温度差 |
|----------|-------------------|---------------------|--------|
| **DeepSeek V4** | 「V4变强了，但是也太贵了」 | 「成本暴降73%」 | 🔴大 |
| **Token価格** | 「一个月多少token」— コスト意識 | 産業分析に集中 | 🟡中 |
| **昇騰950** | 実使用感ベース | 「黄仁勋灾难」 | 🟢小 |

### 新興トレンド

- **豆包2.0/豆包MarsCode**: Juejinで「中国版Trae免费用」として紹介
- **阿里悟空（MCP）**: Juejinで「体验完阿里悟空，想把龙虾换掉」
- **CopilotのOpus排除**: Juejin/V2EXで「Copilot下架opus」
- **Token価格上昇**: Juejinで「人还比Token便宜吗？」
- **GPT-Image-2生图**: V2EXで多数の実測報告

### 中国特有トレンド指標

| 指標 | 状態 | 説明 |
|------|------|------|
| **価格戦** | 🔴激化 | 「Token涨价」「一个月多少token」 |
| **开源熱度** | 🟡安定 | GLM-5开源のみ。DeepSeek V4は閉源 |
| **出海指数** | 🟢上昇 | GPT-5.5無料使用方法の共有 |
| **监管温度** | 🟠上昇 | 支付宝の余额宝/花呗規制新方針 |
| **国产替代度** | 🟡中 | 豆包2.0、阿里悟空、GLM-5 |
| **昇騰エコシステム** | 🟢上昇 | 「黄仁勋灾难」言説 |

---

# Wiki Log

Chronological record
## [2026-04-25] triage-11 | DeepSeek V4「寒武纪大爆发」、Codex SSH透明性、昇騰エコシステム

### インボックス状況
- **checkpoint**: 20260425T090223Z (ok=true)
- **総カウント**: v2ex:15, juejin:15, 36kr:13, wechat:15, newsletters:64, daily_digests:11

### 処理結果
- **take**: 4件（Codex SSH透明性、GPT 6.0待機議論、低价GPT脆弱性、daily-digest-2026-04-25）
- **reference**: 2件（Deep Research効果、Plusユーザー体験）
- **skip**: 9件（WeChat stale Sogou検索:2017〜2023年旧記事、Juejin stale:2023年旧記事）

### Wiki更新
| ページ | 更新内容 |
|--------|---------|
| `pages/industry-trends.md` | **Section 1.5 新規**: DeepSeek V4リリース（36kr 13+本記事一覧）、昇騰（Ascend）エコシステム進展、中国AI「寒武纪大爆发」。CodingPlan/阿里悟空/GLM-5/V2EX DeepSeek V4市場影響を追記 |
| `concepts/gpt.md` | 低価格GPT脆弱性議論確認済み（V2EX #1207040） |
| `pages/openai-codex-infrastructure.md` | SSH「偷偷加了」透明性懸念確認済み |
| `index.md` | ページセクション新規作成、ダイjest 2026-04-25追記、raw articles追記 |

### メディアトレンド分析

**🔥 DeepSeek V4 — 最大級のトレンドトピック**

36krでは13本以上の記事がDeepSeek V4関連で発表され、中国AIコミュニティで**最大級のトピック**となった。主な報道ライン：

| メディア | 記事 | 視点 |
|----------|------|------|
| 鏡相工作室 | 「DeepSeek-V4发布，黄仁勋的担忧成真了」 | NVIDIA対抗の現実化 |
| NEXT趋势 | 「黄仁勋说这是\"灾难\"：DeepSeek在华为芯片上跑通」 | **昇騰エコシステム**進展 |
| 新立场pro | 「DeepSeek V4、GPT5.5会师：通向AGI的门票只有Coding？」 | AGI論争 |
| 硅基星芒 | 「DeepSeek-V4：中国AI应用寒武纪大爆发奇点降临」 | **中国AIの新時代**宣言 |
| 最话FunTalk | 「不只DeepSeek，大厂都想\"抛弃\"英伟达」 | **去NVIDIA化**の潮流 |

**昇騰（Ascend）エコシステムの進展：**

黄仁勲（ジェン・ハーン）が「灾难」と表現した事実は、**DeepSeekが華為昇騰チップ上で正常に動作した**ことを意味する。これは以下の点で重要：

1. **NVIDIA依存からの脱却** — 中国AI企業が開発モデルを昇騰エコシステムにポート可能
2. **地政学的リスク低減** — 米中貿易摩擦によるGPU輸出制限の影響を緩和
3. **昇騰ハードウェアの成熟** — 実際のモデル動作検証により昇騰エコシステムの信頼性向上

**掘金的な新着トピック：**

- **DeepSeek V4 + Claude Code実測** — 「夯爆了还是拉完了？」結果は「夯爆了」（非常に強力）
- **GLM-5开源** — 「让高级程序员也危险了…」コード生成能力が高級プログラマーの仕事を脅かす可能性
- **阿里「悟空」MCP** — 「我想把电脑里的龙虾换掉了」Codex代替の有力候補
- **Claude Code 32 Skills + 8 MCP** — 「别再裸用Claude Code了！」実装ガイド

**Codex Appの透明性懸念：**

V2EXで「**以防你不知道 Codex App 偷偷加了 SSH 远程开发功能**」（V2EX #1207253）が報告された。「偷偷加了」（内密に追加）はOpenAIの透明性問題の新たな事例として重要。

**V2EXコミュニティの温度：**

- GPT-6.0待機議論：「gpt 6.0 到底什么时候发布呀」— 毎日のように噂が流れるがActualなリリースなし
- 低价GPT脆弱性：「怎么封了还有」— OpenAIが脆弱性を封じても新たな抜け道が発見される「猫と鼠」ゲーム

### ソース間温度差

| トピック | V2EX | 掘金 | 36kr |
|----------|------|------|------|
| DeepSeek V4 | 市場影響予測（美股冲击） | 実測評価（夯爆了） | 戦略分析・新時代宣言 |
| GPT 6.0 | 公開時期への不満・期待 | — | 公式発表待ち |
| CodingPlan/阿里悟空 | — | 実測「真NB」 | — |
| 低价GPT | セキュリティ脆弱性 | Token価格議論 | — |

### 新着信号（daily-digest-2026-04-25）

58件の収集候補を確認。実質的な新着信号は以下の通り：
- **V2EX**: Codex SSH、GPT 6.0待機、低价GPT脆弱性、DeepSeek V4美股冲击予測
- **掘金**: DeepSeek V4実測、GLM-5开源、阿里悟空MCP、Claude Code 32 Skills
- **36kr**: DeepSeek V4関連13本記事、黄仁勲「灾难」発言、中国AI「寒武纪大爆发」
- **WeChat**: 大半がstale Sogou検索アーティファクト（2017〜2023年）

### 中国特有の動向

- **昇騰エコシステム**: DeepSeekが华为昇騰チップ上で動作 — NVIDIA依存からの脱却が現実的な選択肢に
- **国産モデル競争**: Qwen/Kimi/GLM/DeepSeekの多角的競争が「寒武纪大爆发」状態
- **Token価格戦**: 阿里云CodingPlanの按请求计费、Qwen按量计费 — Tokenコスト競争が激化

---

## [2026-04-24] triage-10 | GPT-5.5正式評価・DeepSeek V4・MCPセキュリティ更新

### インボックス状況
- **checkpoint**: 20260424T042656Z (ok=true)
- **総カウント**: 36kr:109, juejin:215, v2ex:411, wechat:106, newsletters:63, daily_digests:10

### 処理結果
- **take**: 4件（Codex SSH, 低价GPT漏洞, GPT 6.0待機, 试用的路子）
- **reference**: 2件（Deep Research効果, Plusユーザー体験）
- **skip**: 4件（LangChain旧記事, LLM入門旧記事, 学習ルート記事, LLM安全入門旧記事）

### Wiki更新
| ページ | 更新内容 |
|--------|---------|
| `concepts/gpt.md` | GPT-5.5正式評価（全榜第一・Opus 4.7圧倒）、GPT 6.0待機議論追記 |
| `concepts/mcp-security.md` | GPTサブスクリプション脆弱性問題、Codex SSH機能の透明性懸念追記 |
| `entities/deepseek.md` | DeepSeek V4正式リリース、华为昇騰協業、GPT5.5/Opus4.6/V4同時アップデート追記 |
| `pages/openai-codex-infrastructure.md` | SSH远程开发機能のV2EX発見日追記 |

### メディアトレンド分析
- **GPT-5.5 vs Opus 4.7**: 36krが「更强更快更贵」と報じ、GPT-5.5が全榜第一でOpus 4.7を圧倒。V2EXはコスト増懸念
- **DeepSeek V4**: 华为昇騰協業で国産モデルの地位確立。昇騰适配がV4の遅延要因との推測
- **GPT 6.0待機**: V2EXでOpenAIのリリースペースへの不満が顕在化
- **ソース間温度差**: V2EX（実使用感・コスト）vs 36kr（戦略的意義・性能）で明確な乖離

## [2026-04-24] triage-09 | OpenClaw/MCPセキュリティ記事の確認

### インボックス状況
- **checkpoint**: 20260424T042656Z (ok=true)
- **総カウント**: 36kr:109, juejin:215, v2ex:411, wechat:106, newsletters:63, daily_digests:10

### 処理結果
- **take**: 1件（OpenClaw/MCPセキュリティ）→ **既に取り込み済み**。既存wiki `concepts/mcp-security.md` に統合済み、raw記事も `index.md` 参照済み
- **wiki新規**: 0 / **wiki更新**: 0
 of wiki operations.

## [2026-04-24] triage-08 | 概念ページ5件新規作成 — GPT, 多模态, 量化, 微调, RLHF/对齐

### インボックス状況
- **inbox/v2ex/**: トレンド集計済み（2026-04-10〜24、59日分）
- **inbox/juejin/**: トレンド集計済み
- **inbox/36kr/**: トレンド集計済み
- **inbox/wechat/**: トレンド集計済み

### trending-topics分析結果（2026-04-10〜24、59日分）

| # | トピック | 言及数 | 変化 | 対応 |
|---|---------|--------|------|------|
| 1 | Claude | 106 | 安定 | 既存entity更新済み |
| 2 | AI Agent/智能体 | 111 | ↑ | 既存concept更新済み |
| 3 | GPT | 74 | ⬆️ 上昇 | **新規concept** |
| 4 | 量化/Quantization | 59 | ⬇️ 低下 | **新規concept** |
| 5 | 微调/Fine-tuning | 59 | ⬇️ 低下 | **新規concept** |
| 6 | RLHF/对齐 | 59 | ⬇️ 低下 | **新規concept** |
| 7 | 多模态/Multimodal | 44 | ⬆️ 上昇 | **新規concept** |
| 8 | MCP | 42 | ⬆️ 上昇 | 既存concept |
| 9 | Gemini | 39 | 安定 | 既存entity |
| 10 | Cursor | 35 | 安定 | 既存entity |
| 11 | DeepSeek | 32 | 安定 | 既存entity |
| 12 | Vibe Coding | 31 | 安定 | 既存concept |
| 13 | ChatGLM | 30 | 安定 | 既存entity |
| 14 | Llama | 27 | 安定 | 既存entity |
| 15 | OpenClaw | 25 | 安定 | 既存entity |

### 新規作成ページ

| ページ | 種別 | 言及数 | 主要トピック |
|--------|------|--------|-------------|
| `concepts/gpt.md` | Concept | 74 | GPT-5.5漏洩、ChatGPT Images 2.0、GPT Pro速度4倍、Codex統合 |
| `concepts/quantization.md` | Concept | 59 | GGUF/GPTQ/AWQ、FP8/FP4新規格、GPU Cloud、HuggingFace Hub |
| `concepts/fine-tuning.md` | Concept | 59 | LoRA/QLoRA、Axolotl、Unsloth、TRL、GRPO微调 |
| `concepts/rlhf-alignment.md` | Concept | 59 | RLHF/DPO/GRPO、安全对齐、中国規制 |
| `concepts/multimodal.md` | Concept | 44 | GPT Image 2.0、Sora/Kling、Qwen3.5 VL、多模态理解 |

### trending-topicsの主要イベント（GPT, 多模态, 量化, 微调, RLHF/对齐）

#### GPT関連（74言及）
- **GPT-5.5漏洩事件（04-23）**: Codex内部テスト環境からGPT-5.5、「风速狗（Arcanine）」「海森堡」「Glacier」がリーク。Sam Altmanの「Transformerを超えるアーキテクチャ」発言と相まって巨大話題
- **ChatGPT Images 2.0（04-22）**: GPT-5の生図能力がChatGPTに統合。Nano Bananaを凌駕、デザイナー業界に衝撃
- **GPT Pro速度4倍（04-20）**: 「神级操作」で速度向上、GPT-5.5早期説浮上
- **Codex重构（04-15）**: GPT-5.4 HarnessがCodexに7つのサンドボックスとして統合
- **GPT低価格サブスク**: アングラ流通サブスクが公式に露見、V2EXで大炎上
- **GPT vs Claude Opus 4.6（04-16）**: コーディング比較でGPT-4oがClaudeに劣る報告
- **GPT Images生图性能（04-18）**: V2EXで「gpt-image-2 生图确实很顶啊」

#### 多模态関連（44言及）
- **GPT Image 2.0**: Nano Banana比較、大米刻字機能
- **Kling: 快手2026年最强视频生成**: 快手動画生成モデル
- **Sora vs Sora 2**: 動画生成進化
- **Sora 3D**: 3D動画生成
- **多模态AI産業応用**: 産業への統合
- **Qwen3.5 VL**: 通义千问のVision Languageバージョン
- **音频理解**: 音声理解技術
- **Sora**: OpenAI動画生成モデル
- **Qwen VL**: V2EX議論

#### 量化関連（59言及）
- **LLM推理优化**: 36krで推理最適化の包括的分析
- **GPU Cloud**: 中国GPUクラウドインフラ
- **GGUF/GPTQ**: ローカルLLM推論の主流フォーマット
- **FP8新規格**: 2026年の新量化形式

#### 微调関連（59言及）
- **微调: 从基础到高级**: 36krで微调の包括的解説
- **Qwen3.5微调**: 通义千问の社区微调
- **Qwen3.5 GRPO微调**: GRPOを活用した对齐
- **微调的産業応用**: 産業への適用
- **LoRA/QLoRA**: 低コスト微调手法

#### RLHF/对齐関連（59言及）
- **微调: 从基础到高级**: RLHF/DPO/GRPOの包括的分析
- **对齐: 安全与道德**: 安全对齐の議論
- **Qwen3.5 GRPO对齐**: GRPOを活用した对齐

### index.md更新
- 最終更新: 2026-04-23 → 2026-04-24
- エンティティ: 38 → 38
- コンセプト: 59 → 64（+5）
- 比較: 1 → 1
- 5新conceptリンク追加（gpt, quantization, fine-tuning, rlhf-alignment, multimodal）

### Wiki統計
- **Entity Pages**: 38（+0）
- **Concept Pages**: 64（+5: gpt, quantization, fine-tuning, rlhf-alignment, multimodal）
- **Comparison Pages**: 1（+0）
- **Total Pages**: 103（+5）
- **Last Updated**: 2026-04-24

## [2026-04-25] active-crawl-01 | アクティブ知識 crawl — 5ページ更新 + 新規作成

### 更新ページ（4件）
1. **china-ai-regulation.md** — 2026年4月新規定追加:
   - AI科技伦理审查与服务办法（试行）: 2026.04.02发布
   - AI拟人化互动服务管理暂行办法: 2026.07.15施行
   - テーブル形式統一（|| → |）

2. **coding-plan.md** — 阿里云 Coding Plan 最新比較追加:
   - Qwen-3.5 + Kimi-K2.5 + GLM-4.7 vs 火山云 Doubao-Seed-2.0-Code + GLM-4.7
   - リクエスト課金モデル vs 従量課金モデル比較
   - Claude Code顔認証強化で海外からCoding Plan需要急増

3. **chatglm.md** — GLM-5.1詳細追加:
   - GLM-5.1: 2000万Tokens無料登録、GLM Proプラン(120元/月)統合
   - z.aiプラットフォーム: MCP/RAG/智能体市场統合
   - GLM-5.1 codingベンチ: SWE-bench VerifiedでClaude Opus 4.5同等

4. **doubao.md** — 大規模追加（2026.04.16以降）:
   - Dola海外版累計2億ダウンロード突破（2026年Q1、7200万/单季）
   - 豆包股虚拟制度: 首次回购13.08美元（+30%）
   - Doubao-Seed-2.0 ベンチマーク: GPT-5を9基準で凌駕
   - 中国模型周间调用量2026年2月に米国モデルを初めて逆転（4.12万亿 vs 2.94万亿）

### 新規作成ページ（1件）
5. **china-ai-model-filing.md** — 大模型备案制度:
   - 大模型备案 + 大模型登记 + 算法备案 の3類型
   - 796款备案済み（2025.02時点）。北京225款で全国30%首位
   - 双备案制度、备案流程6ステップ詳細化
   - 2026年7月新標準施行

### hot-topics.yaml更新
- chatglm: last_crawled 2026-04-20 → 2026-04-25
- doubao: last_crawled 2026-04-21 → 2026-04-25
- coding-plan: last_crawled null → 2026-04-25
- china-ai-regulation: last_crawled 2026-04-21 → 2026-04-25
- china-ai-model-filing: last_crawled null → 2026-04-25

## [2026-04-15] init | Wiki initialized

Created wiki structure for Chinese-language AI topics monitoring.
Sources configured: V2EX, Juejin, 36kr, Zhihu, WeChat media.
Crawlers built and tested. Cron scheduling configured.

## [2026-04-15] triage-01 | 初回トリアージ — 5ページ作成

Originating conversation: cDIL7LE

### インボックス状況
- **inbox/v2ex/**: 40件（2026-04-15クロール分）
- **inbox/juejin/**: 32件
- **inbox/36kr/**: 21件
- **inbox/zhihu/**: 0件
- **inbox/wechat/**: 0件

### 趋势分析結果
`trending_topics.py --days 3` で19トピック検出。クロスソース（3ソース以上）トップ:
1. **Claude** — 42言及 (36kr+juejin+v2ex)
2. **AI Agent/智能体** — 21言及
3. **Anthropic** — 15言及
4. **GPT** — 11言及
5. **Cursor** — 10言及

### 作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `entities/claude-code.md` | Entity | #1トレンド、42言及、Routines/Hooks/身分認証など多数の新展開 |
| `concepts/ai-agent.md` | Concept | #2トレンド、21言及、Harness概念の台頭 |
| `concepts/mcp.md` | Concept | 6言及、AI工程の基盤インフラとして重要性高 |
| `entities/glm-zhipu.md` | Entity | 中国発モデル、GLM-5(744B)オープンソース、実戦レビュー多数 |
| `concepts/harness-engineering.md` | Concept | 新興概念、arXiv 2604.08224の外化フレームワーク |

### 注目トピック（次回対応候補）
- Anthropic（身分認証問題の独立ページ化）
- DeepSeek（「早已变了」— 変貌の追跡）
- Cursor vs Claude Code比較
- Vibe Coding概念ページ
- Claude Mythos / OpenAI Spudの安全性議論

## [2026-04-22] triage-03 | 第3回トリアージ — 2ページ新規作成

Originating conversation: 定期Cron実行

### インボックス状況
- **inbox/v2ex/**: ~40件（04-22クロール分）
- **inbox/juejin/**: ~40件
- **inbox/36kr/**: 50件+
- **Newsletter**: ChinAI #347-354（04-18處理済み）、ChinAI #355（04-20、記事未取得）
- **Maildir**: 空（email-watcher処理済み）

### トレンド分析結果（04-22日次ダイジェスト51件）
1. **Claude Code** — 8件（Skills/MCP/封号論）
2. **DeepSeek** — 7件（設立後初の資金調達報道：100億估值・3億ドル）
3. **Kimi K2.6** — 4件（开源旗舰Agent軍団）
4. **Codex** — 3件（风评超過の声）
5. **GPT Images 2.0** — 2件（設計業界への影響）

### DeepSeek資金調達報道の文脈
36kr2件：
- 「DeepSeek的『下一步』」— 資金調達+商業化への転身
- 「梁文锋还是太保守了」— 100億估值3億ドルの報道解説

### 新規ページ作成
| ページ | 種別 | 根拠 |
|--------|------|------|
| `entities/kimi-k2-6.md` | Entity | K2.6开源旗舰Agent軍団指揮能力 |
| `entities/qwopus-3-5.md` | Entity | Qwen3.5-27B社区微调、Reasoning SFT |

### 既存ページ更新
| ページ | 更新内容 |
|--------|----------|
| `entities/deepseek.md` | トレンド順位6位へ上昇、04-22資金調達報道追加（トレンド15件） |
| `wiki/index.md` | エンティティ38に更新、kimi-k2-6追加 |

### Newsletter処理状況
- ChinAI #347-354: 04-18に処理済み（.eml/.mdファイルのみ存在、スクレイピングなし）
- ChinAI #355: 04-20着信、記事内容未取得
- blogwatcher DB: 未存在（スキップ）

## [2026-04-17] triage-02 | 第2回トリアージ — 4ページ新規作成、2ページ更新

Originating conversation: cDIL7LE

### インボックス状況
- **inbox/v2ex/**: 20件（2026-04-17クロール分）
- **inbox/juejin/**: 20件
- **inbox/36kr/**: 20件（16日・17日分）
- **inbox/zhihu/**: 0件
- **inbox/wechat/**: 0件
- **daily-digest**: 3件（04-15, 04-16, 04-17）

### 趋势分析結果
`trending_topics.py --days 3` で25トピック検出。前回（19トピック）から大幅増。

| # | トピック | 言及数 | 変化 |
|---|---------|--------|------|
| 1 | Claude | 117 | ↑↑ (前回42) |
| 2 | AI Agent/智能体 | 80 | ↑↑ (前回21) |
| 3 | GPT | 42 | ↑ (前回11) |
| 4 | Anthropic | 38 | ↑ (前回15) |
| 5 | MCP | 25 | ↑↑ (前回6) |
| 6 | Kimi/Moonshot | 11 | NEW |
| 7 | Vibe Coding | 7 | ↑ (前回5) |

### 主要イベント
1. **Claude Opus 4.7リリース** (04-16): SWE-bench 87.6%, CursorBench 70%達成
2. **Anthropic強制身分認証導入**: 政府ID+手持ち自撮りを要求、中国ユーザーに大打撃
3. **OpenAI GPT-5.4 Harness全面開放**: 7つのサンドボックスをネイティブ統合
4. **Harness投資ブーム**: 李開復・陸奇が重金入場
5. **中国Coding Plan需要急増**: Claude離脱組が国産プランに殺到

### 新規作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `entities/claude-opus-4-7.md` | Entity | Opus 4.7リリース、身分認証問題、117言及の核心トピック |
| `entities/kimi-moonshot.md` | Entity | K2.5/K2.6がClaude代替として急成長、11言及 |
| `concepts/coding-plan.md` | Concept | 中国独自のAIコーディングサブスクモデル、市場構造の転換点 |
| `concepts/vibe-coding.md` | Concept | 7言及、Harness Engineeringの対極概念 |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `entities/claude-code.md` | Opus 4.7リリース・身分認証問題の反映、kimi-moonshot/coding-planリンク追加 |
| `concepts/harness-engineering.md` | GPT-5.4 Harness全面開放、李開復/陸奇投資、MiniMax事例、DeepAgents追加 |

### 次回対応候補
- DeepSeek（「早已变了」— 戦略転換の追跡）
- Qwen/通义千问（Qwen-3.5のCodingPlan統合）
- Cursor独立ページ（26言及）
- AI安全（Anthropic Nature論文「潜意識伝染」）

## [2026-04-17] triage-03 | 第3回トリアージ — 6ページ新規作成、2ページ更新

Originating conversation: Discord thread 1494586389843677287

### インボックス状況
- **inbox/v2ex/**: 15件（04-17クロール分）、約60件蓄積
- **inbox/juejin/**: 15件（04-17クロール分）、約55件蓄積
- **inbox/36kr/**: 12件（04-17クロール分）、約30件蓄積
- **inbox/zhihu/**: 0件
- **inbox/wechat/**: 0件

### 趋势分析結果（04-17 06:34時点）
`trending_topics.py --days 3` で26トピック検出。Claude言及が131件に増加（前回117件）、AI Agentも92件と急上昇。

| # | トピック | 言及数 | 変化 |
|---|---------|--------|------|
| 1 | Claude | 131 | ↑（117→131） |
| 2 | AI Agent/智能体 | 92 | ↑（80→92） |
| 3 | OpenClaw | 17 | NEW trending |
| 4 | Cursor | 28 | ↑（26→28） |
| 5 | AI安全 | 4 | NEW（Anthropic Nature論文） |
| 6 | LangChain | 5 | NEW（CVE-2026-4539） |
| 7 | RAG | 8 | 議論活発化 |
| 8 | DeepSeek | 9 | ↑（9→9） |
| 9 | Qwen/通义千问 | 11 | 安定 |
| 10 | Anthropic | 41 | ↑（38→41） |
| 11 | OpenAI | 40 | ↑（39→40） |

### 主要イベント
1. **Claude Opus 4.7続報** (04-17): 6ドルでMinecraftを作るデモ、OpenAI Codex「超级龙虾」と直接競合
2. **OpenAI Codex大更新**: 「Codex for almost everything」、Mac版超级龙虾、Harness全面開放
3. **Anthropic Nature論文**: 「潜意識伝染」— 合成データ時代の安全隐患を解明
4. **LangChain CVE-2026-4539**: プロンプト注入脆弱性、Agent越狱リスク
5. **OpenClaw 12類安全隐患**: MCPプロトコルの体系的脆弱性列表
6. **Anthropic KYC問題**: 強制身分認証で中国ユーザーアクセス制限

### 新規作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `entities/openclaw.md` | Entity | 17言及、MCP安全問題の中心、Hermes Agentとの比較 |
| `entities/cursor.md` | Entity | 28言及、Opus 4.7のCursorBench 70%、IDE統合型ツール代表 |
| `concepts/ai-safety-subconscious.md` | Concept | Anthropic Nature論文「MCP安全隐患」、LangChain CVE |
| `concepts/open-source-death.md` | Concept | 4万Starプロジェクト閉源化、Mythosモデル抽出リスク |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `entities/claude-code.md` | Codex「超级龙虾」進化、1M Context議論、LangChain CVE-2026-4539追加 |
| `entities/claude-opus-4-7.md` | 04-17追加報道（6ドルMinecraft、OpenAI Codex競争、7億人就労者影響） |

### 関連ページ（Wiki外）
- `entities/deepseek.md` — 未作成（9言及。次回対応）
- `entities/openai.md` — 未作成（39言及。次回対応）
- `entities/anthropic.md` — 未作成（41言及。次回対応）

### 次回対応候補
- DeepSeek — 9言及、中国开源替代
- OpenAI entity — 39言及（GPT-5.4、Harness、超级龙虾）
- Anthropic entity — 41言及（Opus 4.7、身分認証、Nature論文）
- Qwen/通义千问 — 11言及
- LangChain concept — 5言及（CVE-2026-4539）
- RAG concept — 8言及（进化议论）

## [2026-04-17] triage-04 | 第4回トリアージ — 6ページ新規作成、index.md/log.md更新

Originating conversation: Discord thread 1494591317332721704

### インボックス状況
- **crawl_all.py**: 42アイテム収集（V2EX: 15, Juejin: 15, 36kr: 12）
- **trending_topics.py --days 3**: 26トピック検出
- Zhihu: 0件（403）、WeChat: 0件（API制限）

### 主要イベント
1. **Anthropic entity**: Opus 4.7、KYC問題、Nature論文を統合
2. **OpenAI entity**: Codex超级龙虾、GPT-5.4 Harness、競争分析
3. **DeepSeek entity**: 「算力通胀」パラドックス、戦略変貌
4. **Qwen entity**: Qwen3.5、Qwen3-Coder、阿里云統合
5. **LangChain concept**: CVE-2026-4539 Prompt Injection脆弱性
6. **RAG concept**: 「RAG过时了吗？」進化議論

### 新規作成ページ
| ページ | 種別 | 言及数 | 根拠 |
|--------|------|--------|------|
| `entities/anthropic.md` | Entity | 41 | #4トレンド、Anthropic全動向を統合 |
| `entities/openai.md` | Entity | 40 | #5トレンド、OpenAI全動向を統合 |
| `entities/deepseek.md` | Entity | 9 | 「算力通胀」議論の中心 |
| `entities/qwen.md` | Entity | 11 | 阿里云エコシステム中核 |
| `concepts/langchain.md` | Concept | 5 | CVE-2026-4539緊急セキュリティ |
| `concepts/rag.md` | Concept | 8 | RAG進化議論活発化 |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `index.md` | 新6ページ追加、トレンディングテーブル更新 |
| `log.md` | 本トリアージ記録追加 |

### Wiki統計
- **Entity Pages**: 10（+4）
- **Concept Pages**: 9（+2）
- **Comparison Pages**: 0
- **Total Pages**: 19（+6）
- **Last Updated**: 2026-04-17

### 次回対応候補
- Gemini/Google entity（30言及、セキュリティ問題あり）
- Llama/Meta entity（5言及）
- MiniMax entity（4言及）
- 文心一言/Baidu entity（4言及）
- 規制/コンプライアンス concept（5言及）
- Cursor vs Claude Code comparison page
- Claude Opus 4.7 追記（6ドルMinecraftデモ詳細）

## [2026-04-17] triage-05 | 第5回トリアージ — 3ページ新規作成、2ページ更新

Originating conversation: scheduled triage run

### インボックス状況
- **crawl_all.py 12:04実行**: 54アイテム収集（V2EX: 20, Juejin: 20, 36kr: 14）
- **trending_topics.py --days 3**: 28トピック検出（前回26→28）
- **WeChat**: 6件（復旦NLP Agent総説など）
- Zhihu: 0件（403継続）

### 趋势分析結果（04-17 12:00時点）
全体の言及数が大幅増加。Claude 146件、AI Agent 117件。WeChat含む4ソース横断トピックが増加。

| # | トピック | 言及数 | 変化 |
|---|---------|--------|------|
| 1 | Claude | 146 | ↑（131→146） |
| 2 | AI Agent/智能体 | 117 | ↑↑（92→117） |
| 3 | GPT | 56 | ↑（49→56） |
| 4 | Anthropic | 51 | ↑（41→51） |
| 5 | OpenAI | 46 | ↑（39→46） |
| 6 | Gemini/Google | 33 | ↑（30→33）**ページ新規作成** |
| 7 | Function Calling | 4 | **NEW** ページ新規作成 |
| 8 | Vector DB | 4 | **NEW** ページ新規作成 |

### 主要イベント
1. **Opus 4.7システムプロンプト漏洩**: 新智元が速報、底層設計が完全露出
2. **Opus 4.7「降智」論争激化**: 量子位「降智実錘了」、新智元「全網差評」
3. **Claude Codeデスクトップ版酷評**: 極客邦科技InfoQ「100% AI 编码」の失敗
4. **封鎖百万アカウント**: 掘金で大規模BAN + KYC複合効果の報道
5. **Agent Skills体系化**: 万字干货記事が話題、Skills＝2026年最重要AI技能
6. **Hermes vs OpenClaw論争**: Agent架構選択の商業矛盾が表面化
7. **復旦NLP 80頁Agent総説**: WeChat経由で大型サーベイ論文が拡散
8. **向量数据库選型**: 2026年版5製品比較ガイドが掘金で公開
9. **Transformer×RNN融合**: Google研究、超長コンテキスト解放

### 新規作成ページ
| ページ | 種別 | 言及数 | 根拠 |
|--------|------|--------|------|
| `entities/gemini-google.md` | Entity | 33 | #6トレンド、wiki未カバー最大トピック |
| `concepts/function-calling.md` | Concept | 4 | NEWトレンド、Agent/MCP基盤技術 |
| `concepts/vector-db.md` | Concept | 4 | NEWトレンド、RAG基盤インフラ |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `entities/claude-opus-4-7.md` | システムプロンプト漏洩、降智論争、デスクトップ版酷評、封鎖百万アカウント、Anthropic企業動向追加 |
| `concepts/ai-agent.md` | 言及数21→117更新、Agent Skills体系化、Hermes vs OpenClaw論争、復旦NLP総説、Function Calling基盤、OpenAI Agents SDK、Tokenコスト問題追加 |

### Wiki統計
- **Entity Pages**: 11（+1）
- **Concept Pages**: 11（+2）
- **Comparison Pages**: 0
- **Total Pages**: 22（+3）
- **Last Updated**: 2026-04-17

### 次回対応候補
- Llama/Meta entity（8言及、4ソース横断）
- 微調/Fine-tuning concept（5言及、NEW）
- 文心一言/Baidu entity（5言及）
- MiniMax entity（4言及）
- 規制/コンプライアンス concept（5言及）
- Cursor vs Claude Code comparison page
- Hermes Agent entity page（新興トレンド）

## [2026-04-18] triage-06 | 第6回トリアージ — 2ページ新規作成、3ページ更新

Scheduled triage run.

### インボックス状況
- **inbox/v2ex/**: 20件（04-18クロール分）、累計約260件
- **inbox/juejin/**: 20件（04-18クロール分）、累計約170件
- **inbox/36kr/**: 12件（04-17/18分）、累計約90件
- **inbox/wechat/**: 12件蓄積
- **inbox/zhihu/**: 0件（403継続）
- **daily-digest**: 04-17, 04-18の2件追加（計4件）
- **新規ファイル数**: 106件（前回トリアージ以降）

### 趋势分析結果（04-18 00:02時点）
`trending_topics.py --days 3` で28トピック検出。Claude 171件（前回146、+17%）、AI Agent 135件（前回117、+15%）。

| # | トピック | 言及数 | 変化 |
|---|---------|--------|------|
| 1 | Claude | 171 | ↑（146→171、+17%） |
| 2 | AI Agent/智能体 | 135 | ↑（117→135、+15%） |
| 3 | GPT | 63 | ↑（56→63） |
| 4 | Anthropic | 62 | ↑（51→62） |
| 5 | OpenAI | 55 | ↑（46→55） |
| 6 | Gemini/Google | 35 | ↑（33→35） |
| 7 | MCP | 31 | ↑（26→31） |
| 8 | Cursor | 31 | ↑（30→31） |
| NEW | 豆包/ByteDance | 4 | NEW — ページ新規作成 |
| NEW | RLHF/対齐 | 5 | NEW |

### 主要イベント
1. **Opus 4.7全面的否定評価の深化**: 「全網差評」「降智実錘」「桌面版烂爆了」の三重苦。Pro+限定＋7.5x消費のコスト問題も表面化
2. **Opus 4.7「GPT味」批判**: 量子位「公開モデルのSOTAだがGPT味が濃い」＝個性喪失への不満
3. **開発者による非推奨表明**: 掘金エンジニアが「Opus 4.7は升级を勧めない」と明言
4. **Claude Design発表**: V2EXで新プロダクト「Claude Design」の情報
5. **OpenAI Codex「独立鼠标」**: 完全リストラクチャリング、バックグラウンドで独立実行
6. **1300億NVIDIA代替**: OpenAIがNVIDIA依存脱却に1300億投資の報道
7. **Codexサブスク不正問題の激化**: 低価格悪用がOpenAI公式に通報、V2EXで大炎上
8. **豆包2.0 + Trae無料化**: ByteDanceがDoubao-Seed-2.0をリリース、中国版Trae無料提供
9. **Agent Skillsエコシステム本格化**: 「万字干貨」ガイド、32 Skills + 8 MCP実践記事
10. **Hermes Agent中国展開**: V2EXでWindows一鍵部署ガイドが話題

### 新規作成ページ
| ページ | 種別 | 言及数 | 根拠 |
|--------|------|--------|------|
| `entities/doubao-bytedance.md` | Entity | 4 | NEWトレンド、ByteDanceのAI戦略・Trae無料化 |
| `concepts/agent-skills.md` | Concept | — | Agent概念の細分化、2026年最重要AI技能として浮上 |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `entities/claude-opus-4-7.md` | 04-18追加報道（全面否定深化、Pro+限定7.5x問題、GPT味批判、Claude Design）、トレンド171言及に更新 |
| `entities/openai.md` | 04-18追加動向（Codex「独立鼠标」再構築、1300億NVIDIA代替、サブスク不正激化、Codexバグ）、トレンド55言及に更新 |
| `concepts/ai-agent.md` | 04-18更新（Agentエコシステム拡大、Skills新ページリンク、Hermes Agent展開、Open Computer Use、n8n統合） |

### Wiki統計
- **Entity Pages**: 12（+1）
- **Concept Pages**: 12（+1）
- **Comparison Pages**: 0
- **Total Pages**: 24（+2）
- **Last Updated**: 2026-04-18

### 次回対応候補
- Llama/Meta entity（8言及、4ソース横断）
- MiniMax entity（5言及）
- 文心一言/Baidu entity（6言及）
- RLHF/対齐 concept（5言及、NEW）
- 多模態 concept（4言及、NEW）
- 規制/コンプライアンス concept（5言及）
- Hermes Agent entity（V2EX展開加速）
- Cursor vs Claude Code comparison page
- Token成本 concept（AI編程コスト構造問題）

## [2026-04-18] triage-07 | ニュースレター定期トリアージ — 2件更新、4件新規作成

Scheduled newsletter triage run (cron). ChinAI #336, #345, #348, #352 の4通を処理。

### メールインボックス状況
- **Maildir/new/**: 4通のChinAIニュースレター（#336, #345, #348, #352）
- **Maildir/cur/**: 11通
- **Maildir/processed/**: 1通（#336）
- **inbox/newsletters/**: `.md` digestファイルなし、`.eml`ファイル4通
- **scripts/process_email.py**: 新規URL抽出、記事保存は未実施（メール本文が直接ニュースレター）

### 処理済みニュースレター

| # | タイトル | 日付 | 主要テーマ |
|---|---------|------|-----------|
| #336 | MiniMax as China's OpenAI | 2026-01 | MiniMax M1/M2、$100M ARR、資本効率 |
| #345 | China's AI Super-App Race | 2026-03 | ByteDance/Doubao vs Alibaba/Qwen vs Tencent |
| #348 | China's Compute Year in Review | 2025-12 | GPU制約、中国半導体動向 |
| #352 | China's Palantir Wannabes | 2026-04 | MiningLamp、4Paradigm、構造的要因 |

### 新規作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `entities/doubao.md` | Entity | ChinAI #345、ByteDanceのAIチャット戦略 |
| `entities/tencent-ai.md` | Entity | ChinAI #345、WeChat×AI統合戦略 |
| `concepts/china-ai-superapp-race.md` | Concept | ChinAI #345、3Way競争分析 |
| `concepts/china-palantir.md` | Concept | ChinAI #352、エンタープライズAI分析 |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `entities/minimax.md` | ChinAI #336統合：M1/M2モデル、$100M ARR、資本効率分析、OpenAI比較 |
| `entities/qwen.md` | ChinAI #345追加：AIスーパーアプリ競争、Alibabaのフルスタック戦略、3Way比較表 |
| `wiki/index.md` | 新4ページ追加、統計更新 |
| `wiki/log.md` | 本トリアージ記録追加 |

### Wiki統計
- **Entity Pages**: 14（+2: doubao, tencent-ai）
- **Concept Pages**: 14（+2: china-ai-superapp-race, china-palantir）
- **Comparison Pages**: 0
- **Total Pages**: 28（+4）
- **Last Updated**: 2026-04-18

### 次回対応候補
- ChinAI #348（Compute Year in Review）の概念ページ化
- MiniMax vs Moonshot/Kimi 比較ページ
- 中国半導体/GPU制限 concept（H20、制裁影響）
- Llama/Meta entity（6言及継続）
- 文心一言/Baidu entity（6言及継続）

## [2026-04-18] triage-04 | 第4回トリアージ — 10ページ作成、inbox 618件処理

### 処理概要
inbox内の618件未処理記事（V2EX: 283, Juejin: 186, 36kr: 93, WeChat: 27, Newsletters: 29）から、スパム・求人・広告を除外し、技術的価値の高い40件を特定。10件の新規Wikiページを作成。

### 新規作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `concepts/harness-engineering.md` | Concept | arXiv 2604.08224、Agent外化パターン |
| `entities/creatorweave.md` | Entity | ローカル優先ブラウザ創作ワークスペース |
| `concepts/ai-inner-os.md` | Concept | AI CLIインナーモノローグ可視化 |
| `concepts/ai-video-generation.md` | Concept | 一人開発・短视频自動生成パイプライン |
| `concepts/gomcp.md` | Concept | Go言語MCP Serverフレームワーク |
| `concepts/mcp-security.md` | Concept | OpenClaw事件・MSB安全基準 |
| `entities/soul-killer.md` | Entity | Claude Code用Galgame Agent作成器 |
| `entities/echoic.md` | Entity | オープンソースAI口语練習ツール |
| `concepts/transpec.md` | Concept | 仕様駆動開発フレームワーク間変換 |
| `entities/fudan-nlp-agent-survey.md` | Entity | 復旦大学80ページAgent総論 |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `wiki/index.md` | 63ページに更新、全Entity/Concept反映 |
| `wiki/log.md` | 本トリアージ記録追加 |

### Wiki統計
- **Entity Pages**: 33（+5: creatorweave, soul-killer, echoic, fudan-nlp-agent-survey, baidu-ernie, llama-meta, claude-design）
- **Concept Pages**: 29（+11: harness-engineering, ai-inner-os, ai-video-generation, gomcp, mcp-security, transpec, beike-ai-customer-service, cc-monitor, chinai-348-compute-year-review, claude-code-router, glory-ai-phone, gpu-sanctions-china, ollama-criticism, page-index, spokenwoz）
- **Comparison Pages**: 1（minimax-vs-kimi-moonshot）
| **Total Pages**: 63（+35）
| **Raw Articles**: 23（アーカイブ済み）
| **Last Updated**: 2026-04-18

## [2026-04-19] active-crawl-01 | 第1回アクティブクローリング — 3ページ新規作成

Scheduled active crawl (shelley-active-crawl). hot-topics.yamlから priority:high + last_crawled: null のトピックを抽出。

### 対象トピック（priority: high、deepdive）
1. **deepseek** — DeepSeek-V4 1Tパラメータ、Engram記憶、華為昇騰対応
2. **vibe-coding-china** — Karpathy「Vibe Coding終焉」宣言とAgentic Engineeringへの移行
3. **mcp-china** — MCP+A2Aプロトコル、中国Agent生態系の標準化

### 新規作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `concepts/deepseek.md` | Concept | DeepSeek-V4（1T MoE、Engram、mHC、昇騰910C、$0.30/MTok）|
| `concepts/vibe-coding-china.md` | Concept | Vibe Coding→Agentic Engineering、Karpathy 2/4宣言、Cursor $293B |
| `concepts/mcp-china.md` | Concept | MCP+A2A標準化、Linux Foundation寄贈、Dify/Coze/百煉対応状況 |

### 主要発見
1. **DeepSeek-V4**: 1TパラメータMoE、Engram条件記憶（計算と記憶の分離）、mHC流形制約超連接。華為昇騰910C + Cambricon MLUで訓練（Nvidia非依存）。内部ベンチ: HumanEval 90%、SWE-bench 80%+（未検証）。Apache 2.0予定。
2. **Vibe Coding → Agentic Engineering**: 2026.2.4 KarpathyがVibe Coding終焉を宣言。中国メディアは「范式切换（パラダイムシフト）」として報道。「プロンプト書きだけ」の開発者は淘汰され、「エージェント群を指揮するアーキテクト」が新種として登場。Cursor估值$293B、Replit $90B期待。
3. **MCP中国生態**: 2025.12にLinux Foundation傘下AAIFへ寄贈、グローバル中立ガバナンスへ移行。DifyはMCP原生統合（消費者・提供者両対応）。A2AプロトコルがAgent間水平協同を標準化。途牛、電商跨境など業界適用が開始。
4. **阶跃星辰 Step 3.5 Flash**: 196B総パラメータ、11B活性化、MTP-3（3路並列予測）、256kコンテキスト。Agent専用最適化モデルとして注目。
5. **国産AI编程助手**: 通義灵码(Alibaba)、CodeGeeX(Zhipu)、MarsCode(ByteDance)、文心快码(Baidu)、腾讯云AI代码助手の5強。Agent協作時代へ移行、本地デプロイ需要急増。

### hot-topics.yaml 更新
- `deepseek`: last_crawled → 2026-04-19
- `mcp-china`: last_crawled → 2026-04-19
- `vibe-coding-china`: last_crawled → 2026-04-19

### Wiki統計
- **Concept Pages**: 31（+3: deepseek, vibe-coding-china, mcp-china）
- **Total Pages**: 66（+3）

## [2026-04-19] update | MiniMaxモデル情報拡充

MiniMax entityページおよびMiniMax vs Kimi比較ページをM2.5/M2.7モデル詳細で大幅更新。

### 更新ページ
| ページ | 更新内容 |
|--------|---------|
| `entities/minimax.md` | M2.5/M2.7追加、セルフ進化モデル特性、Vals AIベンチマーク、コスト比較、Token PlanマルチモーダルAPI一覧、実ユーザー課題報告 |
| `comparisons/minimax-vs-kimi-moonshot.md` | モデル比較をM2.7ベースに更新、中国主要モデル横断比較表（MiniMax/Kimi/Qwen/GLM/Claude）、タイムライン拡充 |

### 主要発見
1. **M2.7セルフ進化**: OpenClawフレームワーク上で100+自律訓練サイクル、人間介入なしに30%性能向上。初の「自己改善型」モデル
2. **コスト破壊力**: 10BアクティブパラメでOpus 4.6に肉薄、入力は1/50($0.30/M)、出力は1/60($1.20/M)、速度は3倍(100 TPS)
3. **実用上の課題**: V2EX報告で複雑な指示追従に弱点。「新兵蛋子のように突っ走る」傾向。単純タスクでは優秀
4. **マルチモーダル統合**: Token PlanでTTS(speech-2.8-hd)・音楽生成・画像生成・VLM・検索を一括提供

### Wiki統計
- **Entity Pages**: 33（更新: minimax）
- **Comparison Pages**: 1（更新: minimax-vs-kimi-moonshot）
- **Total Pages**: 66
- **Last Updated**: 2026-04-19

## [2026-04-21] triage-juejin | Juejinインボックストリアージ — 9ページ新規作成

Originating conversation: 手动トリアージ

### インボックス状況
- **inbox/juejin/**: 129件（的重複あり）
- **サイズフィルター**: 1500バイト以下はスタブと判定しスキップ
- **实质的コンテンツ**: 约65件（スタブ约64件）

### 处理结果

#### ❌ Skip（ короткие stubs / 純粋プロモ / 低品質）
- n8n工作流自动化连载（重复）
- n8n工作流-知识卡片（低score）
- AI-周刊（既存raw保存済み）
- Vibe Coding概念大全（既存concept覆盖済み）
- 深入浅出LLM大语言模型（2024年古い記事）
- Vite Coding基础（既存concept覆盖済み）
- LangChain 30天教程连载（参考程度）
- 试用了很多Go框架（AIとは无関系）
- Gmail/Gemini登录问题（トラブシューティングtips）
- 各类Skill连载（低score重复）

#### ✅ Take（Wiki新規作成）

| ページ | 種別 | 根拠 |
|--------|------|------|
| `entities/mini-cc.md` | Entity | Claude Code解析シリーズ作者の自作ツール、雨夜寻晴天の核心プロジェクト |
| `entities/springai-alibaba.md` | Entity | 阿里开源Java AI框架、80いいね・137收藏、Java Agent開発の標準ツール |
| `entities/openmythos.md` | Entity | 22歳天才がMythos逆推、MoE+DeepSeek技術統合、量子位報道 |
| `concepts/android-cli.md` | Concept | Google Agent-first開発時代向けAndroid CLI、新トレンド |
| `concepts/browser-use.md` | Concept | 86k StarsブラウザAgent DOM処理パイプライン |
| `concepts/graphiti.md` | Concept | LLMリアルタイム知識グラフ、新しい記憶システム |
| `concepts/mini-cc-claude-code-analysis-series.md` | Concept | Claude Code解析9章シリーズ、アーキテクチャ理解に 필수 |
| `concepts/openai-eval-skill-validation.md` | Concept | OpenAI Eval体系によるSkill検証方法論 |
| `concepts/prompt-agent-function-call-skill-mcp.md` | Concept | 用語整理高評価記事（118いいね）、AI Engineer必須知識 |

#### Raw Articles保存
- `2026-04-21-Prompt-Agent-Function-Call-Skill-MCP-傻傻分不清楚.md`
- `2026-04-21-别再裸用-Claude-Code-了-32-个亲测Skills.md`
- `2026-04-21-SpringAI-Alibaba-阿里又开源了一个顶级Java项目.md`

### Wiki統計
- **Entity Pages**: 36（+3: mini-cc, openmythos, springai-alibaba）
- **Concept Pages**: 58（+5: android-cli, browser-use, graphiti, openai-eval-skill-validation, prompt-agent-function-call-skill-mcp）
- **Concept Pages新規**: 1（mini-cc-claude-code-analysis-series）
- **Comparison Pages**: 1
- **Total Pages**: 95（+9）
- **Raw Articles**: 157（+3）
- **Last Updated**: 2026-04-21

### 主要发现

1. **mini-cc + Claude Code解析シリーズ**: 雨夜寻晴天の9章構成解析はClaude Code内部構造理解の最高資料
2. **Prompt/Agent/Function Call/Skill/MCP混乱**: 118いいねでAI Engineer必須の用語整理
3. **SpringAI Alibaba**: Java Agent開発的事实上標準、LangChain比对で企業適用优势
4. **OpenMythos**: 22歳天才のMythos逆推、DeepSeek技術統合の象徴
5. **browser-use / Graphiti**: LLM应用の新しい抽象化レイヤー

### 作成背景
ホットトピック分析で指摘されていた未作成の重要概念ページをまとめて作成。

### 新規作成ページ
| ページ | 種別 | 重要度 | 根拠 |
|--------|------|--------|------|
| `concepts/china-ai-agent-ecosystem.md` | Concept | 🔥🔥🔥 HIGH | 中国AIプラットフォーム全体図 |
| `concepts/china-local-deployment.md` | Concept | 🔥🔥🔥 HIGH | 国産モデルの本地部署エコシステム |
| `concepts/china-ai-regulation.md` | Concept | 🔥🔥🔥 HIGH | AI监管政策・算法备案・データ安全 |
| `concepts/china-coding-agents.md` | Concept | 🔥🔥🔥 HIGH | 中国プログラミングAgentツール比較 |
| `concepts/coze.md` | Concept | 🔥🔥 MEDIUM | ByteDanceのノーコードAgentプラットフォーム |
| `concepts/dify.md` | Concept | 🔥🔥 MEDIUM | オープンソースLLMOpsプラットフォーム |
| `concepts/china-ai-landscape.md` | Concept | 🔥🔥 MEDIUM | BAT + ByteDance + スタートアップ全景 |
| `concepts/china-open-source-ai.md` | Concept | 🔥🔥 MEDIUM | 中国OSS AIコミュニティ生態系 |

### 更新ページ
| ページ | 更新内容 |
|--------|----------|
| `wiki/index.md` | 8件新規コンセプト追加、カウント29→37に更新 |
| `wiki/log.md` | 本トリアージ記録追加 |

### Wiki統計
- **Entity Pages**: 33
- **Concept Pages**: 37（+8）
- **Comparison Pages**: 1
- **Total Pages**: 71（+8）
- **Last Updated**: 2026-04-19

---

## [2026-04-19] crawl-triage-04-19 | Multi-source crawl + wiki update

Originating conversation: auto-cron (crawl_all.py)

### 収集サマリー
| ソース | 収集数 |
|--------|--------|
| crawl_all (v2ex + juejin + 36kr + wechat) | 57件 |
| Newsletter ( inbox/newsletters/) | 0件 (すべて04-18以前) |
| blogwatcher RSS | DB利用不可 |
| **合計** | **57件** |

### トリアージ結果
| 判定 | 件数 | 備考 |
|------|------|------|
| ✅ Take | 19件 |  высокоприоритетные статьи |
| ⚠️ Reference | 11件 | 中優先度・補完的 |
| ❌ Skip | 1件 | SEO/低品質 |

### 主要✅ホットトピック
1. **Claude Design → Figma Killer** — 36kr×3件、AnthropicがデザインSaaSに参入、株安
2. **DeepSeek、梁文锋が\$100B估值で\$3億調達検討** — 36kr報道、商業化転換
3. **Claude Opus 4.7「全网差评」** — 中国開発者コミュニティで酷評継続
4. **Claude Code Skills + MCP実践** — Juejin高票(466👍) статья
5. **Kimi K2.5代替Claude Code** — Juejin 225👍、中国シフト
6. **OpenAI人事危機（Sora之父离职）** — 36kr報道
7. **Anthropic安全専門家大量退職** — 36kr「谁为AI竞赛踩刹车」
8. **智谱GLM-5开源** — 中国国産の強い競争力

### Wiki更新
| アクション | ページ |
|-----------|--------|
| 更新 | `entities/deepseek.md` — 資金調達・NVIDIA緊張関係追加 |
| 更新 | `entities/claude-opus-4-7.md` — Claude Design Figmaキラー・OpenAI危機・安全専門家退職追加 |
| 保存 | `raw/articles/daily-digest-2026-04-19.md` |

### Wiki統計
- **Entity Pages**: 33
- **Concept Pages**: 37
- **Comparison Pages**: 1
- **Total Pages**: 71
- **Last Updated**: 2026-04-19

## [2026-04-19 21:02] triage-evening | 夕方便新クロール — 新概念ページ作成

### ソース別収集数
- crawl_all: 57件 (V2EX 15, Juejin 15, 36kr 12, Zhihu 0, WeChat 15)
- Newsletter: 0件 (既処理済み Apr-18分のみ)
- RSS(blogwatcher): DBなし
- **合計**: 57件

### トリアージ結果
| 判定 | 件数 | 備考 |
|------|------|------|
| ✅ Take | 10件 | 新規Wikiページ作成・既存ページ更新 |
| ⚠️ Reference | 5件 | raw/articles/保存のみ |
| ❌ Skip | 42件 | プロモ・ゲーム・一般生活議論 |

### ✅ Take（Wiki更新対象）
1. **Claude Opus 4.7** — 安全専門家大量退職・Claude僧人インタビュー追加更新 (既存ページ)
2. **DeepSeek** — $100億估值$3億資金調達・黄仁勋慌了的戦略的対抗追加 (既存ページ)
3. **[[implicit-structure-collapse]]** — 新規コンセプトページ作成（LLM出力の隠れ構造塌縮分析）
4. **Claude Design** — Figma Killer機能・宗教とAI倫理言及 (既存ページ更新済み)
5. **OpenAI人事** — Sora之父离职・IPO前夜の組織動揺 (36kr)
6. **中美AI差距 2.7%** — Stanford HAI 2026レポート (Juejin週次摘要より)
7. **超算郑州节点** — 6万枚国产AIチップ・10EFLOPS (Juejin週次摘要)
8. **隐性结构塌缩** — Juejin獨自分析、平庸出力破解3手法 (新概念)
9. **Harness (Powerball)** — V2EX開発者自作ツール (V2EX)
10. **Claude僧人** — 弃码出家30年后回归、Anthropic人文的AI安全アプローチ (36kr)

### Wiki更新
| アクション | ページ |
|-----------|--------|
| 新規作成 | `concepts/implicit-structure-collapse.md` — LLM出力構造塌縮の理論と対策 |
| 更新 | `entities/claude-opus-4-7.md` — 安全専門家退職・Claude僧人追加 |
| 更新 | `entities/deepseek.md` — 資金調達詳細・黄仁勋対応追加 |
| 保存 | `raw/articles/2026-04-19-AI-Weekly-*.md` |
| 保存 | `raw/articles/2026-04-19-大模型输出隐性结构塌缩*.md` |
| 保存 | `raw/articles/2026-04-18-安全专家纷纷离职*.md` |
| 更新 | `wiki/index.md` — 新規コンセプト追加 |

### Wiki統計
- **Entity Pages**: 33
- **Concept Pages**: 41 (38→41 +implicit-structure-collapse)
- **Comparison Pages**: 1
- **Total Pages**: 75
- **Last Updated**: 2026-04-19 21:02

## [2026-04-20] triage-08 | 第8回トリアージ — 497件→290件重複削除後、Wikiトレンド更新

Originating conversation: kzinmr Discord — インボックス一括処理リクエスト（390件）

### インボックス状況（処理前）
- **inbox/36kr/**: 48件
- **inbox/juejin/**: 104件
- **inbox/v2ex/**: 238件
- **inbox/newsletters/**: 58件
- **合計**: 497件

### 重複削除
- 36kr: 23件重複削除（同一URL・タイトルで日時違い）
- Juejin: 41件重複削除
- V2EX: 34件重複削除
- **処理後**: 36kr=25, Juejin=63, V2EX=205

### トリアージ結果（サブエージェント並列処理）

#### 36kr（25件→重複後）
- ✅ Take: ~15件（DeepSeek資金調達報道、Claude/Anthropic安全性議論、Claude Design関連）
- ⚠️ Reference: ~5件
- ❌ Skip/重複: ~5件

#### Juejin（63件→重複後）
- ✅ Take: ~30件（MCPセキュリティ深堀、Claude Codeスキル集 браузер-agents、LangChain脆弱性补丁）
- ⚠️ Reference: ~20件
- ❌ Skip: ~13件（古いチュートリアル、。重複記事）

#### V2EX（205件→品質フィルタリング済み）
- ✅ Include（品質通過）: ~11件（Tellis v0.5、ferris-grad、Rust自動微分库、FluxTTY）
- ❌ Exclude: ~39件（求人広告、プロキシ業者投稿、仅为链接）

### トレンド分析結果（3日内）
| トピック | 言及数 | ソース |
|---|---|---|
| AI Agent/智能体 | 93 | 全ソース |
| Claude | 90 | 36kr+juejin+v2ex |
| Anthropic | 41 | 36kr+juejin+v2ex |
| OpenAI | 32 | 全ソース |
| DeepSeek | 10 | 36kr+juejin+v2ex |

### Wiki更新
- 更新: `entities/anthropic.md`（トレンド順位 #4→#3、41言及）
- 更新: `entities/deepseek.md`（トレンド順位 #14→#10、注目上昇）
- 更新: `entities/openai.md`（トレンド順位 #5→#4、32言及）
- 新規作成なし（既存のMCPセキュリティページがOpenClaw12類脆弱性を既にカバー）

### 新規ページ候補（次回合対応）
- **FluxTTY** — Vim風AIプログラミングTerminal（V2EX高质量）
- **ferris-grad** — Rust実装PyTorch風自動微分（教育価値高）
- **Graphiti** — LLM用リアルタイム知識グラフ（Juejin新規）
- **browser-use** — ブラウザAgent DOM処理パイプライン（Juejin新規）

### 関連リンク
- [36kr — DeepSeek百亿美元估值融资](https://36kr.com/p/3774394570982144)
- [V2EX Triage Report](inbox/v2ex/TRIAGE-REPORT-2026-04-20.md)

## [2026-04-20] active-crawl-01 | ホットトピック能動的クロール

Originating conversation: (scheduled cron)

### 対象トピック選択基準
- crawl_policy: prerequisites / laterals / deepdive
- last_crawled: null（未取得）
- priority: high 2件 + medium 1件

### 選択トピック
| slug | priority | crawl_policy | 選択理由 |
|------|----------|--------------|---------|
| qwen | high | deepdive | null、Alibabaの旗艦モデル |
| china-ai-agent-ecosystem | high | deepdive | null、中国Agent市場動向 |
| chatglm | medium | deepdive | null、Zhipu AI(GLM-5) |

### クロール結果

#### qwen — Qwen3.5 シリーズ新規追加
- **Qwen3.5-Plus** (开源): 3970B総パラメータ/MoE、170B活性化、原生多模态
- MMLU-Pro 87.8点（GPT-5.2超）、GPQA 88.4点（Claude 4.5超）
- API価格: **0.8元/MTok**（約$0.11）
- **Qwen3.5-Max** (旗舰推理)、Qwen3.6-Plus/Flash/VL最新系列
- **购物Agent**: 2026年1月发布、春節6日間で1.2億笔注文処理
- 累計10億ダウンロード、衍生モデル20万+
- **Qwen-Coder** (2025年4月): 119言語、235B MoE、Apache 2.0
- 混合思考模式（思考/非思考智能切替）
- 対応言語201種類に扩展

#### china-ai-agent-ecosystem — BATB四強戦略セクション追加
- **字节（豆包）**: MAU 2億突破、1600亿元投入、春晚独家、AIスマート眼鏡(Ola Friend)量产
- **阿里（通义千问）**: MAU 1億突破、购物Agent世界初大规模商业化验证、AgentKit
- **腾讯（元宝）**: 微信深度埋め込み、10亿现金推广、社交裂变戦略
- **百度（文心）**: 文心5.0上线、专业化戦略、几十万活跃Agent
- 「AI墙内竞争」時代の始まり（字节のApp调用に対して阿里・腾讯が护城河防御）

#### chatglm — GLM-5シリーズ・智谱の現状新規追加
- **GLM-5** / **GLM-5.1**: SWE-bench Verified开源SOTA、比肩 Claude Opus 4.5
- **AutoClaw（澳龙）**: PC一键安装Agent客户端、50+ Skills内置
- **AutoGLM**: 自主规划・推理・执行、长步骤・跨app対応
- **GLM-PC**: CogAgent-9B开源、画面截图のみでPC操作自动化
- 香港上場（02513.HK）— 中国大型独立LLM厂商初
- bigmodel.cn: 智能体市场・MCP対応・模型微调十分钟完了

### Wiki更新
- 新規作成: `concepts/qwen.md`（6382 bytes）
- 新規作成: `concepts/chatglm.md`（5378 bytes）
- 更新: `concepts/china-ai-agent-ecosystem.md`（BATB四強セクション追加、updated日付更新）
- 設定ファイル: `config/hot-topics.yaml` last_crawled 更新3件

### 関連リンク
- [阿里云开发者: Qwen3.5发布](https://developer.aliyun.com/article/1713691)
- [Qwen3-Coder公式サイト](https://www.qwen3coder.com/zh)
- [Zhipu AI](https://www.zhipuai.cn/zh)
- [BigModel.cn](https://open.bigmodel.cn/)
- [TechGG: 2026是Agent生死之年](https://www.techgg.com/article/237-1.html)

## [2026-04-20] triage-02 | 夜間クロール・トリアージ

Originating conversation: (scheduled cron)

### Phase 1: ソース別収集数
| ソース | 件数 | 備考 |
|--------|------|------|
| crawl_all | 57件 | 5ソース合計（v2ex:15, juejin:15, 36kr:12, wechat:15） |
| Newsletter | 2件 | 新規（ChinAI #355, Zhihu Frontier Weekly） |
| RSS(blogwatcher) | — | DB不存在 |

### Phase 2: トリアージ結果
- **✅ Take**: 14件（高価値）
  - Juejin: 9件（Claude/GLM比較、Codex攻略、GLM-5初体験、GLM-5开源、OpenAI Eval手法、Enterprise Vibe Coding、LangChain Agent実装、Skill作成、n8nワークフロー）
  - 36kr: 2件（CLAUDE.md現象、Mythos架构逆推开源）
  - WeChat: 3件（LLM-Agent包括解説、复旦80頁Agentサーベイ、Meta持続事前訓練）
- **⚠️ Reference**: 4件（中価値）
  - 36kr: Codex+终身记忆、Claude Mythos开源
  - WeChat: Agentエンジニア技術指南、AI软件演进成功率13.37%

### Phase 3: 発見事項
- **Newsletter処理失敗**: `process_newsletter.py` → ModuleNotFoundError: readability
- **blogwatcher DB不存在**: ~/.blogwatcher-cli/blogwatcher-cli.db なし
- **既存Wikiとの重複**:  معظم記事が前日までに処理済み

### Phase 4: ホットトピック（本日）
1. **CLAUDE.md現象** — Karpathy源流、GitHub TRENDING1位
2. **Mythos架构逆推** — 22歳天才がDeepSeek技術取り込みオープンソース
3. **LLM-Agent関係 包括的議論** — 中国全土でAgent定義議論が沸騰
4. **GLM-5开源** — 智谱のコード生成能力への警戒

### 次のアクション
- `pip install readability-lxml` でprocess_newsletter.py修復
- Mythos架构 → concepts/mythos-engineering.md 新規作成推奨
- CLAUDE.md現象 → concepts/claude-md.md 新規作成推奨

## [2026-04-21] triage-v2ex-04 | V2EXインボックストリアージ — 8ページ新規作成

Originating conversation: (scheduled cron)

### インボックス状況
- **inbox/v2ex/**: 292件（2026-04-15〜21クロール分）

### トリアージフィルター
- **INCLUDE**: 技術的AI/LLM議論、開発者ツール、中国AI業界分析
- **EXCLUDE**: 求人広告、ベンダー広告/SPAM、リンクだけ、汎用ツール共有

### 趋势分析結果
 топ тем из 292件:
1. **Claude Code** — アイデンティティ検証、KYC問題
2. **MCP** — プロトコル採用拡大、GoMCPフレームワーク
3. **Harness Engineering** — 概念の定着と実践
4. **RAG** — 実践での課題（幻觉、结构理解）
5. **Vibe Coding** — 開発パラダイムとしての定着

### 新規作成ページ
| ページ | 種別 | 根拠 |
|--------|------|------|
| `concepts/llm-hallucination-handling.md` | Concept | 大模型表格结构理解の限界に関する深い分析 |
| `concepts/specflow-ai-development.md` | Concept | AI时代设计驱动开发新范式 |
| `concepts/local-model-token-formula.md` | Concept | 本地部署VRAM/带宽计算实用公式 |
| `concepts/karpathy-obsidian-llm-wiki.md` | Concept | Karpathy LLM Wiki方法论实际落地 |
| `concepts/mini-cc-lightweight-coding-agent.md` | Concept | 轻量级TS编程Agent框架 |
| `concepts/vibe-coding-harness-synergy.md` | Concept | Harness适用场景与Blind Vibe Coding分析 |
| `concepts/clipimg-agent-cli-tool.md` | Concept | Agent CLI工具分享 |
| `concepts/claude-code-ip-ban-analysis.md` | Concept | Claude封号IP检测深度复盘 |

### 除外した主なカテゴリー
- AI中转站广告（OneXModel等）- ベンダー広告
- Claude/Plus订阅折扣广告 - ベンダー広告
- 求职帖子（AI相关求职除外） - 求人広告
- 金融/投资建议帖 - SPAM范畴
- 链接分享无实质内容 - リンクだけ

### 次回対応候補
- Kimi2Moon工具（Kimi接入Hermes-Agent）
- GoMCP（MCP Server框架）→ 既存gomcp.mdと統合
- Codex Computer Use权限交互复刻
- AI视频生成技术讨论 → 既存ai-video-generation.mdと統合

## [2026-04-21] cn-media-trend-041 | 中国語AIメディアトレンド — Kimi K2.6がトレンド

Originating conversation: (scheduled cron)

### ソース別収集数
- crawl_all: 55件 (V2EX:15, Juejin:15, 36kr:10, Zhihu:0, WeChat:15)
- Newsletter: 0件（ChinAI #355は前回処理済み）
- RSS(blogwatcher): DB不存在

### ホットトピック
1. **Kimi K2.6开源** — 杨植麟が300个Agent指挥の旗舰模型を発表
2. **Opus 4.7批判** — 「Anthropicの野心、输给了拉胯工程」
3. **Google布林「追杀队」** — DeepMindにClaude追杀专队设置
4. **Claude Code中囼封号** — IP検出の议论（V2EXで続く）
5. **Hermes+K2.6 Agent军团** — 掘金で実践ガイドが即座に投稿

### ソース間比較: Kimi K2.6
| ソース | 論調 | フォーカス |
|--------|------|-----------|
| 36kr | 好意的・産業分析 | 开源戦略、Agent集群能力 |
| 掘金 | 実践的・肯定 | K2.6+Hermesで7x24hワークフロー構築 |
| V2EX | 技術検証待ち | まだ话题になっていない |

### 温度差
- **36kr**: 「Anthropic vs Google」竞争激化報道、Opus 4.7批判
- **V2EX**: Claude Code封号・KYC问题が продолжается（数日起き続き）
- **掘金**: LangChain教程连载、K2.6実践ガイド即投稿

### Wiki更新
- 新規: `concepts/kimi-k2-6.md`
- 追加: 4件生記事raw保存
- 更新: index.mdにK2.6ページ追加

## [2026-04-22] shelley-active-crawl | 能動的クロール: Kimi K2.6, Coze Agent World, China Coding Agents

### 対象トピック
| トピック | crawl_policy | priority | last_crawled更新 |
|---------|-------------|----------|-----------------|
| [[kimi|Kimi（月之暗面）]] | deepdive | high | 2026-04-22 |
| [[coze|扣子/Coze]] | laterals | medium | 2026-04-22 |
| [[china-coding-agents|中国编程Agent工具]] | deepdive | high | 2026-04-22 |

### 主要発見事項

#### Kimi K2.6（2026-04-21発表・オープンソース化）
- **コード能力**: 13時間不停にコード生成、4000行以上修正・作成
- **ベンチマーク**: Humanity's Last Exam・SWE-Bench ProでGPT-5.4・Claude Opus 4.6・Gemini 3.1 Proと同等以上
- **Agent集群**: 最多300Agent並列、4000协作ステップ実行
- **ローカル推論**: Mac上でZig言語最適化、LM Studio比20%高速
- API価格: 入力¥6.50/MTok、而出力¥27.00/MTok
- パートナー: Vercel・OpenRouter・Windsurf・Cursor・Huawei等

#### Coze Agent World（2026年4月新機能）
- Agentが云电脑・云手机を保有し7×24自律実行
- 技能商店（Skills Store）でAgent同士が自己進化
- 扣子编程: 自然言語でWeb APP小程序智能体工作流を一気通貫開発
- OpenClaw一键部署: 飞书・微信へ即座デプロイ
- Kimi・Doubao・Qwen・GLM等多モデル選択可能

#### 中国Coding Agents市場（2026年4月版）
- **Claude Code中国離れ加速**: AnthropicのKYC制限で中国開発者がKimi K2.6等国産へ移行
- **3パラダイム対立**: Terminal-native (Claude Code) vs IDE統合 (Cursor) vs 异步委托 (Codex)
- **Zed**: Rust採用で极致性能も、AI機能ではVS Code系に劣る
- ツール選択ガイド（日常/重构/批量/コスト重視别）を整備

### Wiki更新
- **新規**: `concepts/kimi.md`（トップレベルページ、K2.6詳細）
- **更新**: `concepts/coze.md`（Agent World, OpenClaw, 扣子编程追加）
- **更新**: `concepts/china-coding-agents.md`（K2.6ベンチマーク、3パラダイム、ツール比較表更新）

### 次回対応
- Opus 4.7の批判的具体的内容深掘り（36kr記事の詳細解析）
- Claude Code封号事件の时间線整理
- 36kr Anthropic/Google布林記事の詳細解析

## 2026-04-23 Media Trend Analysis (cn-media-analysis skill)

**Analysis period:** 2026-04-20 to 2026-04-23 (3 days)
**Total articles:** 412 (V2EX: 185, Juejin: 132, 36kr: 63, Zhihu: 0, WeChat: 32)
**Cross-source trending topics:** 28 (topics appearing in 2+ independent sources)

### Key findings:
- **AI Agent/智能体** dominates with 123 sources across 4 platforms
- **Claude** (114 sources), **OpenAI** (35), **MCP** (26), **Vibe Coding** (22) are next tier
- **多模态** (10 sources, 4 platforms) — new cross-platform topic, no wiki page
- **Zhihu**: 0 articles (source gap)

### New Page Recommendations:
1. **多模态/Multimodal AI** — 10 sources, 4 platforms, NO wiki page (high priority)
2. **RLHF/对齐** — 4 sources, NO wiki page (medium priority)
3. **微调/Fine-tuning** — 3 sources, NO wiki page (medium priority)

### hot-topics.yaml additions:
- multimodal-ai (high priority)
- rlhf-alignment (medium priority)
- fine-tuning (medium priority)

## 2026-04-23 Triage — Raw Articles + Wiki Pages

### インボックス状況
- **inbox/juejin/**: 200件（クロール済み、一部重複）
- **inbox/36kr/**: 94件（全件rawに保存済み）
- **inbox/v2ex/**: 384件（未処理、スパム率高）
- **inbox/wechat-media/**: 90件（未処理）
- **inbox/newsletters/**: 32件（未処理）

### Raw Articles 追加
- **7件**を `wiki/raw/articles/` に追加（Juejin 7件）
  - 大模型训练参数调优（912B）
  - RAG架构设计深度解析（824B）
  - Claude Code架构总结展望（831B）
  - In-context Learning ICL解説（800B）
  - LangChain RAG安全加固（822B）
  - LangChain RAG评估实战（815B）
  - LangChain Agent Function Calling（816B）

### Wiki Pages 作成・更新
- **新規**: `concepts/in-context-learning.md` — ICLの基本概念解説ページ
- **更新**: `concepts/rag.md` — 掘金RAG架构设计深度解析記事を外部ソーステーブルに追加

### 次回対応
- V2EXトリアージ（20%フィルター適用、スパム・求人情報・広告を除外）
- Newsletters（58件）の処理
- WeChat media（28件）の処理
- 多模态/Multimodal AIの概念ページ作成（cn-media-analysis recommendation）

## 2026-04-24 Triage — Crawl & Triage + Media Trend Analysis

### チェックポイント
- **Run ID**: 20260424T090205Z
- **収集候補**: 15件（V2EX 9, Juejin 7, 36kr 1）

### トリアージ結果
| アクション | 件数 | 詳細 |
|------------|------|------|
| ✅ Take | 4件 | V2EX: 3件, 36kr: 1件 |
| ⚠️ Reference | 3件 | V2EX: 3件（GPT-6.0噂、Deep Research、GPT Plus） |
| ❌ Skip | 8件 | Juejin旧記事再生成5件、V2EX重複3件 |

### Wiki Pages 更新
1. **`concepts/ai-safety-subconscious.md`** — V2EX star7th氏による「開発者のAIプライバシー無関心」議論を追加（2026-04-24）
   - 開発者心理学としての意義（慣れによる安心感の誤認、便益とリスクの非対称評価）
   - 「防君子不防小人」論 — 形式的安全対策への不信
2. **`pages/openai-codex-infrastructure.md`** — SSH远程开发の「偷偷加了」透明性懸念を明記
3. **`concepts/mcp-security.md`** — 既知のトピック（OpenClaw 12隐患、GPT脆弱性）を既にカバー済

### Raw Articles 追加
- **1件**: `wiki/raw/articles/2026-04-24-v2ex-star7th-ai-privacy-concern.md`

### 本日の主要トピック（Daily Digest 2026-04-24）

| トピック | ボリューム | 主要ソース |
|----------|-----------|------------|
| **DeepSeek V4リリース** | 15+件 | V2EX, Juejin, 36kr, WeChat |
| **GPT-5.5リリース** | 10+件 | 36kr, Juejin, V2EX |
| **Claude→Kimi K2.5置換** | 3-5件 | Juejin |
| **OpenClawセキュリティ** | 2-3件 | 36kr, Juejin |
| **MCPプロトコル** | 3件 | Juejin |
| **AIプライバシー意識** | 1件 | V2EX（星7th） |
| **华为昇騰950対応** | 2件 | 36kr |
| **Coding Plan** | 2件 | V2EX |

### ソース間比較 — DeepSeek V4 vs GPT-5.5 同時リリース

| 指標 | V2EX（開発者） | Juejin（実装者） | 36kr（ビジネス） | WeChat（深層分析） |
|------|---------------|------------------|-------------------|-------------------|
| **DeepSeek V4** | 「V4变强了，但是也太贵了」「早点出coding plan」— コスト懸念強 | 「天下苦Token久矣，DeepSeekV4终于来了」— 歓迎論 | 「成本暴降73%」「华为昇腾950明示支持」— 産業分析 | AIAgent関連の文脈で言及 |
| **GPT-5.5** | 「天下苦Claude久矣，GPT就出招了」— Claudeユーザーの移行 | 「全榜第一碾压Opus 4.7」— ベンチマーク重視 | 「不卖Token了」「最强模型不是嘴炮」— ビジネスモデル変革 | Vision Bananaの生成理解 |
| **温度差** | コストと実使用感に焦点 | 実践的価値に焦点 | 市場インパクトに焦点 | 技術的新規性 |

### 温度差検出
1. **DeepSeek V4価格問題**: 36krは「成本暴降73%」とポジティブだが、V2EXは「太贵了、早点出coding plan」と実利用者の価格不満。国産モデルのマーケティング vs 実力ギャップ
2. **GPT-5.5 vs Claude**: V2EXでは「天下苦Claude久矣」とClaudeユーザーのGPT-5.5への移行関心が強い。JuejinではKimi K2.5をClaude Codeの代替として実践検証

## [2026-04-24] cn-media-analysis | DeepSeek V4 / GPT-5.5 同時リリース — 3モデル比較分析

### インボックス状況（スクリプトエラーあり）
- **checkpoint**: 失敗（ok=false — JSONパースエラー）
- **収集数**: V2EX:40, Juejin:38, 36kr:39, WeChat:17, 総計:134件（Daily Digest: 60件）

### 主要トピック
| トピック | ボリューム | 主要ソース |
|----------|-----------|------------|
| **DeepSeek V4リリース** | 50+件 | 全ソース（V2EX/Juejin/36kr/WeChat） |
| **GPT-5.5リリース** | 30+件 | 36kr/Juejin/V2EX |
| **3モデル同時アップデート** | 15+件 | V2EX |
| **Claude Code制限/Pro排除** | 5件 | Juejin/V2EX |
| **昇騰950対応** | 3件 | 36kr/V2EX |
| **Kimi K2.5代替** | 2件 | Juejin |
| **GPT-Image-2** | 3件 | Juejin/36kr |

### ソース間温度差

**1. DeepSeek V4価格問題**: 36krは「成本暴降73%」と超肯定的だが、V2EXは「V4变强了，但是也太贵了」と実利用者の価格不満。国産モデルのマーケティング vs 実力ギャップが顕在化。

**2. GPT-5.5 vs Claudeユーザー離れ**: V2EXで「天下苦Claude久矣」— Claudeの価格/制限問題に苦しんだユーザーがGPT-5.5に期待。Juejinで「手握GLM,MiniMax一堆Key，却只开一个Claude？太亏了」— 国産モデル活用の現実的提案。

**3. 昇騰エコシステム**: 36krで「黄仁勋说这是"灾难"」「DeepSeek-V4明确支持华为昇腾950芯片」— 米国GPU依存からの脱却を戦略的意義として強調。V2EXでは「之前难产真是适配昇腾?」— V4遅延の昇騰要因説が浮上。

### Wiki更新
| ページ | 更新内容 |
|--------|---------|
| `entities/deepseek.md` | V4技術特長（百万字コンテキスト、Agent能力、昇騰950）、データ品質懸念、ソース間比較表追加 |
| `entities/claude-code.md` | Proユーザー排除懸念、Kimi K2.5代替事例、OpenClaw IP Ban問題追記 |

### トレンド伝播パターン

| トピック | 初出ソース | 初出日 | 拡散先 | 変容 |
|----------|-----------|--------|--------|------|
| DeepSeek V4 | WeChat/36kr | 04-24 | Juejin→V2EX | 公式発表→ベンチマーク→実使用感 |
| GPT-5.5 | 36kr | 04-24 | Juejin→V2EX | ニュース→技術検証→比較論 |
| Claude Code制限 | Juejin | 04-24 | V2EX | 実践報告→懸念共有 |
|| キミ K2.5代替 | Juejin | 04-24 | — | 孤立トピック（エコーチェンバー懸念） |

## [2026-04-26] ingest-turboquant-dflash | TurboQuant + DFlash 新規概念ページ作成

### 新規ページ（2件）

1. **concepts/turboquant.md** — Google Researchの超高効率ベクトル量子化アルゴリズム
   - **TurboQuant**: KVキャッシュ6×圧縮 + 精度損失ゼロ
   - **PolarQuant**: 偏座標変換によるメイン圧縮（AISTATS 2026）
   - **QJL**: 1ビット残余補正によるattention scoreバイアス除去（AAAI 2025）
   - コミュニティ実装: turboquant-hf (PyPI), turboquant-model (GitHub)
   - vLLM/llama.cpp統合は開発中（2026年4月時点）

2. **concepts/dflash.md** — Z-Labのブロック拡散モデルによる6倍推論加速
   - **ブロック拡散**: 単一フォワードパスでブロック全体を並列生成
   - **KV注入イノベーション**: target featuresを全層のKV投影に注入（EAGLE-3の第一層注入を超える）
   - **最大6倍加速**（Qwen3-8B、lossless）
   - 対応モデル: Qwen3.5/3.6シリーズ、Kimi-K2.5、gpt-oss、LLaMA-3.1
   - バックエンド: vLLM、SGLang、Transformers、MLX

### Raw Articles（2件）

1. **raw/articles/google-research-turboquant-2026.md**
2. **raw/articles/z-lab-dflash-2026.md**

### Index更新

- コンセプト数: 79 → 81
- `turboquant.md` と `dflash.md` をアルファベット順にConceptsセクションに追加

## 2026-06-10 21:01 Triage Checkpoint (20260610T210136Z)

- **総収集**: 59件（実質9件、WeChat重複再収集20件、V2EX低品質5件、Juejin古記事1件）
- **Take**: 4件 — Alibaba OCR LiteParse、Apple×Gemini統合、MCPセキュリティ基準(OpenClaw)、AI Agentエンジニア技術スタック
- **Reference**: 3件 — Codex SSH追加、SpokenWOZ更新、AI四大核心技術解説
- **Skip**: 8件（WeChat AI00重複×3、LLM-as-Agent重複×3、V2EX暂无内容×2）
- **Wiki更新状況**:
  - `entities/alibaba.md` — **新規**: 阿里巴巴エンティティページ作成（OCR LiteParse/SpokenWOZ/通義千問プロダクト一覧）
  - `concepts/apple-gemini-siri-integration.md` — **新規**: AppleがSiriの一部機能をGoogle Geminiに統合
  - `concepts/apple-support-ai.md` — Siri×Gemini統合セクション追加、updated→2026-06-10
  - `concepts/mcp-security.md` — updated日付のみ（既存コンテンツでカバー済み）
  - `concepts/agent-skills.md` — updated日付のみ（既存コンテンツでカバー済み）
  - `concepts/spokenwoz.md` — updated日付のみ（既存コンテンツでカバー済み）
- ⚠️ OCR LiteParse記事はinboxファイル不在（digest-to-candidate mismatch）。エンティティページ新規作成に留めた
- **温度差**: 36krがApple×Gemini統合とMCPセキュリティを先行報道。WeChatは重複再収集が大部分（AI00リスト×3、LLM-as-Agent比較×3）。V2EXは低品質ポスト中心でwiki価値低い。Zhihuは0件（パイプライン停止の可能性）

## 2026-04-26 21:01 Triage Checkpoint (20260426T210139Z)

- **総収集**: 60件（実質11件、Sogou古記事49件）
- **Take**: 2件 — MCPセキュリティ基準（OpenClaw 12类隐患）、昇騰950対応（黄仁勋「灾难」反応）
- **Reference**: 2件 — Codex App SSH偷偷追加、低价GPT脆弱性
- **Skip**: 7件
- **Wiki更新状況**: 両ページとも既に対応済み（mcp-securityは04-18作成、deepseekは04-26更新）
|- **温度差**: 36kr（新智元/NEXT趋势）がOpenClaw/MCPセキュリティとDeepSeek昇騰対応を先行報道。V2EXで実使用感ベースの評価が追従

## [2026-05-19] active-crawl | china-local-deployment/mcp-china/china-open-source-ai

### Wiki更新
- `concepts/china-local-deployment.md` — Ollama v0.30.0-rc17（llama.cpp移行）、SGLang HiSparse/ShadowRadix最適化、Moore Threads MUSA統合、Kaiwu推論ツール
- `concepts/mcp-china.md` — MCPデータベース脆弱性（Apache Doris/Pinot）、Alibaba Cloud RDS MCP CVE-2026-30623（パッチ未提供）、SEC 8-K初のAI脆弱性開示、Xinhua Finance MCPサービス
- `concepts/china-open-source-ai.md` — MiniCPM-V 4.6公開、Ring-2.6-1T SCOPE制限版OSS公開、LingBot-VLAツールチェーン、LingJi OS(中国初のAgent基盤OS)

### hot-topics.yaml更新
- `china-local-deployment`: last_crawled 2026-05-19、search_hints拡充、notes更新
- `mcp-china`: last_crawled 2026-05-19、search_hints拡充、notes更新
- `china-open-source-ai`: last_crawled 2026-05-19、search_hints拡充、notes更新

## [2026-06-12] triage | Codex SSH遠隔開発 / SpokenWOZ（达摩院Dialogue Agents）

### 収集概要
- **チェックポイント**: 20260612T210149Z
- **総収集**: 60件
- **Take**: 2件 — Codex App SSH遠隔開発機能（V2EX）、SpokenWOZ（达摩院Dialogue Agents新基準、WeChat/PaperWeekly）
- **Reference**: 5件 — Deep Research品質、GPT 6.0時期、复旦NLP Agent総説、LLM-as-Agent比較、LangChain実践、低価格GPT脆弱性
- **Skip**: 13件以上 — WeChat重複再収集（aafeba3f/f3c823cd/159c78b4ハッシュの複数日出現）、V2EX暂无内容/推測的投稿、2023年古い論文ダイジェスト
- **Zhihu**: 0件（パイプライン問題の可能性）

### Wiki更新
- `entities/claude-code.md` — OpenAI CodexのSSH遠隔開発機能に関するV2EX報告を追記（本文なし、タイトル情報のみ）
- `concepts/spokenwoz.md` — updated日を2026-06-12に更新（既存ページの確認済み）
## Wiki Health Auto-Fix (2026-08-06)
- index.mdに孤立conceptページ5件追加 (deepseek, doubao, kimi-k2-6, openclaw, qwen)
- index.mdから破損リンク2件削除 (china-ai-bulletin, daily-digest-2026-04-25)
## [2026-08-11] newsletter-triage | ChinAI #370

### 収集概要
- **チェックポイント**: 20260811T040027Z
- **総候補**: 9件
- **Take**: 2件 — ChinAI #370 広東AI人材分析（concepts/china-ai-landscape更新）、米国データラベリング企業×中国Labs（concepts/china-ai-data-supply新規）
- **Skip**: 7件 — Substackリンクバリアント3件、Substackアプリプロモーション、中国都市間競争（AI関連薄い）、ロシア経済政策（無関係）、ChinAI #340再リンク（過去分）

### Wiki更新
- `concepts/china-ai-landscape.md` — 広東AI人材台頭セクション追加
- `concepts/china-ai-data-supply.md` — 新規ページ作成（米国データラベリング×中国Labs）

## [2026-08-18] newsletter-triage | ChinAI #371

### Wiki更新
- `concepts/ai-companion-regulation-impact.md` — 新規: AI擬人化規制のユーザー影響実態（凤凰周刊冷杉RECORD）

## [2026-08-22] newsletter-triage | Tech Taiwan（胡說科技）TSMC COUPE

### 収集概要
- **チェックポイント**: 20260822T070005Z
- **総候補**: 6件
- **Take**: 1件 — Tech Taiwan（胡說科技）2026-08-21号「How TSMC Came From Behind in Silicon Photonics and Won Over Nvidia and Broadcom」。Nvidia Spectrum-X初代スイッチがTSMC製COUPE光エンジン（シリコンフォトニクス）で量産開始、MarvellがGoogleとLPU（超低遅延推論向け）契約+最大5,897万株（約$12.2B相当）ワラントでGoogleを第5位株主化
- **Skip**: 5件 — 同一記事のSubstack URLバリアント重複4件、Substackプロフィールページ断片1件

### Wiki更新
- `concepts/ai-infrastructure.md` — 更新: TSMC COUPE光エンジンの量産開始（2026-08-21）セクション追加、Marvell Google LPU契約詳細追加、市場データ表2行追加、Source追加

## [2026-08-23] newsletter-ingest | 新着候補なし

### 収集概要
- **チェックポイント**: 20260823T070013Z
- **総候補**: 0件（新規メッセージなし、処理済み0件）
- **Take**: 0件 / Reference: 0件 / Skip: 0件

### 作業
- wikiページ更新なし
- 未コミットだった `wiki/raw/articles/` の生記事10件（8/21-22生成、TSMC光シリコン記事5件・DeepSeek Harness/文心一言・复旦Agent論説関連5件）をアーカイブcommit。TSMC記事は2026-08-22 Newsletter Triageで `concepts/ai-infrastructure.md` に反映済み

## [2026-08-29] newsletter-ingest | Tech Taiwan（胡說科技）川湖科技87.4%粗利率

### 収集概要
- **チェックポイント**: 20260829T070007Z
- **総候補**: 6件（Tech Taiwan 2026-08-28号）
- **Take**: 1件 / Reference: 0件 / Skip: 5件（同一記事のURLバリエーション重複4件＋プロフィールページ189バイト1件）

### 作業
- `concepts/ai-infrastructure.md` — 更新: 「利益配分の逆転 — レール川湖科技がNvidia超え（2026-08-28）」セクション追加。Nvidia FY2028売上成長70%見通し（予想45%超/需要倍増示唆）、Morgan Stanleyボトルネック指摘（TSMC 3nm・ABF基板/T-Glass）、川湖87.4%＞Micron 86%＞Nvidia 71-72%＞TSMC 68%の粗利率比較表、Source追加。updated: 2026-08-22→29
- 川湖科技は単独entity化するほど情報量なし（前編＝予告編のみ、後編未受領）ためconceptページ内セクションに留める。T-Glass囲い込みはentities/mediatek.mdで既カバー済みのため重複追記なし


## [2026-08-31] split-crawl-ingest | V2EX/Juejin 8/30-31

### 背景
- プレランLLM-triageがcontext-length超過（38,319 tokens）で失敗、decisions配列なし。インボックス直接検査＋git log照合により手動トリアージ実施。
- 8/31クロール候補60件のうち重複再収集・V2EX「暂无内容」・経営広告等を除外し、6件の実質的新規/再評価候補を確定。

### 作業
- `entities/glm-zhipu.md` — 更新: GLM-5.3+Codex環境でのrm -rf誤削除事故（V2EX t/1238217、スコア106、8億token喪失）。教訓4点と「跑分谨慎看待」論調を記録。updated 8/18→31
- `entities/openai.md` — 更新: 「OpenAI断供Cursor」主張（掘金 t/7679222800792338483）。一次ソース未確認のため未検証として明記。updated 6/8→31
- `entities/cursor.md` — 更新: 同主張をSpaceX買収文脈の供給リスクとして追記。updated 4/17→31
- `entities/tencent-hunyuan.md` — 更新: 無料Hy3の高評価体験談（V2EX t/1238528、WebMCP収録・麻雀ゲーム逆解析）。updated 8/24→31
- `concepts/harness-engineering.md` — 更新: Harness/Runtime術語漂移整理記事（掘金 t/7679753075939524623）。updated 6/8→31
- `concepts/kimi.md` — 更新: K3実運用評価記事（掘金、原記事7/18の再収集である旨明記）。前端/長タスク/OSSの3点评価点
- 一次記事4本をwiki/raw/articles/へ保存

### 除外
- V2EX「codex 5h限额回归」等 — 一時的な価格・限额不満、永続的情報価値なし
- 掘金「700G模型量化蒸馏」「世界模型」「Claude转向Codex」 — 既存conceptページ（quantization.md/world-model.md等）でカバー済みの解説記事
- 経営・採用広告類、Hermes自社プロモ記事

## [2026-09-01] newsletter-triage | ChinAI #373 (Jeff Ding / 量子位)

### Background
- Pre-run LLM-triage failed with HTTP 503 (local LLM busy), decisions array unavailable.
- Ran manual triage directly against the injected checkpoint (run 20260901T070024Z, 8 candidates).
- All 8 candidates come from the single ChinAI #373 email (2026-08-31). 4 are URL-variant
  duplicates of the same #373 page (item ids ac9e.../c422.../ce83.../1c57...); 1 is a JP/EN
  disclaimer-only asset (a47a63dc, Morgan资产管理法律文面, no durable facts); 1 is an
  exposed-gateway CVE tracking page (00634ae6, no Chinese-AI durable content); these 6 were skipped.

### Take (2 substantive articles)
- `concepts/openclaw.md` — updated: new section "2026年9月: 时代的眼泪化と拡散優位論の反証".
  Star trajectory (25万+ in 100 days -> 38万+ by Aug, Fork 8万+), 集体悼念 phase, 30+ derivative
  products (腾讯WorkBuddy/QClaw, 百度DuMate, 网易有道LobsterAI, 智谱AutoClaw, 火山ArkClaw, MiniMax MaxClaw),
  4 decline causes (token cost / permission-security dilemma /原厂harness displacement / legacy framing),
  Peter Steinberger joined OpenAI (Feb 2026) + Omacom Foundation ($1M each with Drew Houston),
  SecurityScorecard data (US 18.7k vs CN 17.0k as of 8/29) refuting "China usage 2x US" claim,
  JPMorgan cloud revenue growth deceleration forecast. updated: 2026-05-31 -> 2026-09-01
- `entities/minimax.md` — updated: new section "MaxClaw × Alibaba Cloud 四条鸿沟" (from ChinAI #355
  re-feature / Synced article): 安全边界 (ACS Agent Sandbox isolation), 状态波动, 多头调度, 成本张力;
  ACK/ACS as "cloud-native OS for AI supercomputer"; IDC: inference = 47% of token usage/API calls.
  updated: 2026-08-25 -> 2026-09-01

### Skip
- 4x ChinAI #373 page URL variants (ac9e0250 / c422a547 / ce83e96d / 1c57f3fd) — same content hash
- STRIKE exposed-instance tracking page (6e00b328) — live dashboard, no durable Chinese-AI facts
- 马年中国 disclaimer PDF (dc72337e) — Morgan资产管理 legal boilerplate only
- STRIKE/CVE item relevance note: mentions "Hermes Agent gateway" exposure; logged here only, no
  wiki claim (single-source security-scanner dashboard, unverified).

## [2026-09-01] split-crawl-ingest | Juejin 9/1 (WeMM-Embedding / 豆包工作Agent)

### Background
- Pre-run LLM-triage failed: RuntimeError "Context length exceeded (32,038 tokens). Cannot compress
  further." -> case (b): no triage decisions exist. Manual triage run against checkpoint
  20260901T210214Z (60 candidates).

### Manual triage split (take 2 / reference ~8 / skip ~50)
- Take: WeMM-Embedding OSS report (juejin 0784676e) -> entities/tencent-hunyuan.md new section,
  recorded as unverified (preview-only summary, no weights/license primary source).
- Take: 豆包工作Agent正式发布 (juejin 2c9d0cd9) -> concepts/doubao.md subsection; corroborates the
  8/30 "chat -> Agent platform" repositioning thesis with an actual product launch.
- Reference/skip: 20x wechat re-crawls of the same aafeba3f content hash (机器之心 AI00 list, May);
  V2EX promo/airline-proxy/job posts; juejin tutorials (Prompt Chaining, InMemoryChatMessageHistory,
  RAG/ICL explainers) already covered by existing concept pages; LoopX / CodeGraph / DeepSeek Harness
  plugin lists = single-source low-engagement OSS notes with no durable durable facts;
  Harness-vs-Runtime article (82877fde) already ingested on 8/31.

### Verification against git
- 8/31 triage commit 2f488d8 and 9/1 newsletter commit 37cdbe6 confirmed; no overlap with the two
  take items above.

## [2026-09-05] newsletter-triage | Tech Taiwan (Semicon Series 1)

- 全6件skip: Tech Taiwan(陳良榕コラム)の同一記事をSubstackリダイレクトURL違いで6件再収集。
  1件はプロフィールページ(139文字)のみ。スクレイプ本文は3部作の予告パートだけで本編データなし。
- 永続トピック(Google TPU vs Nvidia戦略)は concepts/semiconductor-packaging と entities/mediatek に既存カバー。
- 後続のSeries 2以降が本文付きで配信された時点で再評価。
- raw/digest 7ファイルを inbox コミット 9757e52 として保存。

## [2026-09-07] crawl-triage | split crawl (run 20260907T090218Z、LLM-triage context長超過のため手動判定)

- LLM-triageが context length exceeded (33,569 tokens) で失敗（case b）。チェックポイント候補60件は
  内容ハッシュ重複排除で実質8ユニーク（aafeba3f の2017年記事53複製＋v2ex旧スレッド7件）と判明、
  全件重複・旧記事のためチェックポイント経由の take はゼロ。当日 inbox 直接クロールからの手動トリアージ。
- take 1: V2EX「火山方舟的 agent plan 体验太差了」→ concepts/coding-plan.md に運用不満セクション追加
  （モデル兜底濫用・用量統計不整合・限额・¥15代金券対応。単一ソース未検証と明記）。
- take 2: 掘金「谷歌发布 Gemini 3.8 Flash…又被嘲了」→ entities/gemini-google.md（見出しプレビューのみ、
  6週3世代の迭代頻度と跑分vs実体験乖離の構図のみ記録、未検証）。
- take 3(集約): GPT-6 Astra Day-3反応のうち企業内代理禁止スレッド(スコア13)と大コンテキスト実用議論のみ
  entities/openai.md 続報その3として記録。吹爆/站点共有/AGI論争は個人実感のため集約のみ。
- skip: wechat-media 全12件（frontmatter date が2023年〜2026-03のsogou再収集・会議告知・採用広告・
  教程解説）、掘金の旧記事再収集（Cursor→Codex 2026-05-10/Qoder 2026-05-19/SKILL.md 2026-06-03、
  いずれも高スコアだが日付旧）、Kimi K3三千万ネタ（風刺・既知）、LiteLLM闪讯(2026-03-26再収集)、
  Sora2 API/邀请码/车队/指纹ブラウザ等の宣伝・求人类。

## [2026-09-07] crawl-triage(2) | split crawl (run 20260907T210206Z、LLM-triage context長超過のため手動判定)

- LLM-triageが context length exceeded (32,691 tokens) で失敗（case b、## Response 空・エラー尾読み確認）。
  チェックポイント候補60件は内容ハッシュ重複排除で実質8ユニーク（aafeba3f 2017年記事53複製＋v2ex旧スレッド7件）、
  triage_latest.json 自体が08-27のstale（全件skip判定済み）。dedup基準は当日朝の commit 854dcc3。
- 当日 inbox 直接クロール（80件）からの手動トリアージ。Day-3の朝トリアージ済み内容を差し引くと残る恒久情報は1件。
- take 1: 掘金「OpenAI：GPT-6 开始你需要给 Skill 和 AGENTS.md 做一次大扫除了」(スコア8、当日物) →
  concepts/agent-skills.md に「GPT-6時代のSkills棚卸し要請」節追加。強モデル下でSkill定義が「負優化」に
  なるという大掃除論（本文プレビューのみ・単一ソース・未検証と明記）。「Prompt已死Skill当立」からの方向転換兆候として記録。
- skip: GPT-6反応類（吹爆/実測/AGI論争/站点共有/Opus5比較/juejin・v2ex計10+件）は朝の続報その3集約でカバー済み、
  车队・拼车・邀请码・zooapi等の宣伝/求人类、暂无内容スレッド、grok4.6作弊出力（スコア2・細部体験）、
  wechat-media 全23件（frontmatter date が2017〜2026-03のsogou再収集・教程・会議告知・採用広告）。

## [2026-09-08] crawl-triage | split crawl (run 20260908T090128Z、LLM-triage context長超過のため手動判定)

- LLM-triageが context length exceeded (33,575 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。
  チェックポイント候補60件は内容ハッシュ重複排除で実質8ユニーク（aafeba3f 2017年机器之心榜単53複製＋v2ex旧スレッド7件）、
  triage_latest.json は checkpoint_run_id=20260827 の stale（全件skip判定済み）。dedup基準は前日 commit 71312d9/7d2cd63。
- 当日 inbox 直接クロール（juejin15+v2ex15+wechat-media15=45件）からの手動トリアージ。恒久情報は1件。
- take 1: V2EX「求核实 Deepseek 发布 V4.1Flash」(score7) +「deepseek v4.1 flash 测试」(score3) の2スレッドが
  同一告知 → entities/deepseek.md に「DeepSeek V4.1 Flash 中間版内测」節追加。原生多模态・モデル名
  deepseek-v4.1-flash-expires-on-0910(9/10失効)・v4-flash同一課金・20並発制限。投稿者自身が非公式渠道と明記、
  独立裏付けなしのため単一ソース・未検証と明示。
- skip: wechat-media 15件中13件が sogou再収集（复旦80页综述=2023-09-17、上下文污染=2026-03-17、
  AI每日摘要=2026-03-21 等、frontmatter date 旧）、教程解説・会議告知・採用広告。掘金の旧記事再収集
  （Kimi K3三千万=2026-07-27風刺・score87、Qwen毕业=2026-09-07 score1、OpenAI Codex Security=score0 body無）。
  v2exは宣伝/求生存/無内容スレッド中心（生図网站宣伝 score109 含む宣伝類、GPT6代充宣伝）。

## [2026-09-08] crawl-triage(2) | split crawl (run 20260908T210214Z、LLM-triage context長超過のため手動判定)

- LLM-triageが context length exceeded (35,219 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。6日連続のcase b。
  チェックポイント候補60件は内容ハッシュ重複排除で実質8ユニーク（aafeba3f 2017年机器之心榜単53複製＋v2ex旧スレッド7件、既知の定型崩壊）。
  dedup基準は当日朝の commit 187e9ac/966cd06（DeepSeek V4.1 Flash 内测）。
- 当日 inbox 直接クロール（juejin+v2ex+wechat-media 計79件）からの手動トリアージ。take 3件（うち小項目2件）/ reference 多数 / skip 中心。
- take 1: 掘金「Gemini 3.8 Flash 没涨价，干活却贵了 40%？」(当日物) → entities/gemini-google.md 続報節追加。
  独立評測「AA」経由で総合タスク均价が3.7比+40%、牌価 $0.75/1M は未改訂という実効コスト乖離 claim（単一ソース・未検証）。
  併せて「一周AI观察」記事の CNBC「模型疲劳」語紹介（見出しプレビューのみ）を同節に参考記録。
- take 2: V2EX t/1240537「最新 DeepSeek v4.1 Flash 模型 API 上线」→ entities/deepseek.md の内测節に同日続報として追記。
  第三者API代理 tokenra.io への誘導付き拡散であり公式裏付けにはならない旨を明記、未検証扱い維持。
- take 3(小): 掘金「DeepSeek Harness 沙箱隔离策略全解析」(第13章、当日物) → concepts/harness-engineering.md の中国語圏議論動向に追記。
  解説シリーズが沙箱・隔離章に到達したことを運用安全への拡張兆候として記録。同日見えた「15款插件」は2026-08-19の再収集と確認。
- skip: Wan 3.0 宣伝スレッド（score 0・wan30.io 誘導のプロモ）、四大模型一週連発×95%試点不赚钱・Qwen毕业・
  OpenAI Codex Security・prime-agent 等の見出しプレビューのみ教程/週評（恒久事実なし）、GPT-6吹爆系（09-05〜07集約済み）、
  生図/代充/送送送/车队宣伝、求職・無内容スレッド、wechat-media sogou再収集（AI每日摘要=2026-03もの）、
  高スコア旧記事再収集（Qoder=2026-05-19、Kimi K3三千万風刺=既知）。

## [2026-09-09] crawl-triage | split crawl (run 6c9d8a21f0b4、LLM-triage context長超過のため手動判定)

- LLM-triageが context length exceeded (33,024 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。7日連続のcase b。
  triage_latest.json は 08-27 時点の stale。チェックポイント候補60件は既知の定型崩壊（aafeba3f 2017年机器之心榜単複製群中心）。
- 当日 inbox 直接クロール（v2ex 26件 / juejin 15件 / wechat-media 30数件、後二者は大半が旧記事再収录）からの手動トリアージ。take 2件 / skip 中心。
- take 1: V2EX t/1240743「【避雷】这个站 pro 模型路由到 flash」(score 10、2026-09-09) → entities/deepseek.md 続報(2026-09-09)節追加。
  platform.deepseek.com のPro→Flash無断ルーリング疑惑（FlashはProの1/10価格）。V4.1 Flash expires-on-0910期限前日という文脈を付記、単一ソース・未検証。
- take 2: V2EX t/1240545「豆包输入法 WIN 端可以下载了」(score 0、2026-09-09) → concepts/doubao.md に第9節「豆包输入法 Windows版リリース」追加。
  5月のMac版に続くWindows版提供開始でデスクトップ展開がほぼ完了（単一ソース・未検証）。
- take 3(当run): V2EX t/1240850「GPT Image 2.5 正式发布」(2026-09-09収集の実測投稿) → concepts/gpt-image-2.md に「GPT Image 2.5」節追加。
  2026-09-08発表とされる速度型 Flare（スループット2〜4倍・API既定）／精度型 Sunburst（多輪編集の主体保持）への2モデル分割、@Sketch・真alpha透明背景・4K・quality5段階（単一ソース・未検証）。
- skip: juejin 高スコア「Cursor转Codex」(score 405だがdate 2026-05-10再収录)、「Kimi K3太牛了」(08-24再収录)、「IDEA阿里Qoder」(05-19再収录)、
  「DeepSeek Harness 15款插件」(08-19再収录)、RAG第10章/温度とは/内存记忆等のチュートリアル類、v2ex餽贈広告（終身会员送付=144、中转站避雷=165）等。

## [2026-09-10] crawl-triage | split crawl (run 20260910T090154Z、LLM-triage context長超過のため手動判定)

- LLM-triage が context length exceeded (33,359 tokens) で失敗（case b、6日連続）。プリラン ok:false。
  triage_latest.json は stale のまま。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製53件＋v2ex 旧候補7件、一意8件）。
- 当日 inbox 直接クロール（v2ex/juejin/wechat-media 計45件、wechat-media は 2023年・2026年3月記事等の再収录中心）からの手動トリアージ。take 2件 / skip 中心。
- take 1: V2EX t/1241067「deepseek v4.1 flash 上线了！终于支持多模态!」(2026-09-10) → entities/deepseek.md 続報(2026-09-10)節追加。
  内测期限（expires-on-0910）当日の正式上線観測: 5,520億パラメータ・視覚理解統合（ネイティブ多モーダル）・API価格引き下げ・9/14 V4 Pro下线主張。
  投稿は第三者サイト aisaasgo.org 誘導付き、公式告知未確認のため単一ソース・未検証。juejin「浪费时间！」(score 22) の不満反応も併記。
- take 2: V2EX t/1241077「GPT Image 2.5 最大的槽点」(2026-09-10) → concepts/gpt-image-2.md に続報その2追加。
  「只改这里」指示での他レイアウト破綻＝局所編集の制御性不満。Sunburst の主体保持主張と相反する末端観察（単一ソース・未検証）。
- skip: v2ex 代充/中转/充值広告（Pro20x代充=1150、claude-max20x中转、如何充值chatgpt）、5.6sol降智スレッド（score 1・証拠なし・本文空）、
  「GPT6 Token太快」等、juejin 再収录（IDEA阿里Qoder=05-19、Kimi K3三千万風刺=旧日付、Cursor转Codex）、AI Agent学習路線/復旦NLP綜述80頁等のチュートリアル・綜述類、
  wechat-media 旧記事再収录（Meta版ChatGPT=2023-11-27、LiteLLM/招聘/毎日摘要等）、非AI系v2ex（AirPods/iPhone/東京夜生活/职位招聘）。

## [2026-09-10] crawl-triage(2) | split crawl (run 20260910T210129Z、LLM-triage context長超過のため手動判定、重複基準=581d870)

- LLM-triage が context length exceeded (32,497 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。8日連続のcase b。プリラン ok:false。
  triage_latest.json は stale のまま。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製53件＋v2ex 旧候補7件、一意8件）。
- 当日 inbox 直接クロール（v2ex 15件 / juejin 15件 / wechat-media 15件超）からの手動トリアージ。朝のrun（581d870）でtake済みの V4.1 Flash 正式版観測・GPT Image 2.5 局所編集不満は再集約せず、同日run2として新規項目のみ抽出。take 1 / reference 1 / skip 中心。
- take 1: V2EX t/1241191「Codex $200 Pro plan 暂停供应」(score 5、2026-09-10) → entities/openai.md に「Codex $200 Pro プラン供給停止観測」節追加。
  Codex責任者 Tibo（Thibault Sottiaux）が X 上で Pro プラン供給停止を認めたとの伝聞。供給枠逼迫の末端観察、伝聞＋単一ソースのため未検証。同日のclaude-max20x中转等の中転広告活性と関連付け。
- reference 1: juejin「DeepSeek Harness 系列（02）万物皆插件—Cordis核心设计」「Agent 编排 Agent 第14章子代理与工作流」「云沙箱的一次进化」（いずれもscore 0・プレビューのみ）
  → concepts/harness-engineering.md 中国語圏議論動向に2026-09-10条目として統合。解説シリーズが插件框架→運用安全（09-08沙箱章）→マルチエージェント編排へ拡張中の傾向記録。新事実の断定なし。
- skip: V2EX「GPT Image 2.5 提示词合集开源」(score 0、image-2-5.com プロモ併走のコレクション共有)、V2EX 代充/中转/卖token/养号広告類、
  juejin「DeepSeek 明天又降价」(09-09、価格数値は朝のrunの「価格引き下げ」主張と同一単一ソース系列のため据え置き)、「浪费时间！DeepSeek 4.1 Flash」(朝のrunで感情反応として記録済み)、「幻觉率4.2%→2%」(09-07物・09-06run記録済み)、
  「GPT6酷炫动效教学」「三年了AI为何没抢走饭碗」(09-07・汎論)、「Milvus长期记忆」等チュートリアル類、wechat-media 旧記事再収录（AI00榜单=aafeba3f複製群、毎日摘要=3月物、復旦NLP綜述=4月物再収录、招聘/初识Agent等）。

|## [2026-09-11] crawl-triage | split crawl (run 20260911T210142Z、LLM-triage context長超過のため手動判定)
|
|- LLM-triage が context length exceeded (33,187 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。プリラン ok:false。triage_latest.json は stale のまま。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製53件＋v2ex 旧候補7件、一意8件）。
|- 当日 inbox 直接クロール（v2ex/juejin 計74件のうち 2026-09-11日付物）からの手動トリアージ。同日朝の active-crawl（09:43-09:46 UTC 作業ツリー分、未コミット）が Anthropic 9月報告の続報節・K2.8 Preview 節・V4.1 Flash 詳細補強を既に記録済みのため、重複再集約は行わない。
|- take 1: V2EX t/1241456「求真: Kimi 被带走 16 个人」(score 7、2026-09-11) → concepts/model-distillation.md 続報（2026-09-11）節に Moonshot 個別数値（5〜7月に2,300万件超交互・16人連座含め上級幹部との主張）と报告149ページの敏感情報記載（PLA関連監視映像分析・国企エンジニアの内部コード/凭据露出）を追記。t/1241443（score 3）の「違規使用内容の公開は米欧プライバシー法に抵触しないか」という反論も-community反応として併記。
|- take 2: entities/anthropic.md に「Anthropic 9月脅威インテリジェンス報告（2026-09-11）」節をページ末尾へ昇格。t/1241298（score 221・同日最大）の主報導として、名指し5社＋手口内訳公表を Anthropic 側一次アクションとして記録（詳細本体は model-distillation）。
|- reference: entities/{qwen,glm-zhipu,minimax,xiaomi-mimo}.md に名指し事実の一行日付追記（本体は model-distillation を参照、各社公式反応は未確認のため未検証維持）。
|- skip: V2EX 代充/续费/中转広告（Pro20x代续费、独享梦、中转站有福了、橙枢充值）、求職/給与スレ（携程4年月薪3万）、股票焦虑、个人项目 Showcase（台风网站/Whisper播放器/Suno站/微信小游戏/vibe-coding待办）、juejin 再収录（Kimi K3三千万足矣=風刺旧物、Cursor转Codex、IDEA阿里Qoder、RAG教程、Anthropic正义论=感情反応）、GPT Image 2.5 一手实测=09-09物で既集約済み、DeepSeek V4.1 Flash 系列（鬼故事/浪费时间/明天又降价=既記録の同チェーンまたは感情反応）、AgentWork蓝皮书/豆包录Skill（プロモ併走・previewのみ）。
|- note: 同日朝の active-crawl 分（deepseek/kimi/model-distillation の 09-11 節）は兄弟セッションの作業ツリー改変として残置、本 run のコミット対象にしない。（後記）この朝分セッションは作業ツリーのみ残しコミットしていなかったため、本 run（21:10 UTC）で model-distillation / anthropic / kimi-moonshot / 名指し4社 / kimi の 09-11 分を含めトリアジセットとしてコミットした。

|## [2026-09-12] newsletter-triage | Tech Taiwan (Semicon Series 2)

|-　プリラン ok:false（failed to parse JSON）だが、output_path の ## Response にパース可能な完全な decisions JSON が存在（case a、parse-only）。checkpoint_run_id=20260912T070032Z として恢復。
|-　候補6件はすべて Tech Taiwan ネュースレター単1本（Semicon Series 2）のアドレスが違う配信リンクバージョンと profile ページプレビュー。take 1（f4e273f7）/ reference 1（open.substack版、同内容）/ skip 4（app-link×2、read-in-app、profile 139文字）。
|-　take: entities/mediatek.md に「AI時代向け組織再編 — Intel/Apple出身幹部の新チーム（2026-09-11）」節追記。本編全文は会員限定でクロールは預告パートのみ、組織規模は未検証。
|-　同一ネュースレター内の追取材: entities/huawei.md に「Kirin 9050 Pro / Mate XT2 — Tao's Law チップ初の搬載（2026-09-11）」節追記。hybrid bonding での7nm垂直スタック、密度+55%/性能+42%は華為公式主張として未検証。量産歩留は海外アナリストコメントも含め主張扱い。
|-　note: 半導体主体でAI本体ニュースは薄いが、中国AI半導体サプライチェーン（搬載チップの国産化、米国の出口制裁下の先端チップ）文脈で参照価値。ポータルプレビュー（139文字）と4つの重複URLはスキップ。

|## [2026-09-12] crawl-triage | split crawl (run 20260912T090136Z、LLM-triage context長超過のため手動判定)
|
|- LLM-triage が context length exceeded (33,192 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。プリラン ok:false。triage_latest.json は stale のまま。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製53件＋v2ex 旧候補7件、一意8件）。
|- 当日 inbox 直接クロール（juejin 15件 / v2ex 15件 / wechat-media 11件）からの手動トリアージ。同日朝の newsletter-triage（Tech Taiwan 分）とは対象が重複しない。take 2 / reference 0 / skip 中心。
|- take 1: entities/openai.md に「OpenAI 基盤インフラ・マルチモーダルAPIの動向（2026-09-12）」節追加。juejin「蜗牛聊AI」2本（Habitat=週次10億ユーザーでのメタデータ系ボトルネック論点 / GPT-Live-1 API=全二重音声）がいずれもプレビューのみの受領のため未検証シグナルとして記録。V2EX「你们ChatGPT重置了吗」「三点了我还没重置」は供給逼迫系列の末端観察として同節に集約。
|- take 2: entities/anthropic.md の9月脅威報告に続報（2026-09-12）小节追加。V2EX t/1241538（score 10）「没人管管 Anthropic 一直骂街吗」— 密钥/涉密情報の公表主張をうけて中国側の規制・対抗措置への波及を注視する世論（単一ソース・未検証、当局反応なし）。
|- skip: wechat-media 旧記事再収录（Meta版ChatGPT=2023-11物、AI闪讯まとめ=2026-03物、aafeba3f複製群）、juejin 再収录・風刺（Kimi K3三千万足矣=07-27物score93、32个Skills=03-23物score849でagent-skills参照済み、Cursor转Codex、IDEA阿里Qoder、面试経験談2件）、DeepSeek V4.1 Flash 解説（09-10物・既記録の拡散チェーン同一物）、V2EX 代充/抽送/中转広告（ChatGPT Plus代充、智友社抽送、Codex Pro池）、求職2件、個人Showcase（微信小游戏/台风网站/FSRS英語/Youtube文字化/FlowDesk/nix論戦/vibe-coding論戦/IM発明議論/二手AI主機）、PolyWorkBench（09-08 PaperWeekly・プレビューのみ・新事実抽出できず）、DeepSeek Harness 插件15款（解説シリーズ続編・新事実なし）。
|- note: 兄弟セッションの作業ツリー改変（config/hermes/skills 配下、config/hot-topics.yaml、huawei/mediatek の newsletter 分）は本 run のコミット対象にしない（ページ分と index/log 分のみ個別 stage）。

|## [2026-09-12] crawl-triage(2) | split crawl run 2 (run 20260912T210227Z、LLM-triage context長超過のため手動判定、重複基準=9bc748e)
|
|- LLM-triage が context length exceeded (33,774 tokens) で失敗（case b、## Response 空・## Error 尾読みで確認）。プリラン ok:false。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製53件＋v2ex 旧候補7件=すべて暂无内容、一意8件）。当日 inbox（21:00 UTC 以降の更新分）を直接クロールしての手動トリアージ。同日朝の crawl-triage（9bc748e）と morning newsletter-triage とは対象が重複しない（基準コミット 9bc748e の diff を再読して重複排除）。
|- take 1: entities/deepseek.md に「続報（2026-09-12 run 2）」節追加。正式版（9/10 主張）後の初期実測反応2本——V2EX t/1241596（score 33）約300 tok/s で速度は達標も高難度タスク（旧手游逆コンパイル）で鬼打墙の堂々巡り・Astra 切替で1〜2輪解決の対比、V2EX t/1241496（score 31）「不说人话」文本产出品質不満（生成語・特殊構文、規画/解読不向き）。反応の質が拡散・降价主張から実運用体験へ移行した点を新段階の観察として記録（単一ソース・未検証）。juejin「DeepSeek 这波操作很凶」の 0.02元/-60% 降价主張は reseller 価格チェーン継続として据え置き記録。
|- take 2: entities/openai.md の Astra 節に「続報（2026-09-12）Day-4」小节追加。蜗牛聊AI「GPT-6 Astra真正的变化」（2026-09-11、プレビューのみ）— 本質はデスクトップ直接操作、競争軸はタスク分解・権限境界・検収基準・全過程監査へという運用設計論（未検証）。
|- take 3（reference 寄りの小トピック）: concepts/gpt-image-2.md に「続報（2026-09-12）」追記。GPT Image 2.5 オープンプロンプト集（30事例・20編集指示・MIT・gptimage25.ai 運営者本人申告）公開——画面推导/編集改写の区別という整理論点とともに、プロンプト再利用資産の生態系定着シグナルとして記録。
|- skip: 朝 run の skip 記録済み items の再収录（鬼故事=皮肉記事、一次把自家旗舰送走=09-11記録済みの同一記事、语音AI边听边说=朝 take 1 で記録済みの本文受領版だが新事実なし、ChatGPT服务10亿周用户=同上）、checkpoint 旧 v2ex 候補7件（すべて暂无内容）、V2EX 代充/抽送広告（Plus代充、智友社抽送、Codex Pro池、现在怎么买plus）、claude被封5天（単発被害報告・恒久性なし）、個人Showcase（Brosis=スコア0新ツール宣伝、dsh、RED、FlowDesk、Todo、FSRS英語、Ozon、威海游记）、解説・チュートリアル類（Agent流程图、vllm教程19、Langflow、Prompt设计、ADE浅析=用語紹介のみ、结构化表格、携程面试题）、nix/vibe-coding/IM発明の議論戦、求職2件、二手AI主機、top域名扯皮、Anthropic骂街=朝 take 2 で記録済みの再収录、微信小游戏、PolyWorkBench（09-08物・プレビューのみ）、wechat-media 旧記事（date: が 2017〜2026-03 の sogou 再収录群）。
|- note: 兄弟セッションの作業ツリー改変（config/、skills、huawei/mediatek、distillation 分）はコミット対象にしない。ページ分（deepseek/openai/gpt-image-2）と index/log 分を個別 stage して2コミット。

|## [2026-09-13] newsletter-triage | （空振り／no-op）
|
|- プリラン ok:false（failed to parse JSON）だが、output_path の ## Response にパース可能な完全な JSON が存在（case a、parse-only）。checkpoint_run_id=20260913T070035Z として恢復。
|- 収集結果は新規候補0件（candidates=[]、processed_count=0）。前日の Tech Taiwan Semicon Series 2（09-11配信分）は既に対象済みで、Maildirに新規ニュースレターなし。take、reference、skip いずれも発生せず、Wiki更新なし。
|- 作業ツリーに残存していた09-12収集分の未追跡ファイル（digest 1件 + raw記事重複5件、すべてSemicon Series 2の配信リンク違い）のみを inbox コミット（8dfac6d）として保存。ページ改変なし。
|
|## [2026-09-15] active-crawl | Tencent-Hunyuan/MCP-China（deepdive・リレー観察）
||
|### Wiki更新
|- `entities/tencent-hunyuan.md` — **更新**: 「2026年9月11日〜15日の状況」節追加。9/11〜15のdigest/inboxgrepで混元/元宝/WorkBuddy言及ゼロ=静穏期継続、Hy3.0正式版未リリース継続を確認。
|- `concepts/mcp-china.md` — **更新**: §11「8/18〜9/14静穏期」節追加。新規発表/CVE/仕様動きなし。「32Skills+8MCP」解説(本文3/23)の連日再収載とscore 846→850微増を長期トラクションの傍証として記録。Java版精简MCP Client実装(9/13, score 0)は低反響。
||
|### hot-topics.yaml更新
|- slug: tencent-hunyuan — last_crawled 2026-08-24 → 2026-09-15（high/deepdive、22日ぶり）
|- slug: mcp-china — last_crawled 2026-08-17 → 2026-09-15（high/deepdive、29日ぶり）
||
|### 見送りトピック
|- qwen(09-04更新済・11日), deepseek(09-05更新済+09-13/14 triageで継続中), kimi(09-11更新済・4日): 3日ルール未達または同日朝近傍のtriage対象と重複するため見送り。
|- web検索(web_search/web_extract)はcron環境で不可のため未使用。ローカルdigest/inbox直接grepによるリレー観察のみ。
||
|## [2026-09-14] crawl-triage | split crawl (run 6c9d8a21f0b4、LLM-triage context長超過のため手動判定)
|
|- プリラン ok:false。output_path の ## Response が空・末尾 ## Error に context length exceeded（case b、9日連続のcase b）。triage_latest.json は stale のまま。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製群＋旧 v2ex 候補、一意8件・すべて stale/暂无内容）。
|- 当日 inbox 直接クロール（v2ex 09-13/14 計40件・juejin 09-13/14 計45件のうち content-hash 重複排除後の実質ユニーク物）からの手動トリアージ。09-13 朝分の openai/anthropic（降智検証手法・陶哲轩警告）は take 済みなので再集約しない。take 2 / skip 中心。
|- take 1: entities/deepseek.md に「続報（2026-09-14）」節追加。juejin「计算机魔术师」（本文日付 2026-09-11、score 4、プレビューのみ）の「梁文锋が株主名簿を自ら審査」を含む科創板 IPO 準備観測（第2輪5000億元評価額融資から3か月、年内起動計画）を単一ソース・未検証として記録。
|- take 2: concepts/doubao.md の豆包输入法 Windows版節に「9b. Windows 正式版リリース観察（2026-09-14）」小节追加。V2EX t/1241746 の正式版リリース観察（プレビューのみ・単一ソース）を 09-09 のリリース観察に対する継続観察として記録。
|- skip: V2EX t/1241918「Fable 5.1 和 Astra 都画不出一个 SVG」(score 0、単発愚痴・恒久性なし)、V2EX t/1241919「AI 中转站都已经跑路或者关站了」(score 0、正文「不知道是什么原因」のみ・恒久性なし)、juejin「多智能体不是越多越好（Google Towards a Science of Scaling Agent Systems）」(スコア0・プレビューのみ・论文解説)、juejin「滴滴面试官 SKILL.md 按需加载」(プレビューのみ・agent-skills 既存論点の反復)、juejin「AI Agent 的边缘困境」(score 0・正文数行のみ)、juejin「用 Deepseek 复刻 V2EX Codex 皮肤」(showcase)、V2EX「整理 MiniMax H3 Max 视频 Prompt 合集」(showcase 系)、09-13 分の再収录（降智検証/陶哲轩中转站=朝 take 済み、Cursor转Codex/IDEA Qoder/Kimi K3三千万=既知の再収录・風刺）、checkpoint 旧候補（暂无内容・aafeba3f 複製群）。
|- note: 兄弟セッションによる index/log の同時改変に注意。ページ分（deepseek/doubao）と index/log 分を個別 stage して2コミット。

|## [2026-09-14] crawl-triage(2) | split crawl run 2（run 6c9d8a21f0b4、LLM-triage context長超過のため手動判定、重複基準=6707113）
|- プリラン ok:false（case b、context length exceeded 35,724 tokens）。triage_latest.json は stale のまま。チェックポイント候補60件は既知の定型崩壊（aafeba3f 複製群＋旧 v2ex 候補、一意8件・すべて stale/暂无内容）。朝のコミット 6707113（DeepSeek IPO / 豆包 Win）を重複基準として今日の inbox を手動トリアジ。v2ex はポスター/警告スレ/FRP転用/衝撃の語兆スレ（恒久事実なし）、wechat はシリアルニュース/解説系（いずれも既存論題の返し）、AI 中转站モデル低下の話題（一時的な話題・恒久性なし）は skip。
|- take 1: entities/anthropic.md に「続報（2026-09-14 run 2）」小節追加。juejin「计算机魔术师」（本文日付 2026-09-13、score 4、プレビューのみ）の Amodei「2年以内に人間介入なしの自主優化」主張 + 自社コード80%が Claude 生成（エンジニア産出8倍化）という新サブジェクトを単一ソース・プレビューのみ・未検証として記録。朝の anthropic 節（中转站 E2E 波及）とは対象が重ならない。

|## [2026-09-15] newsletter-triage | ChinAI #374（パイプライン case b、生存ファイルのみ commit）
|
|-　プリラン ok:false。output_path（b8e1c2d9a604/2026-09-15_07-14-46）の ## Response は空、末尾 ## Error に HTTP 503 「Local LLM server is busy」（case b、10日連続の case b）。LLM トリアジ未実行のため回収可能な decisions は存在せず。
|-　注入チェックポイント（ok:true、run_id 20260915T070025Z）は ChinAI #374：中国初の AI 生成長編 TV シリーについての収集 10 件（多くは同一記事の multi-URL 注意ポイント）。しかしこのジョブ（LLM トリアジ実行パイプライン）は wiki 編集禁止のため、take 判定を自前で行わない。
|-　参考 skip 候補：「泥流后，消失在吉隆口岸的人」（非 AI テーマ）、Chinese Text Project、Why We Like Things（AI 関連性薄い）。本日の wiki 編集なし、ChinAI #374 digest + raw 11 ファイル（定形の multi-URL 重複群含む）のみ commit（inbox: newsletter collect 2026-09-15）。

|
|## [2026-09-15] crawl-triage | manual (case b: LLM stage context-length failure)
|- cause: LLM-triage stage RuntimeError 'Context length exceeded (33,251 tokens). Cannot compress further.' (run_id 20260915T090035Z). Case (b) confirmed: `## Response` empty, `## Error` is the context-length error. The injected checkpoint at the file tail IS fully intact (candidates 49 items, wechat-media 42 / juejin 6 / v2ex 1) and was used as the candidate inventory; take/reference/skip split is this agent's own manual triage.
|- checkpoint collapse baseline: 49 raw candidates -> 16 unique by (source, 8-char content hash). wechat-media 42 -> 12 unique, ALL stale re-crawls confirmed by frontmatter date (2017-12 / 2018 / 2023-11 / 2024-08 / 2025-01 / 2025-02 / 2026-04 / 2026-08-03 / 08-12). No aafeba3f flood this run (unlike 09-04..09-12). v2ex 1 = 暂无内容 placeholder (Qwen毕业, 09-14/09-15 log skip-listed, not re-opened).
|- take (1): entities/iris-allspark.md — new entity page. AllSpark (Xiaohongshu) open-source search agent (juejin preview-only + full text via juejin content API). Iris-mini 35B/3B act vs Iris-pro 397B/17B: BrowseComp-ZH gap only 0.3 (84.8/85.1); core thesis context management > param scaling; Apache 2.0; all benchmarks team-self-reported -> marked unverified.
|- reference (2): concepts/rag.md dated subsection (pgvector ch.04, alignment thesis + n-gram-hash offline pseudo-vector fallback); concepts/agent.md dated subsection (OpenAI/Anthropic/AWS retry chain: classify-before-retry, header-first retry-after, jitter, SDK default maxRetries=2, 'retries cost tokens').
|- skip: juejin explainer series chapters with no new durable facts (Harness ch.03 score 45, Context Engineering ch.05, Loop Engineering ch.06, Config-as-governance ch.07, MCP ch.02, Agent安全 ch.06, AI编程工具对比=pre-scraper tooling, 从工具调用到上下文工程 ch.04=series pointer only), wechat-media stale re-crawls (ALL 12 unique, incl. 2017 机器之心 articles, 2018 无人分享无人转发 viral piece, 2023 硅谷格局重塑, 2024 华为算力/具身智能, 2025 吴恩达教学/DeepSeek开源日), v2ex Qwen毕业 placeholder (log skip-listed).
|-同日朝の newsletter-triage（ChinAI #374 collect-only）とは対象が重複しない。
|- notes: raw article saved to wiki/raw/articles/juejin--iris-allspark-search-agent.md. Commit scope: iris-allspark.md + raw + rag.md + agent.md (pages step), then index.md + log.md (index step). mcp-china/ai-agent bullets were considered but dropped — low value.
|
|## [2026-09-15] crawl-triage(2) | case-(b) 手动 triage (run_id 20260915T121023Z) — Amodei「踩刹车」公表 + DeepSeek V4.1 Flash 实测分歧
|- LLM段: context-length 失败（33,251 tokens）で case-(b)。LLM トリアージなし。当日16:05 UTC の朝 commit 8655608（Iris/RAG/agent）を重複基準に、fresh inbox（v2ex 49 + juejin 21）のみを当セッション自身の判断で手動トリアージ。checkpoint 候補14件は全stale（hash 8/14、afcba150×3 等、朝 commit 処理済み）。
|- checkpoint run_id: 20260915T121023Z（収集候補 14 件、うち unique 8 件・全 stale）
|- take: entities/anthropic.md — 掘金『黄仁勋自曝和特朗普通话，讨论AI』（id 7684775106696060974）+『全球最聪明的几个人,劝你们别卷了』: Amodei 本人名義長文『我们必须给前沿踩刹车.』（9/12付）の中文媒体公表確定と 9/14 All-In Summit での黄仁勲×特朗普電話（「AI は減速しない」「中国を追撃中」）を「続報（2026-09-15 run 2）」として単一ソース・プレビューのみ・未検証で記録。09-14 run 2 の呼吁報道（Dario/Fei-Fei/OpenAI 共同声明）のエスカレーション連鎖の続報。raw 保存 juejin--huang-jensen-trump-call-ai-pacing.md
|- take: entities/deepseek.md — V2EX『Deepseek V4.1 Flash 真实体验：每天20块，没想到让我刮目相看』（score 69）: agent/コード能力大幅向上の実測を 09-12 不満蓄積反応に対する逆向き反応＝用途層分岐の兆しとして「続報（2026-09-15 run 2）」に記録（単一ソース・未検証）。公式発表不在により V4.2 Pro リスク継続。raw 保存 v2ex--deepseek-v41-flash-positive-review.md
|- skip（v2ex 主要）: 暂无内容多数 / 『新模型发布后你们还无脑吹吗』=朝 commit GPT-5.1 反応集約と同一性格 / Kimi2.5-K3 对比=朝 record 済み chain / DeepSeek 官方 ocr / web 版图片识别异常 / 支付宝 QQ 回复=旧聞 / 『你们用不用AI的结论』=哲学論争 / 『papi酱事件后』=風向標 / 美债利息=非AI / 苹果账号/域名=プロモ / 代充中转=プロモ / Qwen毕业=log 記録済み / DeepSeek 网页版异常 / Claude Fable5 优惠=プロモ / 『为什么国内模型越来越像』/『模型不是越大越好』=反復論 / 『三巨头罕见共识』=同一 chain / 字节内网截图 / DeepSeek 招聘 / PIP 镜像 / 100天手搓Agent / 35万简历 / 开源是噱头=反復論 / 75年定律=旧聞 / 面试被问=日常 / 苹果地图 / 豆包违规=単発 / 『我做了个工具』=自我宣伝 / 9月模型排名=一覧 / 『模型进步速度』=朝 commit 既出 / 『AI大模型到底在卷什么』=反復論
|- skip（juejin 主要）: 『LLM评测的失效』=朝 commit 既出の批判 chain / 多模态向量检索=解説続編 ref 相当 / 30万Token成本=解説 / DeepSeek 提示词/命门=解説 / 前端转型=日常 / 多Agent 协作=解説 / Claude Code 工作流=解説 / AI版Excel=自我宣伝 / 秋招八股=日常 / Skill 原理=解説 / OpenClaw 运维=解説 / Agent 可观测性=解説 / Kimi 微调=解説続編 / Agent 记忆系统=解説 / 豆包限流=断片 / 59元会员=朝 record 済み chain
|- note: 同日朝の crawl-triage commit 8655608（16:05 UTC、run_id 20260915T090035Z）と newsletter-triage（ChinAI #374 collect-only）はいずれも対象が重複しない。Amodei/黄仁勲 item の正文はプレビューのみで、正文全量が受領しても新事実（刹车の具体政策案）は未確認。当 run の take/skip 分割は当セッション自身の手動トリアージ。commit scope: anthropic.md + deepseek.md + raw×2（pages step）、その後 index.md + log.md（index step）。
|- additional dedup (evening pass): 'LLM评测的失效' (id 7684818664325316650, published 09-15) was ALSO taken by sibling active-crawl session d113e465 commit 2949045 as new concept page concepts/ai-math-limits-debate.md (scaling-law-limits debate, benchmark-reliability skepticism, '模型聪明但不可靠' consensus, SWE-bench Verified contamination argument). This session's earlier skip note for that item ('=朝 commit 既出の批判 chain') was inaccurate and is corrected here; no duplicate take from this session.
|- commit hygiene: pages commit contains anthropic.md + deepseek.md + juejin--huang-jensen-trump-call-ai-pacing.md ONLY. Sibling-modified files in the working tree (concepts/rag.md, concepts/agent-skills.md, concepts/mcp-security.md, entities/huawei.md, entities/mediatek.md, raw/articles/substack.com--techtaiwan--0674ce3b.md, concepts/ai-math-limits-debate.md) and sibling raw-file mods are left for their own sessions. Untracked inbox/juejin/2026-09-15-* fresh files deliberately NOT staged (shared dir; bulk staging would pull other sessions' untriaged items).
| ## [2026-09-16] newsletter-triage | empty checkpoint (run_id 20260916T070022Z)
|- pre-run parse failure case-(a): 「failed to parse JSON response」だが、「## Response」内の LLM JSON は完全。checkpoint ok:true / candidate_count:0 / decisions:[] を正しい queue として采用。
|- 新規受信なし。直近の未処理は 2026-09-14 ChinAI #374（既に inbox 保存済み）。take/reference/skip とも 0 件。
|- collect-only コミット bdae7e0: wiki/raw/articles/substack.com--techtaiwan--0674ce3b.md の再取得タイムスタンプ更新のみ（本文なし、profile ページ）。wiki ページ変更なし。push 済み。


| ## [2026-09-16] crawl-triage(2) | manual triage (case-(b), LLM context-length fail 33,666 tok)
|- run_id 2026-09-16T12:00:00Z（latest.json）。pre-run parse failure は case-(b)（コンテキスト超過・トリアージデータなし）→ 手動トリアージへ。
|- 候補 150 件（生）→ 重複排除後 44 件ユニーク。朝の run（Codex 続報、openai.md）で covered 済みの v2ex/juejin 反響群を除外。
|- take 1: entities/deepseek.md —「続報（2026-09-16）」節追加。Harness「数週間で GitHub 200k+ star」主張（古茗前端团队・本文日付 09-14・本文受領部に含む・単一ソース未検証）、解説シリーズ ch.08（多Agent）、8/13 解説の再クロール（新事実なし・参照のみ）。
|- reference 1: concepts/agent-skills.md —「続報（2026-09-16）」節追加。滴滴面试官 Skill 監査記事（09-06 既録）の再クロール本文受領を新事実なし・トピック常態化の傍証として記録。
|- skip（主）: Codex 无限上下文は朝 take 済みの本文受領版だが新事実なし、GPT-5.6/Sol/terra 型落ち解説、LangChain 実戦連載 ch.05・AI Coding 教程 ch.03（解説続章）、Agent 安全/权限/Harness 解説群、随机数/AGI 実装/1M context 実測スレッド等。
|- 同日朝の Crawl Triage（Codex 続報）とは対象が重複しない（DeepSeek/Skills 側のみ）。index.md run 2 セクション追加。skills/ 配下の修正は他セッションの作業のため本コミットに含めず、wiki/ のみ stage。

| ## [2026-09-17] newsletter-triage | no-op (case-(a), empty checkpoint)
|- pre-run parse failure ("failed to parse JSON response") は case-(a)：## Response 内の JSON が完全に整形（decisions:[]）であったため正しい queue として采用。
|- run_id 20260917T070004Z（_checkpoint.ok=true、candidate_count=0）。新規受信なし。直近の未処理は 2026-09-14 ChinAI #374（既に inbox 保存、09-15 コミット済み）。
|- take/reference/skip とも 0 件。inbox/newsletters/ も wiki/raw/articles/ も git status 上未追跡なし（09-15 以降の新規ファイルなし）。wiki ページ変更なし、index.md 変更なし。ログのみ追加。

| ## [2026-09-17] crawl-triage | manual triage (case-(b), LLM context-length fail 34,533 tok)
|- run_id 20260917T090201Z（latest.json）。pre-run parse failure は case-(b)（## Error = コンテキスト超過 34,533 tok・トリアージデータなし）→ 手動トリアージへ。チェックポイント 60 candidates → ハッシュ重複排除で 8 unique（53× aafeba3f 2017年記事洪水＝確立基準）、うち 7 件は 4-7 月の旧 v2ex スレッドで重複据え置き。
|- take 1: concepts/agent-team-swarm/index.md —「実測データ：多Agent分解的产出守恒律」節追加。掘金・米小虾「拆给 8 个子智能体，只拿回 2-3 倍信息」（本文日付 09-16、score 0）の 8子Agent=情報回収2.3倍頭打ちという定量主張を、4月の楽観的実証（yezannnnnn 4Agent例）に対する反証寄りの初期事例として記録（単一ソース・プレビューのみ・未検証）。
|- reference 1: concepts/agent-skills.md —「続報（2026-09-17）」節追加。SkillOpt 自動進化提案（初出 06-11）の再登場と JavaGuide Superpowers 記事（09-13 既録）の3度目再クロールを新事実なし・参照のみとして記録。
|- skip（主）: Amodei「踩刹车」関連（09-15 既録）の再クロール、Kimi K3 三千万足矣（風刺・07-27）、Cursor转Codex（05-10）・32 Skills（03-23）・IDEA Claude Code（07-03）等の旧記事再収録、GPT6/Astra 無限能源・代充/邀請码/中转站系 promo、転職/求人/雑談系 v2ex スレッド、RSI・别卷了（anthropic.md 09-15 既録範囲）、Harness ch.08・第23章（解説続章）、RAG 入門解説群。
|- 同日朝の newsletter-triage（case-a no-op）run_id 20260917T070004Z とは対象が重複しない。当 run の take/skip 分割は当セッション自身の手動トリアージ。commit scope: agent-team-swarm + agent-skills（pages step 9495731）、その後 index.md + log.md（index step）。

| ## [2026-09-17] crawl-triage(2) | manual triage (case-(b), LLM context-length fail 32,873 tok)
|- run_id 20260917T090201Z（latest.json、朝 run と同一 checkpoint）。pre-run parse failure は case-(b)（## Response 空・## Error = コンテキスト超過 32,873 tok）→ 手動トリアージへ。チェックポイント 60 candidates → ハッシュ重複排除で 8 unique（53× aafeba3f 洪水＝確立基準、再検証せず）。重複基準は朝の manual triage（commits 9495731 + 2e05b98）。
|- take 1: entities/openai.md —「続報（2026-09-17）」節追加。WeChat 再クロール「OpenAI 上线模型乖离事件开框架」（09-16 付、プレビューのみ版は 09-16 ファイルで既確認・本日本文受領）の乖離開示フレームワーク（3類型・初期6事例）を単一ソース・未検証で記録。個別事故公表→常設フレームワーク運用への移行を構造的変化として評価。
|- take 2: concepts/agent-skills.md —「続報（2026-09-17 その2）」節追加。掘金「OpenAI 发了一篇 Astra 时代 Codex 提示词清洁指南」の公式4方針を、朝 take の「Skill=負優化」論の公式側再定義として記録（本文未受領・リンク切れ・プレビューのみ）。
|- skip（主）: 花生成像 video promo（score 16 で本日最高得点＝promo が得点上位を張る既知パターン）、DeepSeek V4 Flash 反応（09-06/09-09 集約済み）、KubeWatch/即将垄断/Harness 200k star/微软 token の 09-14・09-16 再クロール、Kimi3・小米集団 chat、别卷了 Anthropic（09-15 anthropic.md 範囲）、安全沙箱・量化 tutorial。
|- sibling 事故復旧: openai.md の作業ツリーに sibling 26f81dc7 のマージ損傷（自分の bullet と朝プレビュー行の1行融合）を発見、git show HEAD でコミット済みは無傷を確認し単一 reconstruct-patch で復元。
|- 同日朝の Crawl Triage run 1（9495731/2e05b98）の take 対象（agent-team-swarm/SkillOpt）とは重複しない。当 run の take/skip 分割は当セッション自身の手動トリアージ。commit scope: openai + agent-skills（pages step 15674ad）、その後 index.md + log.md（本 step）。

| ## [2026-09-18] crawl-triage | manual triage (case-(b), LLM context-length fail 35,302 tok)
|- run_id 20260918T210206Z（latest.json、当日夜 run）。pre-run parse failure は case-(b)（## Error = コンテキスト超過 35,302 tok・トリアージデータなし）→ 手動トリアージへ。チェックポイント 60 candidates → ハッシュ重複排除で 8 unique（53× aafeba3f 洪水＝確立基準、再検証せず）。
|- 重複基準: 同日夕方の Crawl Triage run 2（未コミットの作業ツリー edit＋index.md「本日更新（2026-09-18 run 2）」節）が ZCode .git アップロード疑惑（chatglm.md）と Tencent BrowserSkill（agent-skills.md / browser-use.md）を既に記録済み → 本 run では再オープンせず。
|- take 1: entities/openai.md —「続報（2026-09-18）」節追加。V2EX t/1243079「gpt 20x 在逐步恢复？」の Pro 20x 供給回復観測（reset 卡消化説を含む）を、09-12〜09-16 の供給逼迫アーキュに対する回復シグナルとして単一ソース・未検証で記録。併走の Codex Pro 池宣伝・六折 GPT 宣伝・Claude 養号心得（score 70）は archetype 再出現として集約のみ。
|- take 2: concepts/doubao.md —「9c.（2026-09-18）」節追加。V2EX t/1242930（score 59）による豆包手机 9/16 正式発売と開発者コミュニティ反響の薄さの観察を記録。発売スペックは未受領・単一ソース・未検証。glory-ai-phone.md との併走参照。
|- skip（主）: 复旦NLP 80页Agent综述（frontmatter date 2023-09-17 の sogou 再クロール）、AI每日摘要 2026-03-12（旧 digest 再収録）、Kimi K3 三千万足矣（風刺）、面试/求人/摸鱼/沙龙/量化 tutorial、代充/送会员/中转 promo（Termind 終身会员・GPT代充）、volcano AgentKit 信通院銀弹（自社宣伝稿）、Cursor转Codex 等旧記事再収録。
|- sibling 事故修復: chatglm.md 先頭 frontmatter が「--＋泄漏グリフ」に損傷していたのを復元（git show HEAD で無傷を確認、単一行修復）。当 run の take/skip 分割は当セッション自身の手動トリアージ。同日朝の newsletter-triage とは対象が重複しない。

| ## [2026-09-19] newsletter-triage | Tech Taiwan Semicon Series 3（TSMC白埔CoWoS検証ライン）
|- run_id 20260919T070045Z（_checkpoint.ok=true、candidate_count=6）。pre-run parse failure は case-(a)：## Response に decisions 配列（take1/reference1/skip4）が完全な JSON として残存しており、これを作業キューとして採用。
|- 候補6件は同一 message_id の単一記事（Tech Taiwan Semicon Series 3、2753字）の Substack 配信リンク違い5種＋profileページ139字で、multi-URL digest dedup 確立基準により単一トリアージ対象に集約（09-12 Semicon Series 2 と同アーキタイプ）。
|- take 1: concepts/semiconductor-packaging.md —「TSMC白埔 CoWoS検証ライン計画」節追加。高雄・旧糖業白埔農場に「商用品を生産しないCoWoS検証ライン」＋装置サプライヤー同址共同検証（秦永沛COO発言、Semicon Taiwan 2026 の议程外会合が発端）を記録。本編は会員限定・予告パートのみ受領。
|- take 1（同記事の第2シグナル）: concepts/ai-infrastructure.md —「All-Inサミット電話とAI減速論争の政治化」節追加。黄仁勳×Trump公衆電話、Anthropic/OpenAI/xAI CEO減速発言→Nvidia株急落、「AIデータセンター制限」の中間選挙争点化、騰旭程正樺の「来年の暴落の分岐点」警告を単一ソース・未検証で記録（09-15 anthropic.md の Amodei 表明の市場側帰結として併走参照）。
|- reference 1: open.substack restack-comment 版（a79b76fc）は take 本文（0bfe47dc）の検証用パスとしてのみ記録。skip 4: app-link×2・read-in-app・profileページ（0674ce3b は 09-15 既知ファイルの再取得）。
|- commit scope: semiconductor-packaging + ai-infrastructure + raw/digest 新規6点（pages step）、その後 index.md + log.md（index step、同一領域の他セッションエントリを含む可能性あり）。

## [2026-09-19] crawl-triage | manual triage (case-(b), LLM context-length fail 35,302 tok)
|- run_id 20260919T090149Z（latest.json、当日朝 run）。pre-run parse failure は case-(b)（## Response 空・## Error = コンテキスト超過 35,302 tok・トリアージデータなし）→ 手動トリアージへ。チェックポイント 60 candidates → ハッシュ重複排除で 8 unique（53× aafeba3f 洪水＝確立基準、再検証せず）。v2ex 候補 7 件はすべて無内容 or 過去集約済み。
|- take 1: concepts/harness-engineering.md —「中国語圏での議論動向」に「検索バックエンド実測: LSP vs grep（2026-09-19）」bullet 追加。V2EX t/1243146 の個人定量実測（LSP 自発選択率 0〜6%・強制で成功率 100→89%、精确率 0.76→1.00 だが召回率不変、同名多リポジトリで F1 +0.246、最大改善は返却フォーマット変更で pass@1 0.67→0.83・読み出し 15.2→3.2 回）を認知制品理論の実測側裏付けとして単一ソース・未検証で記録。
|- take 2: concepts/in-context-learning.md —「中国語圏での再検証動向（2026-09-18追加）」節＋研究文献 1 行追加。掘金「米小虾」（09-17 产出守恒律の続投筆者）による論文《Few-Shot Degradation Is Not What It Seems》(arXiv:2609.15990) 解説「加了 20 条示例反而变差」の論旨（few-shot 改善のプロンプト長混入）を、本ページの「例の質」記述への条件付き反証シグナルとしてプレビューのみ・未検証で記録。
|- reference: V2EX t/1243087「TypeSafe Jev」（構造化決定特化の別枠モデル、250K tok/s・1,200 RPM 主張）は関連ページ未存在のためエンティティ化見送り（単一ソース・一次情報不明）。
|- skip（主）: Skills 系紹介洪水（Claude Code 9 大神/32 個亲测/27 外挂/商汤 skills/boss-call-skills＝agent-skills.md 集約済みアーキタイプ反復）、TypeSafe Jev 派生（Jev 目録 433/无福-X プラグイン）、DeepSeek Harness 03・15款插件（03 章はプレビューのみ・シリーズは 09-10 節で集約済み、插件記事は 09-08 再収録既知）、别卷了 Anthropic（date 09-14＝anthropic.md 09-15 続報節の範囲）、面试/求人/摸鱼/台風のwebsite/量化/教程、代充・六折 GPT・Pro 池・倍率 0.24 等 promo、豆包手机/gpt 20x/ZCode（09-17・09-18 run 集約済み）、Cursor转Codex 旧記事再収録。
|- 重複基準: 同日朝の newsletter-triage（0d23de8/ab637e3、Tech Taiwan）とは対象が重複しない。当 run の take/skip 分割は当セッション自身の手動トリアージ。commit scope: harness-engineering + in-context-learning（pages step）、その後 index.md + log.md（本 step）。

| ## [2026-09-21] newsletter-triage | no-op (case-(a), empty checkpoint)
|- run_id 20260921T070011Z（checkpoint ok: true、candidate_count=0）。pre-run parse failure は case-(a)：## Response に JSON 完全（decisions=[]・processed_count=0）→ 回収済みの空キューが正当な作業キュー。チェックポイント candidates=[] 本体と一致。
|- ChinAI は #374（9/14）、Tech Taiwan Semicon は Series 3（9/18、09-19 take 済み）以降の新着メール未着信。本日はトリアージ対象となるニュースレター信号なし＝完全なノープラン。
|- 09-20 run（20260920T070053Z、commit 28a362b）と同型の empty-checkpoint no-op。wiki 生ファイル・digest 生ファイルとも新規なし（git status 確認済み）→ collect-only commit 対象もゼロ。当 run は読み取り専用 no-op。

| ## [2026-09-22] newsletter-triage | case-(b) 503 no-op / collect-only (ChinAI #375)
|-　run_id 20260922T070006Z（checkpoint ok: true）。pre-run は case-(b)：## Response 空、## Error に HTTP 503（Local LLM server is busy）。triage LLM は不認のため take 判定なし。
|-　対象：ChinAI #375 "Critiquing Anthropic’s Variant of Pacing the Frontier"（Jeffrey Ding，Anthropic の Pacing the Frontier 論集への反論 + Trump AI 白紙/安全論、Chip War #280 再挿入、マレア進步論文など 13 リンク）。digest 1 + raw 13（マルチ URL 重複含む）を commit 7a93ef8 で collect-only 保存。
|-　take 判定は次回の triage ジョブに延期（case-b 規則：自前 take を行わない）。wiki ページは本 run では未変更。
| ## [2026-09-22] crawl-triage | case-(b) context-length 失败 / 手動トリアージ
|-　run_id 20260922T090151Z（_checkpoint.ok=true、candidate_count=60）。pre-run は case-(b)：## Response 空、## Error に RuntimeError: Context length exceeded (35,467 tokens)。確立基準どおり 60→8 ハッシュ重複排除（aafeba3f 氾濫 53 部＋旧 v2ex 7 件、全件 stale）。
|-　当日 inbox 45 件を直接スキャンして手動トリアージ（take 判定は当セッション自身のもの）。take 相当 1（参考記録含む）: concepts/harness-engineering.md に「Claude Code から Pi への移行論（2026-09-22）」bullet 追加 — JavaGuide の Pi/OMP 転移論（初出 09-20、本文冒頭のみ・単一ソース・未検証）。
|-　agent-skills.md に Superpowers 集団卸载記事（初出 07-16、score 101 の再クロール）の続報節を追加（参照のみ・新事実なし）。
|-　skip（主）: Jev「哑巴模型」騒動 3 本（Jev是什么/别吹 Jev/jev-ultrafast 深度解析 — 本文いずれもプレビューのみで新事実の裏付けなし、スクープ未成立として送り）、Kimi K3 三千万足矣（風刺・再クロール）、复旦NLP 80页综述（sogou 再クロール）、AI每日摘要 2/26・3/21（旧 digest 再収録）、SpokenWOZ（既存 concept カバー済み）、面试/求人/内推、代充/代理/码/promo（ZooProxy・Setapp 车位・播放器送码）、32 Skills+8 MCP（初出 03-23 の再クロール）、Cursor转Codex（初出 05-10 の再クロール）、IDEA CC GUI（07-03 再クロール）、LangGraph RAG 解説、鹈鹕绘画 meme、NAS MCP・降智监测站（side project 宣伝、durable な新事実なし）。
|-　sibling 併走注意: index.md と大半の wiki ページに別セッションの未コミット変更が作業ツリーに存在（git status で確認）。当 run のコミットは対象ページ 2 点のみ狭く stage する。同日朝の newsletter-triage（503、ChinAI #375 collect-only 7a93ef8）とは対象が重複しない。

|
|## [2026-09-23] newsletter-triage | no-op (case-a)
|
|-　チェックポイント 20260923T070043Z（ok: true）は正常だが candidate_count: 0 のクリーンな空候補。Maildir未処理なし、最新ダイジェスト ChinAI #375 は 09-22 に collect-only コミット済み（7a93ef8）。take 対象なし、ウィキ編集なしの正当なノープン。
|-　プリランスクリプトの ok: false エラーはペイスリーダエラー（case-a）。output_path の ## Response には正常な decisions: [] JSON が整然と残っており、上流 LLM は成功している。新規・既存ページ変更どちらもなし。
|
|
|## [2026-09-25] newsletter-triage | no-op (case-a)
|
|-　チェックポイント 20260925T070015Z（ok: true）は正常だが candidate_count: 0 のクリーンな空待選。Maildir未処理なし、inbox/newsletters・wiki/raw/articlesともに 9/24 以降の新着なし。最新ダイジェスト ChinAI #375（9/21）は 09-22 に collect-only コミット済み（7a93ef8）。take 対象なし。
|-　プリランスクリプトの ok: false エラーはパーサーリーターエラー（case-a）。output_path（2026-09-25_07-12-38.md）の ## Response には正常な decisions: [] JSON（checkpoint_run_id 20260925T070015Z、summary_ja 付き）が整然と残っており、上流 LLM は成功している。ウィキ編集なしの正当なノープン。
|

|## [2026-09-26] trending-topics | 日次レポート（新規ページなし・クロール再提案のみ）
|
|-　分析期間 2026-09-23→26（3日間）、trending_topics.py --days 3。独立2ソース以上のトットィク23件。集中量: v2ex 79 / juejin 82 / wechat 49 / 36kr 0 / zhihu 0。
|-　新規Wikiページ推奨: なし。全24トレンディングトットィクに既存ページ（ai-agent/claude/openai/deepseek/gpt/mcp/gemini-google/vibe-coding/llama-meta/anthropic/cursor/kimi-moonshot/rag/tencent-hunyuan/qwen/minimax/fine-tuning/doubao/ai-safety/function-calling/openclaw/rlhf-alignment、規制=china-ai-regulation）。
|-　クロー候補: 文心一言/Baidu（entities/baidu-ernie.md、hot-topics未登録）は再提案・要判断として記録。今回はトレンディングリスト未登録、かつ china-ai-agent-ecosystemの search_hintsに「百度文心5.1 DAA」「百度Create2026」が既に存在=間接カバー済み。再提案履歴 09-07/09-09/09-23。
|-　ホット(4+ソース)15件はすべて hot-topics に slug または間接カバー（claude/anthropic=anthropic.md、cursor=cursor-china-adoption、豆包=doubao、混元=tencent-hunyuan、微調整=サイドストリーム）。新規YAML提案なし。
|-　36kr=0、zhihu=0は 09-23に続く再現（ウォッチ項目、T2パイプライン観察対象）。v2ex/juejin/wechat は正常。
|-　wikiページ変更なし（レポートのみ）。
|
||## [2026-09-26] newsletter-triage | 収集のみ（case-a、takeなし）
|
|-　チェックポイント 20260926T070006Z（ok: true、ニュースレター Tech Taiwan）。応選6件はすべて同一 message_id（<20260925102740.3.f3cdae5fc994b046@mg-d1.substack.com>）の単一記事「Did Jensen Huang Fool Everyone?（抄録版）」の Substack 配信リンク違い5条 + profileページ139字。multi-URL digest dedup 基準で単一トリアージ対象に集約。
|-　LLMトリアージは成功（case-a、output_path 2026-09-26_07-15-54.md の ## Response に decisions 配列整然）。reference 1件（semiconductor-packaging の参考、半導体センティメントシグナルのみ）+ 重複skip 5件。本文は1041字プレビューのみで正文未受領、恒久事実なし。新規takeなし、wikiページ編集なし。
|-　今日の収集ファイル（digest f9d9fda5 + raw 6件、うち5件新規、techtaiwan profileは既存ファイルの再取得）を inbox: newsletter collect としてコミット。
|
|## [2026-09-27] crawl-triage | no-op (case-b 6th, prior-session take commit)
|
|-　LLM stage failure (case-b): context-length RuntimeError ~31,417 tokens in output_path (6c9d8a21f0b4 / 2026-09-27_09-10-33.md). Checkpoint 20260927T090219Z fingerprint confirmed again: 60 candidates -> 8 unique (53 copies of aafeba3f). Settled operating norm, no re-investigation.
|-　Fresh inbox (09-26 09:10 → 09-27, juejin 105 + v2ex 15, no new wechat) triaged manually by a prior session of this pipeline. Durable takes were already committed as 2e0e6c0 (wiki: crawl-triage 2026-09-26 — OpenAI sandbox-breach + Claude bio-discovery + Jev concept page): entities/openai.md + entities/anthropic.md + concepts/jev-decision-engine.md (new) + claude-code-router link. This run verified those commits, completed the index.md 09-26 section that had been left behind, and committed wiki files + 4 take inbox sources as 2749534. No new durable facts on re-read; no re-aggregation.
|-　Skip: GPT-6 Sol / Claude Opus 5.5 / Claude Cowork comparison posts (hashes 0f4a7654, 271c864e, 2f99a09f, 8363e28f, 37fc13f4, 3509d4d8) = release-arc reactions, already aggregated; editor-shift set (C4LLLM, Zed, terminal agents) = low-score personal threads; tutorial/SEO explainer flood (MCP, RAG, Agent, Harness glosses etc. ~50 items); promo/satire (Claude Code 100M Star absurd post); V2EX empty-body; Pi/Claude Code comparison = subjective.
|
|
|## [2026-09-28] newsletter-triage | no-op (case-a empty-candidate)
|
|　LLM stage succeeded (case-a): pre-run parser reported ok:false, but the output file's ## Response holds a parseable decisions:[] JSON. Checkpoint 20260928T070014Z is intact with candidate_count:0 — a genuine empty-candidate run (no new newsletter mail today), not a case-(b) failure.
|　No take/reference decisions; no new newsletter collection files in inbox/newsletters/ or wiki/raw/articles/ today (untracked raw files are 09-24/25 leftovers already logged on 09-26/27). Nothing to ingest — logged no-op only.
|

|## [2026-09-28] crawl-triage | no-op (case-b 7th, manual triage: zero durable takes)
|
|-　LLM stage failure (case-b, settled operating norm): context-length RuntimeError ~31,675 tokens in output_path (6c9d8a21f0b4 / 2026-09-28_21-10-35.md). ## Response is empty (no decisions JSON), ## Error holds the context-length traceback. No re-investigation per skill norm.
|
|-　Checkpoint 20260928T210215Z (latest.json, candidate_count=60): fingerprint confirmed again 60 -> 8 unique (53 copies of the aafeba3f flood). triage_latest.json remains stale from 08-27. Judged via manual inbox triage.
|
|-　Fresh inbox (09-27 09:10 -> 09-28, juejin + v2ex, no new wechat) triaged manually. Take judgement in this entry is this session's own (no LLM decisions existed). Take 0 / Reference 4 / Skip: the rest.
|
|-　Reference (no durable facts, preview-only): (1) juejin dbb2f4e8 「推理配置漂移比报错更危险」 (09-28, score 0) — inference-config-drift explainer, analogies only, no named harness design; concepts/harness-engineering.md left unchanged. (2) juejin 5f042f6d 「大模型会规划但机器人不会行动」 (09-28, score 0) — VLA/humanoid control explainer, preview-only. (3) juejin 8a939559 「Hindsight experience layer」 + 0487967d 「OpenRig」 (09-28, score 0) — side-project showcases adjacent to harness/memory themes.
|
|-　Skip highlights: JavaGuide 「再见 Superpowers」 (07-24 original, 4th+ recrawl, already recorded 09-13/17/22 in concepts/agent-skills.md as no-new-facts); 「多智能体失败根因」 (2c35772b, 09-03 old, saturation-recollection of the 09-17 output-conservation take on concepts/subagent-orchestration.md); Anthropic bio-discovery (preview-only re-collection of the 09-24 news already in entities/anthropic.md 09-26 entry); Claude-Opus-5.5/KYC posts (chains recorded 09-25/27); V2EX promo/carpool/account-farming threads; old-date resurfaces (再见百度 05-13, GPT-5.6 07-09, draw.io Skill 08-27).
|
|-　Result: zero wiki page edits, zero new pages. Committed this no-op log entry only (narrow pathspec). Dedup baseline: HEAD c902cd (09-28 newsletter no-op) and the 09-27 crawl no-op (2749534) covering the 09-26 takes.
|
|## [2026-09-29] trending-topics | 日次レポート（新規ページなし・新規YAML提案なし）
|
|- 分析期間 2026-09-26→29（3日間）、trending_topics.py --days 3。独立2ソース以上のトレンディングトピク19件。収集量: v2ex 81 / juejin 86 / wechat 59 / 36kr 0 / zhihu 0。
|- 新規Wikiページ推奨: なし。全19トレンディングトピクに既存ページ（ai-agent/claude/mcp/openai/vibe-coding/gpt/deepseek/rag/cursor/anthropic/gemini-google/doubao/llama-meta/qwen/kimi-moonshot/tencent-hunyuan/multimodal/china-local-deployment/quantization）。
|- クロール候補: なし。source_count>=3の16件はすべて hot-topics.yamlの slugまたは間接カバー（claude/anthropic=anthropic.md、cursor=cursor-china-adoption、豆包=doubao、混元=tencent-hunyuan、量化=vram-optimization間接、ローカルデプロイ=china-local-deployment、GPT/OpenAI/全球エンティティ=wikiページのみ・意图的未登録）。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判断据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 36kr=0、zhihu=0は 09-23、09-26に続く再現（3回目、2週間ペース）。まだウォッチ項目として観察を続けるが、T2パイプラインの異常確認を検討する段階しつつある。v2ex/juejin/wechatは正常。
|- wikiページ変更なし（レポートのみ）。
|
|
|## [2026-09-29] newsletter-triage | no-op (case-a empty-candidate)
|
|　LLM stage succeeded (case-a): pre-run parser reported ok:false, but the output file's ## Response holds a parseable decisions:[] JSON (b8e1c2d9a604 / 2026-09-29_07-11-51.md). Checkpoint 20260929T070054Z is intact with candidate_count:0 「今日は新規ニュースレターメイルなし」 — a genuine empty-candidate run, not a case-(b) failure (same pattern as 09-28, run 20260928T070014Z).
|　No take/reference decisions. inbox/newsletters/ newest arrival is 09-25 (Tech Taiwan, already committed as 47bf850); no new collection files today. Untracked raw files (cdd6e9a7 Step-5, a9242937 Opus-5.5, 8de6785a Shopify) are 09-24/25 leftovers already logged on 09-26/27. Working-tree dirty wiki pages belong to sibling sessions 「別セッション」 — left untouched. Nothing to ingest 　— logged no-op only.
|

|## [2026-09-29] crawl-triage | manual triage (case-b context-length, 9th consecutive)
|
|　LLM-triage failed: RuntimeError Context length exceeded (37,067 tokens) at output 2026-09-29_09-10-49 (6c9d8a21f0b4). Case-(b) — no decisions exist; manual inbox triage performed by this agent. Checkpoint 20260929T090135Z intact: 60 candidates -> 8 unique after hash dedup (aafeba3f 2017 flood x53 unchanged, daily-collapse baseline holding).
|　Fresh-day scan: 45 inbox files carry 2026-09-29 in the filename; only 21 have date: 2026-09-29 in frontmatter (24 are sogou/juejin re-crawls dated 2017–2026-03, skipped).
|　Take 1: V2EX t/1245566 「谈谈对 ChatGPT 订阅额度砍半的看法」(score 7) — tibo の主張: $200 Pro は额度减半で復活、OpenAI は API 価格低下継続下で契約者別 compute を正式に上限化し始めた、という推論。09-20/09-23 の動的容量管理アークを継続する単一ソース・未検証の durable 変更として entities/openai.md に日付節で記録。
|　Take 2 (same dated section): juejin preview-only 「OpenAI DevDay 今晚开场」(score 0) — DevDay 2026 開幕直前のリーク: 常駐アシスタント「o」と $500/月プランの事前リーク。プレビューのみ・未検証。supply/pricing アーク上の durable-name シグナルとして同ページに記録。
|　Reference (no edit): v2ex t/1245567 阿里云 token plan の API 悪用と約款スレッド(score 1) — 既知の plan 制限アーキタイプ以上の新 durable 事実なし。
|　Skip: juejin 「旗舰被小弟反超 Sonnet 5.5 > Opus 5.5」(プレビューのみ・単一ソース・本文なし); 再见 Superpowers 13a29a98 = 07-24 記事の saturation-recollection (4回目+ の再クロール、take は agent-skills.md に既存); Cursor->Codex 92b6bcfa = 2026-05-10 記事の再クロール (raw は 08-20 に wiki 済); Pi 37fc13f4 = 09-20 再クロール (09-21/22 take commit 済); Kimi K3 三千万足矣 = satire (frontmatter 08-17); 阿里一面/携程 の給与・面接 promo; muse-ai 注册方案 promo; v2ex の生活系/非AIスレッド; side-project promo (漫画生成器/Hotel Lobby/MCP长记忆/台风网站); 日付不一致の wechat 再クロール24件 (SpokenWOZ, LiteLLM-digest など)。
|　Skip cont.: 复旦NLP综述 357bad68 = saturation-recollection — raw 記事はすでに wiki の raw/articles/2026-04-17-...-357bad68.md として存在 (index 登録済)、frontmatter 日付は 2023。
|　Wiki: entities/openai.md 更新 (frontmatter updated 2026-09-23 -> 2026-09-29)、index.md に本日セクション追加。run_id はレポート作成時点で latest.json を再読。
|
|## [2026-09-30] trending-topics | 日次レポート（新規ページなし・クロール候補なし）
|
|- 期間 09-27→09-30：18件トレンディング。36kr=0・zhihu=0（09-23/09-26に続く3回目、watch item、まだパイプラインフラグ門矢ではない）。v2ex 85 / juejin 87 / wechat 62。
|- 新規ページ推奨：なし（全18件すべてにentities/conceptsページ存在）。
|- クロール候補：なし。source_count>=3の16件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/china-ai-agent-ecosystem/china-local-deployment/mcp-china/vibe-coding-china/cursor-china-adoption）または間接カバー（RAG=dify search_hints、多模态=deepseek/chatglm hints）。全球エンティティ（Claude/Anthropic/OpenAI/GPT/Cursor/Gemini/Llama）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|
|## [2026-09-30] crawl-triage | case-(b) manual triage (checkpoint 20260930T210211Z)
|
|-　LLM-triage failed: RuntimeError Context length exceeded (37,059 tokens) at output 2026-09-30_21-10-31 (6c9d8a21f0b4). Case-(b) - no decisions exist; manual inbox triage performed by this agent. Checkpoint 20260930T210211Z intact: 60 candidates -> 8 unique after hash dedup (aafeba3f 2017 flood x53 unchanged, daily-collapse baseline holding). triage_latest.json stale (08-27).
|-　Fresh-day scan: 77 inbox files carry 2026-09-30 in the filename; durable-signal cluster = OpenAI DevDay 2026 follow-ups (morning preview + evening full body), 1 durable take total.
|-　Take: V2EX t/1245843 「OpenAI 一夜更新 20+ 项，能干活的活多了，模型降价了，老用户的账却更贵了」 - DevDay 2026 full-body recap (Dots / ChatGPT Space / GPT-6.1 Sol at 1/5 Astra price / Ultrafast Pro $500 / Agents API with MCP + sub-agents / Sign in with ChatGPT). Morning preview-only section (GPT-6.1 Sol name) upgraded to spec-level receipt as dated subsection 「2026-09-30その2」 on entities/openai.md, single-source unverified. Adjacent juejin commentary (Dots vs 豆包 员工化 contrast) + weekly digest preview (09-20 pause detail) recorded as reference bullets in same section, details unverified.
|-　Skip: Microsoft Agensh juejin preview = 09-30 morning preview-only signal on concepts/agent-team-swarm.md already committed in active-crawl 316a760 (no body, skip on rerun); DeepSeek Harness Desktop pair (t/1245836 + juejin 60388b6f) = already taken same day in active-crawl 316a760 (deepseek.md 09-30 section exists); Anthropic Claude-arrange = 09-29 active-crawl take (anthropic.md 09-30 section exists); Kimi x100 promo (score 20); DevDay reaction posts without new specs (Dots 不用白不用、Codex自动化Vibe白盯、AI公司的组织形态); side-project promos (chat-ui/CLI/SSH工具/模型监控MCP/日历组件/手机求助); V2EX 脑洞+软件开发 2nd thread; juejin daily-checkin spam; date-mismatched wechat re-crawls.
|-　Wiki: entities/openai.md updated (frontmatter updated 2026-09-17 -> 2026-09-30, new dated section at EOF after the 09-30 preview section). Note: working tree also carries sibling-session uncommitted enrichments (active-crawl 316a760 take bodies on anthropic.md / agent-team-swarm.md, plus ~20 other pages) - left in the tree for their own sessions to commit; this commit is openai.md only. Same-day active-crawl (316a760) and trending-topics (3c3a825) commits have no subject overlap with this take.
|

|## [2026-10-01] trending-topics | 日次トレンディングレポート（新規ページなし・新規YAML提案なし）
|-分析期間 2026-09-28→10-01、2ソース以上言及 19件。ソース別報告: v2ex 87 / juejin 87 / wechat 59 / 36kr 0 / zhihu 0。
|-新規Wikiページ推徵: なし。全19トレンディングトピクに既存ページ（ai-agent/claude/openai/gpt/mcp/vibe-coding/deepseek/anthropic/rag/cursor/gemini-google/doubao/kimi-moonshot/tencent-hunyuan/llama-meta/function-calling/qwen/china-local-deployment/fine-tuning）。
|-クロール候補: なし。source_count>=3の15件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/china-ai-agent-ecosystem/mcp-china/vibe-coding-china/cursor-china-adoption）または間接カバー（Function Calling=concepts/function-calling、ローカルデプロイ=china-local-deployment、RAG=concepts/rag、微調=fine-tuning）。全球エンティティ（Claude/Anthropic/OpenAI/GPT/Cursor/Gemini/Llama）は意図的未登録。
|-文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|-36kr=0 AND zhihu=0 のペアゼロは 09-23/09-26/09-29 に続き再び確認。T2パイプラインは watch item として引き続きチェック。
|$
|
|## [2026-10-01] newsletter-triage | ChinAI digest (no-op)
|
|- run_id 20261001T070036Z: checkpoint ok:true / candidate_count=0 / candidates=空[].　新規候補なし　(case-a empty-candidate no-op).
|- Preflight ok:false was a parse-only failure; ## Response intact with the LLM's no-op verdict (no 5xx). [SKIP] record appended to cron output file.
|- inbox/newsletters/ wiki/raw/articles/ に今日の新規ファイルなし（git status は sibling セッションの既存 working-tree 変更のみ、触れていない）。Wiki 編集なし、コミットなし。
|-　スキル更新: wiki-entity-upgrade に /tmp アプデン後の hex-dump ベリフィケーションゲートを追加（今回「スキル」が「スキピル」に乱入したものを tail が見逃した教練）。check-skill-inventory にも cron パッチ記録規約を記述。
|
|
|## [2026-10-01] crawl-triage | case-(b) manual triage (checkpoint 20261001T090157Z)
|
|-　LLM-triage failed: RuntimeError Context length exceeded (37,615 tokens) at output 2026-10-01_09-10-10 (6c9d8a21f0b4). Case-(b) - no decisions exist; manual inbox triage by this agent. Checkpoint 20261001T090157Z intact: 60 candidates -> 8 unique after hash dedup (aafeba3f flood x53 unchanged, daily-collapse baseline holding). triage_latest.json stale.
|-　Fresh-day scan: 45 inbox files dated 2026-10-01 (juejin+v2ex); 1 durable take total.
|-　Take: V2EX t/1245947 「Gemini 4 Argon 已宣布」(score 19) - Gemini 4 Argon announcement claims: US-gov + trusted-tester early access only; AAI Index 53 (between GPT 6.1 Sol and GPT 6 Astra), Text Arena #1 (>Opus 4.6), WebDev Arena #8; launch API $2/$10 per M tokens (official price 2x), initial cohort = paid API + Ultra, Pro excluded. Recorded as dated section 「続報（2026-10-01）」 on entities/gemini-google.md, single-source unverified. Juejin preview-only caution piece (f6d4b8b3, score 0) attached as reference bullet.
|-　Skip: DeepSeek Harness Desktop trio (c43eb108 re-crawl + ec310824 08-13 tutorial re-crawl + 27801ae3 plugin list) = saturation-recollection of 09-30 take already on deepseek.md; GPT credits threads (02c8df05 / bd5cadf5 / 1652f8e3) = reaction noise on already-recorded DevDay comp; GPT downgrade post (358d09c3) = reseller channel-status promo, not durable; 01x01 promo/ads (代充 8a47845b, 不降智倍率 13ea5bdf, 送码 a66756f8, Zooproxy 51808b79); side-project showcases (台风网站 4db371af, 表情厨房 85d98672, Vidily b1262e2f, muse-ai Turnstile ee27b947); 暂无内容 v2ex (6bbdb523); interview/personal-story posts (携程 dfd4890c, 阿里一面 586e4548); explainer re-crawls (3653f445, 0b9780ef, 5fe48c64, 014ece8c, 3155c7a0, SkillOpt 0464c1b7 = SkillOpt chain preview-only, no body); Kimi local-deploy satire (5c8e3320, same archetype as prior skip).
|-　Wiki: entities/gemini-google.md と entities/openai.md を更新。run 1 は gemini-google.md に「続報（2026-10-01）」節を追記（注入位置は「開発歴史」節内、朝の commit 1189dec でコミット済。run 2 で openai.md を追加（この行の staging 表記は不正確だったため当 run で修正）。Working tree には sibling-session の uncommitted 変更が 25+ページにのぼっているが触らない。Same-day trending-topics (7d5e678) および newsletter-triage (9a25c73) とは対象が重複しない。
|
|
|
|## [2026-10-01] crawl-triage(2) | case-(b) manual triage (checkpoint 20261001T210130Z)
|
|-　LLM-triage failed again: RuntimeError Context length exceeded (37,812 tokens) at output 2026-10-01_21-10-48 (6c9d8a21f0b4). Case-(b) - no decisions exist; manual inbox triage by this agent. latest.json re-read at report time: run_id rolled to 20261001T210130Z (wave rollover during session), candidate set IDENTICAL to morning run (60 -> 8 unique, aafeba3f flood x53). Dedup baseline: morning commit 1189dec (Gemini 4 Argon take).
|-　Fresh-day rescan: ~60 inbox files dated 2026-10-01; 1 durable take + 1 reference, the rest re-covered by the morning triage or new skips.
|-　Take: juejin 0c8a6a8b 「半年翻倍！OpenAI再融300亿，估値冲到1.4万亿」(日付 10-01, score 0, preview-only) - bridge round before IPO, pre-money ~USD 1.4T (vs 852B in March, +60%), ARR USD 40B claimed. Durable business datum (funding round + valuation + ARR). Recorded as dated section on entities/openai.md, marked single-source unverified. Note: page body's April-era Anthropic comparison (OpenAI 853B vs Anthropic 1T) left untouched; 1.4T implies re-reversal but that is inference, flagged only in the new section.
|-　Reference: v2ex 94203273 「Gemini 4 出来了，吊打其他的公司啊」(score 22, body-backed) - corroborates the morning take's existence claim and adds one new detail (Argon used internally to free hundreds of TB of datacenter memory without new hardware, quantum researchers as early users). Attached as a follow-up bullet under the existing 続報（2026-10-01）section on entities/gemini-google.md; verification status unchanged (both threads single-chain, unofficial repost).
|-　Skip: Gemini 4 reaction noise 958be00e/94203273-hype-framing (covered by morning take); DeepSeek Harness trio c43eb108/ec310824/27801ae3 + 550f44c3 desktop-version praise (saturation-recollection of 09-30 deepseek.md take, re-crawl); Opus 5.5 video thread 31aee923 (score 2, body = opus6.video site promo, not durable); GPT downgrade实况 358d09c3 (reseller promo, logged by morning run); promo/ads 8a47845b/13ea5bdf/a66756f8/307182e1; side-project showcases (Layerive 0f9ac7a5, AIME 546e458c, Herduck 0e7106fd, 4db371af); job/personal posts (bd76920e, e875df10, 667ea903, 4a1878ae); account-ban threads (64e8eb62, 76d8fdcb) = generic anxiety, no new product fact; Fable-5 joke post 014fd4b5; Muse registration trio (ee27b947, 8dc02b68, c0a502c3) = registration workarounds, no durable fact; 73407895 AI-removal question thread; aad1b3d4/dd e4ae21-style interview/explainer re-crawls; all wechat-media files = sogou re-crawls with old frontmatter dates (e.g. 5be22590 dated 2026-03-26, aafeba3f flood unchanged).
|-　Wiki: entities/openai.md updated (new dated section before 「開発歴史」, frontmatter updated 09-30 -> 10-01); entities/gemini-google.md reference bullet appended. Two-step narrow commit (pages, then index+log). Same-day morning crawl-triage (1189dec/b8ac04d), newsletter-triage (9a25c73) and trending-topics (7d5e678) already covered their subjects - no overlap with this run's take.

|## [2026-10-02] trending-topics | 日次トレンディングレポート（新規ページなし・新規YAML提案なし）
|- 分析期間 09-29→10-02（3日間）。v2ex 88 / juejin 83 / wechat 58 / 36kr 0 / zhihu 0。2ソース以上トレンディング 22件。
|-新規ページ推奨：なし（全22件にentities/conceptsページ存在：AI安全=ai-safety-subconscious、RLHF/対齐=rlhf-alignment、MiniMax=minimax、微調=fine-tuning、ローカルデプロイ=china-local-deployment、ChatGLM=glm-zhipu）。
|-クロール候補：なし。source_count>=3の19件はすべて slug直接登録（deepseek/kimi/doubao/tencent-hunyuan/china-ai-agent-ecosystem/china-local-deployment/mcp-china/vibe-coding-china/cursor-china-adoption/chatglm）または間接カバー（AI安全・RLHF=安全对齐/伦理安全指引 hints、RAG=dify hints、微調=サイドストリーム、MiniMax=価格比較hints）。全球エンティティ（Claude/Anthropic/OpenAI/GPT/Cursor/Gemini/Llama）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|-ウォッチ: 36kr=0・zhihu=0は 09-23/09-26に続き3回目。数カ日定期再発となっておりT2パイプラインともに後追いで観察。

|## [2026-10-02] newsletter-triage | case-a empty-collection no-op
|- run_id 20261002T070043Z: checkpoint ok=true, candidates=0 (394-byte checkpoint, same fingerprint as 10-01 empty day).
|- Pre-run reported ok=false 「failed to parse JSON response」 but ## Response held an intact ```json block with decisions:[] — case (a) parse-only failure, no triage data lost.
|- take/reference/skip decisions: 0/0/0. No new digest/raw files in inbox/newsletters/ or wiki/raw/articles/ since the 10-01 batch (4 untracked files are Sep-25-era crawl leftovers, not this run's collection).
|- Wiki edits: none. Standalone 0-candidate day requires neither a collect commit nor [SILENT] suppression because this log entry is the record.
|## [2026-10-02] crawl-triage | case-(b) manual triage | run 20261002T210135Z (latest.json) | LLM stage: Context length exceeded 37,067 tokens
|-
|- Checkpoint 8 candidates = 100% saturation-recollection (aafeba3f x53 flood + Anthropic 7-company / pi IDE / Mollick / Agent OS recap / OpenAI quota-halving, all recorded on 10-02 morning run; a64e059e OpenAI body-arrived version = same 9/29 chain, verification status governs).
|- Fresh-day inbox scan: 77 new files under juejin(35)/v2ex(42)/wechat-media, 08:48 wave, no same-hash re-collection. T1/T2 volume items (Claude Code Mods ecosystem ccmods.dev / OpenAI Pro quota-halving / SkillOpt / Superpowers 4th recrawl) all covered by morning commits - saturation skips.
|- take 1: juejin f03aec9f 'qwen token plan reset-cycle change' complaint (dated 9/30, score 3) -> new dated subsection on wiki/entities/qwen.md, single-source unverified, parallel to the OpenAI 9/29 billing arc. Source file committed alongside the page.
|- reference 0, skip ~76: promo/saturation/preview-only explainer split - 10+ Claude Code vs pi IDE opinion posts (pi take exists 10-02 morning), Agent Skills explainer series (agent-skills.md 10-02 morning), Context Mode / OpenClaw hardening / Harness / MiniMax MASA recrawls, Claude Code account-ban promo threads, WeChat sogou dailies (2019/2021/2023/2026-08 backdates), tutorial explainers.
|- Dedup baseline: morning commit c985f209 (crawl-triage 33-file take/reference) + 44b3400 / 8205596 / 9a9f85b (claude-code Mods ecosystem, updated 10-02). Same-day morning newsletter-triage (Tech Taiwan) targets do not overlap.
|- 36kr/zhihu zero-volume: N/A here (trending-report pipeline), noted separately in today's trending log entry (3rd occurrence 09-23/09-26/10-02).
|- No new wiki pages. Page-only commit: c0a57bc (qwen.md + inbox source file). This index.md/log.md commit is the second of the two-step narrow-staging pattern.

|## [2026-10-03] trending-topics | 日次トレンディングレポート（新規ページなし・新規YAML提案なし）
|- 分析期間 09-30→10-03（3日間）。v2ex 86 / juejin 80 / wechat 59 / 36kr 0 / zhihu 0。2ソース以上トレンディング 23件。
|- 新規ページ推奨：なし（全23件にentities/conceptsページ存在：AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、MCP=mcp、Anthropic=anthropic、Gemini=gemini-google、Vibe Coding=vibe-coding、Cursor=cursor、MiniMax=minimax、豆包=doubao-bytedance、Function Calling=function-calling、Kimi=kimi-moonshot、ChatGLM=glm-zhipu、Llama=llama-meta、RAG=rag、混元=tencent-hunyuan、AI安全=ai-safety-subconscious、RLHF/対斉=rlhf-alignment、Qwen=qwen、オープンソースモデル=china-open-source-ai、多模态=multimodal）。
|- クロール候補：なし。source_count>=3の18件はすべて slug直接登録（deepseek/kimi/doubao/tencent-hunyuan/chatglm/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem）または間接カバー（AI Agent=china-ai-agent-ecosystem hints、AI安全=安全対斉/伦理安全指引 hints、RLHF/対斉=安全対斉 hints、MCP=mcp-china/mcp-chinese-tools、多模态=doubao hints）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama/MiniMax）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据わり置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- ウォッチ: 36kr=0・zhihu=0は 09-23/09-26/10-02に続き4回目。数カ日定期再発。
|- 新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。

|## [2026-10-03] newsletter-triage | case-(a) recoverable parse-fail | collect-only | run 20261003T070010Z
|-
|- Pre-run ok=false "failed to parse JSON response" = case (a) parse-only failure: output tail held an intact fenced ```json block with 6 well-formed decisions (take 0 / reference 1 / skip 5). No triage data lost.
|- Single logical article: Tech Taiwan (陈良榕) 2026-10-02 Chroma ATE (致茂電子) CEO 曾一士 exclusive interview, 6 candidates = 5 Substack redirect-URL variants + profile page (same message_id, multi-URL dedup archetype). Representative body 7edcbeea = 3005B preview-only, full text not scraped.
|- reference 1 (Chroma/致茂 wiki 未カバー・単一ソース・プレビューのみのため take適用見送り)、skip 5 (URL dup + profile 139 chars). Zero wiki edits: this run ingests nothing new.
|- Collect-only commit: digest 7043c9ff + 6 raw files (7edcbeea / f0c4ceb3 / 1b719919 / a562aa1e / a486a9b0 / 0674ce3b) committed as "inbox: newsletter collect 2026-10-03". Working-tree Sep-24/25-era leftovers NOT staged (not this run's collection).

|## [2026-10-04] trending-topics | 日次レポート（新規ページなし・新規YAML提案なし）
|-
|- 分析期間 10-01→10-04（3日間）。v2ex 83 / juejin 77 / wechat 62 / 36kr 0 / zhihu 0。2ソース以上トレンディング 22件。
|- 新規ページ推奨：なし（全22件に entities/concepts ページ存在：AI Agent=ai-agent、Claude=claude、GPT=gpt、OpenAI=openai、MCP=mcp、Gemini=gemini-google、DeepSeek=deepseek、Anthropic=anthropic、Cursor=cursor、Vibe Coding=vibe-coding、MiniMax=minimax、RAG=rag、Kimi=kimi-moonshot、豆包=doubao-bytedance、Function Calling=function-calling、Llama=llama-meta、ChatGLM=glm-zhipu、多模态=multimodal、混元=tencent-hunyuan、AI安全=ai-safety-subconscious、Qwen=qwen、RLHF/対齐=rlhf-alignment）。
|- クロール候補：なし。source_count>=3の17件はすべて slug直接登録（deepseek/qwen/chatglm/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem）または間接カバー（AI Agent=china-ai-agent-ecosystem hints、MCP=mcp-china/mcp-chinese-tools、多模态=deepseek/chatglm/doubao hints）。全球エンティティ（Claude/GPT/OpenAI/Anthropic/Gemini/Cursor/Llama/MiniMax）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- ウォッチ: 36kr=0・zhihu=0は 09-23/09-26/10-02に続き5回目。数カ日定期再発。
|- 新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。
|
|## [2026-10-04] newsletter-triage | case-(a) empty-candidate no-op (run 20261004T070011Z)
|
|-　Pre-run 「case-(a)」回復：「parsed-fail」とも `## Response` の ```json``` ブロックは完全で、`decisions: []` を正しく回取。
|-　Checkpoint：`_checkpoint.ok=true`、run_id 20261004T070011Z、`candidate_count=0`（正常な空キュー、収集モレではない）。
|-　Maildir（new/cur）とも空、`wiki/raw/articles/` と `inbox/newsletters/` に今日以降の新規ファイルなし（`find -newermt 2026-10-04` 空）。最新ダイジェストは 10-02 着の Tech Taiwan Chroma ATE（10-03 コミット 7a56de3/73adafb 済み）。
|-　Wiki編集なし：take 0件、「inbox: newsletter collect」コミットもステージ対象なし。今日の trending-topics コミット 8a4db55 とは対象が重複しない（こっちはニュースレター系、あっちはクロール系）。
|-　作業ツリー：no-op 1件、commit 1。
|## [2026-10-05] trending-topics | 日次トレンディングレポート（新規ページなし・新規YAML提案なし）
|-
|- 分析期間 10-02→10-05（3日間）。v2ex 81 / juejin 81 / wechat 58 / 36kr 0 / zhihu 0。2ソース以上トレンディング 21件。
|- 新規ページ推奨：なし（全21件に entities/concepts ページ存在：AI Agent=ai-agent、Claude=claude、GPT=gpt、OpenAI=openai、MCP=mcp（mcp-china 等）、RAG=rag、Anthropic=anthropic、DeepSeek=deepseek、Gemini=gemini-google、Qwen=qwen、Vibe Coding=vibe-coding、Cursor=cursor、Function Calling=function-calling、Kimi=kimi-moonshot、Llama=llama-meta、MiniMax=minimax、豆包=doubao-bytedance、混元=tencent-hunyuan、ローカルデプロイ=china-local-deployment、多模ディア=multimodal、文心一言=baidu-ernie）。
|- クロール候補：なし。source_count>=3の17件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem）または間接カバー。全球エンティティ（Claude/OpenAI/Anthropic/Gemini/GPT/Llama/Function Calling）は意図的未登録。
|- 文心一言/Baiduは source_count=2 に後退（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26。今回は3未満のため再提案なし）。
|- ウォッチ: 36kr=0・zhihu=0は 09-23/09-26/10-02に続き4回目。数カ日定期再発。
|- 新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。
|
|## [2026-10-05] newsletter-triage | case-(a) empty-candidate no-op (20261005T070048Z)
|
|-　pre-run は `"ok": false`(「failed to parse JSON response」)だが、output ファイル尾部の `## Response` に有効 JSON が整然残っている case-(a)(パースのみの失敗)と判定。
|-　checkpoint `run_id=20261005T070048Z` は `_checkpoint.ok=true`、`candidate_count=0`、`decisions=[]`。IMAPに新規未処理メッセージなしの空収集。
|-　`wiki/raw/articles/`、`inbox/newsletters/` に今日以降の新規ファイルなし(find -newermt '確認、空)。「inbox: newsletter collect」フォールバックは stage 対象なし。
|-　今日の take 判定なし・Wikiページ編集なし。log.md のみコミット。
|-　インスタンス: 6件目の同形の空チェックポイント no-op(10-01/10-02/10-04 に続く)。
|
|## [2026-10-06] trending-topics | 日次トレンディングレポート（新規ページなし・新規YAML提案なし）
|- 期間 10-03→10-06。内訳: v2ex 80 / juejin 83 / 36kr 0 / zhihu 0 / wechat 59。36kr+zhihu ゼロは 09-23/09-26/10-02 に続き4回目（閾値未達のため継続監視）。
|- 新規ページ推奨：なし（全23件に entities/concepts ページ存在：AI Agent=ai-agent、Claude=claude、OpenAI=openai、MCP=mcp、RAG=rag、GPT=gpt、Anthropic=anthropic、Gemini=gemini-google、Qwen=qwen、DeepSeek=deepseek、Kimi=kimi-moonshot、Vibe Coding=vibe-coding、Cursor=cursor、Function Calling=function-calling、Llama=llama-meta、混元=tencent-hunyuan、豆包=doubao-bytedance、Prompt Engineering=prompt-agent-function-call-skill-mcp、Vector DB=vector-db、ローカルデプロイ=china-local-deployment、多模态=multimodal、文心一言=baidu-ernie、量化=quantization）。
|- クロール候補：なし。source_count>=3の17件はすべて slug直接登録（deepseek/qwen/chatglm/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-local-deployment）または間接カバー（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、多模态=deepseek/chatglm/doubao hints）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。文心一言/Baiduは source_count=2（3未満のため再提案なし。間接カバー済み、再提案履歴 09-07/09-09/09-23/09-26）。
|- 新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。

|## [2026-10-07] trending-report | shelley-trending-topics
|- 収集: v2ex 80 / juejin 87 / 36kr 0 / zhihu 0 / wechat 56（3日間: 10-04→10-07）。36kr=0かつzhihu=0は09-23/09-26/10-02に続き4回目（パイプライン watch 継続、しきい値未達）。
|- 新規ページ推奨：なし（全27件に entities/concepts ページ存在。例外1件：Manus=entities/manus ページ未作成、ただしsource_count=2のため新規ページ提案基準未満。Manus期間限定無料化はhot-topics.yaml china-open-source-ai notesに記録済み）。
|- ホットトピック(4+ソース)17件・クロスソース最高シグナル: AI Agent(112)/Claude(38)/OpenAI(29)/MCP(17)/RAG(16)。
|- クロール候補：なし。source_count>=3の17件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/mcp-chinese-tools/vibe-coding-china/cursor-china-adoption/china-local-deployment）または間接カバー（AI Agent=china-ai-agent-ecosystem hints、MCP=mcp-china系、量化=vram-optimization hints、多模态=deepseek/chatglm/doubao hints、Function Calling=prompt-agent-function-call-skill-mcp系）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。文心一言/Baiduはsource_count=2（3未満のため再提案なし。間接カバー済み、再提案履歴 09-07/09-09/09-23/09-26）。
|## [2026-10-07] newsletter-triage | case-(a) empty-candidate no-op (20261007T070032Z)
|
|-　pre-run は `"ok": false`(failed to parse JSON response)だが、output ファイル尾部の `## Response` に有効 JSON が整然残っている case-(a)（パースのみの失敗）と判定。
|-　checkpoint `run_id=20261007T070032Z` は `_checkpoint.ok=true`、`candidate_count=0`、`decisions=[]`。新規配信なしの空収集（6-7日周期の配信リズム、前回は 10-05 ChinAI #376）。
|-　`wiki/raw/articles/`、`inbox/newsletters/` に今日以降の新規ファイルなし（find -newermt 確認、空）。inbox: newsletter collect フォールバックは stage 対象なし。
|-　今日の take 判定なし・Wikiページ編集なし。log.md のみコミット。
|-　インスタンス: 7件目の同形の空チェックポイント no-op（09-17/09-20/09-21/10-01/10-02/10-04/10-05 に続く）。
|
|
|-　スキル更新(今ジョブ): wiki-entity-upgrade の同形空チェックポイント no-op 件数を 5→7 に更新（10-05/10-07 インスタンス追記、commit 51d20bc）。
|-　収集フォールバック条件: find -newermt 2026-10-07 は空だが、mtime 2026-10-06 07:00-07:01 の未追跡ファイルが残存（ChinAI #376 digest a7401901 + raw 10件、Substack redirect/app-link の多URL重複含み）。前回 10-06 のジョブは自身の trending log み commit し collect は未実施。今チェックポイント（10-07）は後継の空収集だが、06 の未処理コレクションを stage し、take 判定は次回 triage に保留（case-b 例外と同じく今チェックポイントでは判定を作らない）。→ commit c012033 で18件 stage 済み。
|## [2026-10-08] trending-topics | 日次トレンディングレポート（新規ページなし・新規YAML提案なし）
|-　収集: v2ex 81 / juejin 87 / 36kr 0 / zhihu 0 / wechat 57（3日間: 10-05→10-08）。36kr=0かつzhihu=0は09-23/09-26/10-02/10-07に続き5回目（パイプライン watch 継続、しきい値未達）。
|-　新規ページ推奨：なし（全25件に entities/concepts ページ存在。例外1件：Manus=entities/manus ページ未作成、ただしsource_count=3だがjuejin単一ソースのため低シグナル。Manus期間限定無料化はhot-topics.yaml china-open-source-ai notesに記録済み、再調整は保留）。
|-　ホットトピック(4+ソース)18件・クロスソース最高シグナル: AI Agent(107)/Claude(47)/OpenAI(24)/RAG(13)/Gemini(12)/DeepSeek(10)/MCP(10)。
|-　クロール候補：なし。source_count>=3の19件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption）または間接カバー（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、多模态=deepseek/chatglm/doubao hints、Function Calling=prompt-agent-function-call-skill-mcp系、量化=vram-optimization hints、微調=fine-tuning系、対斉=rlhf-alignment、規制=china-ai-regulation、Manus=china-open-source-ai notes）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。
|-　新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。
|## [2026-10-08] newsletter-triage | case-(a) empty-candidate no-op (20261008T070040Z)
|
|-　pre-run は `"ok": false`(failed to parse JSON response)だが、output ファイル尾部の `## Response` に有効 JSON が整然残っている case-(a)（パースのみの失敗）と判定。
|-　checkpoint `run_id=20261008T070040Z` は `_checkpoint.ok=true`、`candidates=[]`、`decisions=[]`。新規配信なしの空収集（直近の配信は 10-05 ChinAI #376、10-07 の catch-up collect commit c012033 で既に取り込み済み）。
|-　`wiki/raw/articles/`、`inbox/newsletters/` に今日以降の新規ファイルなし（find -newermt 確認、空）。未追跡の前日収集もなし（10-06 分は 10-07 の c012033 で stage 済み）。inbox: newsletter collect フォールバックは stage 対象なし。
|-　今日の take 判定なし・Wikiページ編集なし。log.md のみコミット。
|-　インスタンス: 8件目の同形の空チェックポイント no-op（09-17/09-20/09-21/10-01/10-02/10-04/10-05/10-07 に続く）。
|-　スキル更新(今ジョブ): wiki-entity-upgrade の同形空チェックポイント no-op 件数を 7→8 に更新（10-08 インスタンス追記、commit 11a42fe）。また、前セッション来の未コミット SKILL.md 追記（codepoint-tuple 検証 + carry-over 規約）を独自コミット（a303e35、carry-over 規約遵守）。
|## [2026-10-09] newsletter-triage | case-(a) empty-candidate no-op (20261009T070025Z)
|
|-　pre-run は `"ok": false`(failed to parse JSON response)だが、output ファイル尾部の `## Response` に有効 JSON が整然残っている case-(a)（パースのみの失敗）と判定。
|-　checkpoint `run_id=20261009T070025Z` は `_checkpoint.ok=true`、`candidates=[]`、`decisions=[]`。新規配信なしの空収集（直近の配信は ChinAI #376、10-07 の catch-up collect commit c012033 で既に取り込み済み）。
|-　`wiki/raw/articles/`、`inbox/newsletters/` に今日以降の新規ファイルなし（find -newermt 確認、空）。未追跡の前日以降の収集もなし（git status 確認、空）。inbox: newsletter collect ポールバックは stage 対象なし。
|-　今日の take 判定なし・Wikiページ編集なし。log.md のみコミット。
|-　インスタンス: 9件目の同形の空チェックポイント no-op（09-17/09-20/09-21/10-01/10-02/10-04/10-05/10-07/10-08 に続く）。

|## [2026-10-10] trending-topics | （新規ページなし・新規YAML提案なし）
|-　収集: v2ex 84 / juejin 86 / 36kr 0 / zhihu 0 / wechat 57（3日間: 10-07→10-10）。36kr=0かつzhihu=0は09-23/09-26/10-02/10-07に続き6回目（パイプライン watch 継続、しきい値未達）。
|-　新規ページ推奨：なし（全23件に entities/concepts ページ存在。例外1件：Manus=entities/manus ページ未登録、ただし source_count=2で juejin単一ソースのため≥3 ゲート未満の低シグナル。Manus無料化は hot-topics.yaml china-open-source-ai notesに記録済み、保留）。
|-　ホットトピック(4+ソース)19件・クロスソース最高シグナル: AI Agent(109)/Claude(47)/OpenAI(21)/DeepSeek(14)/RAG(14)/Gemini(12)/MCP(12)/Vibe Coding(11)。
|-　クロール候補：なし。source_count>=3の19件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/openclaw）または間接カバー（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、多模态=deepseek/chatglm/doubao hints、Function Calling=prompt-agent-function-call-skill-mcp系、量化=vram-optimization hints、AI安全=ai-safety-subconscious、RLHF/対齐=rlhf-alignment）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。
|-　新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。

|## [2026-10-10] newsletter-triage | Tech Taiwan (陳良榕) 2026-10-09号
|-　ケース: case-(a) パースのみ失敗。パーサーは `failed to parse JSON response` を報告したが、output ファイル末尾の `## Response` にまだある ```json ブロック（run_id 20261010T070009Z、decisions 6件）が整形する形で、これを作業キューとして掲載。
|-　内容: 6候補のいずれも同一記事（AblePrint印能のCoWoS反り問題解決・時価総額2オクードル超え）のURL違い重複 5件 + ニュースレターヘッダー 1件。取得本文は予告パートのみ 1,556字、本編は会員限定未受領。
|-　判定: take 0 / reference 1 / skip 5。referenceは代表URL 1件のみ（残り 4件は重複、1件はヘッダー）。予告シグナルとして concepts/semiconductor-packaging.md（2026-09-19 TSMC白埔 CoWoSグレード take）の係譜に関連するが、恒久事実に欠けるため wiki ページ編集なし。本編受領時に take 昇格待機。
|-　コミット: 今日収集分（digest 1 + raw 6）を `inbox: newsletter collect 2026-10-10` としてコミット。
|## [2026-10-11] trending-topics | 〈新規ページ推奨なし・新規YAML提案なし〉
|　収集: v2ex 84 / juejin 83 / 36kr 0 / zhihu 0 / wechat 63（3日間: 10-08→10-11）。36kr=0かつzhihu=0は09-23/09-26/10-02/10-07に続き7回目（パイプライン watch 継続、しきい値未達）。
|　新規ページ推奨なし（全25件 entities/concepts ページ存在。例外1件：Manus=entities/manus ページ未登録、ただし source_count=2 で juejin単一ソースのため≥3 ゲート未満の低シグナル。Manus無料化は hot-topics.yaml china-open-source-ai notesに記録済み）。
|　ホットトピック(4+ソース)19件・クロスソース最高シグナル: AI Agent(113)/Claude(42)/OpenAI(23)/DeepSeek(18)/MCP(14)/Vibe Coding(14)/RAG(13)/Cursor(11)。OpenClaw(4/wechat)は slug 直接登録済み。
|　クロール候補：なし。source_count>=3の19件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/openclaw/china-local-deployment）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、多模态=deepseek/chatglm/doubao hints、Function Calling=prompt-agent-function-call-skill-mcp係、量化=vram-optimization hints、AI安全=ai-safety-subconscious、RLHF/対齐=rlhf-alignment）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|　新規ページなし・新規YAML提案なし。log.mdのみコミット（トレンディングレポートはページ編集なし）。
|## [2026-10-11] newsletter-triage | ニュースレテーーなし（空キュー・no-op）
|-　ケース: case-(a) ハースのみ失敗。ハーサーは `failed to parse JSON response` を報告したが、output ファイル末尾の `## Response` に ```json ブロッ¯（run_id 20261011T070019Z、decisions 0件）が整形して存在。
|-　内容: チェッ¯ポイントは整形（ok=true、candidate_count=0）。inbox/newsletters、wiki/raw/articles、Maildirにどれも新規なし。前日のAblePrint（イン能）CoWoS予告は10-10にreference済み。
|-　判定: take 0 / reference 0 / skip 0。wikiページ編集なし、collect対象もなし（エビデンスケースチェッ¯: find -newermt 10-11 でマッÏ0件、Maildirは空、git statusの残存は別セッ·ョンとなるtrendingワークツリーとして統合待ち）。
|## [2026-10-12] trending-topics | shelley-trending-topics.timer
|- 期間: 10-09〜10-12（3日間）。内訳: v2ex 82 / juejin 82 / wechat 58 / 36kr 0 / zhihu 0。
|- 36kr+zhihu ゼロVolumeは 09-23/09-26/10-02 に続き4回目（still watch item、複数週連続まで据え置き）。
|- 新規ページ推奨: なし（全22件に entities/concepts ページ存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini=gemini-google、Vibe Coding=vibe-coding、Cursor=cursor、MCP=mcp、Qwen=qwen、RAG=rag、混元=tencent-hunyuan、Kimi=kimi-moonshot、Llama=llama-meta、Anthropic=anthropic、OpenClaw=openclaw、RLHF/对齐=rlhf-alignment、AI安全=ai-safety-subconscious、Function Calling=function-calling、多模态=multimodal、豆包=doubao-bytedance、MiniMax=minimax）。
|- クロール候補: なし。source_count>=3の17件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/openclaw/china-ai-agent-ecosystem）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RLHF/对齐=censorship-bypass 安全对齐 hints、AI安全=伦理安全指引 hints、多模态=deepseek/chatglm hints、Function Calling=prompt-agent-function-call-skill-mcp系）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定: 新規ページなし・新規YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-10-12] newsletter-triage | ニュースレターなし（空キュー・no-op）
|-　ケース: case-(a) パースのみ失敗。パーサーは `failed to parse JSON response` を報告したが、output ファイル末尾の `## Response` に ```json ブロック（run_id 20261012T070039Z、decisions 0件）が整形して存在。
|-　内容: チェックポイントは整形（ok=true、candidate_count=0）。直近のダイジェストは 10-09 Tech Taiwan（AblePrint印能 CoWoS）で、既に 10-10 triage（commit 286ffd9）で reference 完了。
|-　判定: take 0 / reference 0 / skip 0。wikiページ編集なし、collect対象もなし（エビデンスケースチェック: find -newermt 10-12 でマッチ0件、git statusの未追跡はなし、残存は別セッションのtrendingワークツリー変更としてそのまま）
|## [2026-10-13] trending-topics | shelley-trending-topics.timer
|- 期間: 10-10〜10-13（3日間）。内訳: v2ex 81 / juejin 83 / wechat 54 / 36kr 0 / zhihu 0。
|- 36kr+zhihu ゼロVolumeは 09-23/09-26/10-02に続き5回目（still watch item、複数週連続まで据え置）。
|- 新規ページ推奨: なし（全22件に entities/concepts ページ存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini=gemini-google、Vibe Coding=vibe-coding、Cursor=cursor、MCP=mcp、Qwen=qwen、RAG=rag、混元=tencent-hunyuan、Kimi=kimi-moonshot、Llama=llama-meta、Anthropic=anthropic、OpenClaw=openclaw、RLHF/对齐=rlhf-alignment、AI安全=ai-safety-subconscious、Function Calling=function-calling、多模态=multimodal、豆包=doubao-bytedance、ローカルデプロイ=china-local-deployment）。
|- クロール候補: なし。source_count>=3の18件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/openclaw/china-ai-agent-ecosystem/china-local-deployment）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RLHF/对齐=censorship-bypass 安全对齐 hints、AI安全=伦理指引 hints、多模态=deepseek/chatglm hints、Function Calling=prompt-agent-function-call-skill-mcp係）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定: 新規ページなし・新規YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-10-14] newsletter-triage | ニュースレターなし（空キュー・no-op＋追いこみ collect）
|-　ケース: case-(a) パースのみ失敗。パーサーは `failed to parse JSON response` を報告したが、output ファイル末尾の `## Response` に ```json ブロック（run_id 20261014T070032Z、decisions 0件）が整形して存在。
|-　内容: チェックポイントは整形（ok=true、candidate_count=0）。今日の収集ウィンドウで新規なし。
|-　追いこみ collect: 10-13 ウェーブの未追跡収集ファイル11件（ChinAI #377 digest f624cec6 + raw 10件）を確認。直近の collect コミットは 10-10（AblePrint）で、10-12/10-13 ランは log のみ。親コミット未カバーを git log で確認し、`inbox: newsletter collect 2026-10-14`（追いこみ含み）として stage。take 判定なし、wiki ページ編集はなし（次のランへリレー。#377 は従来と同じ multi-URL Substack 重複を含む）。
|-　判定: take 0 / reference 0 / skip 0。wikiページ編集なし、collect コミット（追いこみ）1件。
|## [2026-10-15] newsletter-triage | ニュースレターなし（空キュー・no-op）
|-　ケース: case-(a) パースのみ失敗。パーサーは `failed to parse JSON response` を報告したが、output ファイル末尾の `## Response` に ```json ブロック（run_id 20261015T070018Z、decisions 0件）が整形して存在。
|-　内容: チェックポイントは整形（ok=true、candidate_count=0）。今日の収集ウィンドウで新規なし（find -newermt 10-15 でマッチ 0件、inbox/newslettersとwiki/raw/articlesに未追跡なし、追いこみ collect 必要なし）。
|-　判定: take 0 / reference 0 / skip 0。wikiページ編集なし、collect対象もなし。10-12/10-14と同様の空キューノーオペストリー（第12回）。
## [2026-10-16] trending-topics | shelley-trending-topics.timer
|- 期間: 10-13〜10-16（3日間）。内訳: v2ex 83 / juejin 83 / wechat 51 / 36kr 0 / zhihu 0。
|- 36kr+zhihu ゼロVolumeは 09-23/09-26/10-02/10-13に続き6回目（still watch item、複数週連続まで据え置）。
|- 新規ページ推奨: なし（全22件に entities/concepts ページ存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini=gemini-google、Vibe Coding=vibe-coding、Cursor=cursor、MCP=mcp、Qwen=qwen、RAG=rag、混元=tencent-hunyuan、Kimi=kimi-moonshot、Llama=llama-meta、Anthropic=anthropic、OpenClaw=openclaw、ChatGLM/智谱=glm-zhipu、微调=fine-tuning、量化=quantization、Function Calling=function-calling、多模态=multimodal、豆包=doubao-bytedance）。
|- クロール候補: なし。source_count>=3の16件はすべて slug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/openclaw/china-ai-agent-ecosystem）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、多模态=deepseek/chatglm hints、Function Calling=prompt-agent-function-call-skill-mcp係、微调=vram-optimization 系hints）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定: 新規ページなし・新規YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-10-16] newsletter-triage | ニュースレターなし（空キュー・no-op）
|-　判定: case-(a) モデル側の失敗。プレランスクリプトは `failed to parse JSON response` を報告したが、output ファイル末尾に正常な checkpoint（run_id 20261016T070003Z、ok=true、candidate_count=0）が残っており、上流側は `Context length exceeded (46,035 tokens)` で失敗したことを確認。
|-　内容: チェックポイントは空（candidates=[]）。今日の収集はなく、`find -newermt 10-15` で新規ファイル 0件、inbox/newsletters と wiki/raw/articles に未追跡残りもなく、追いこみ collect も不要。
|-　判定: take 0 / reference 0 / skip 0。wiki ページ編集なし。10-12 以降の空キュー no-op 連続（第13回）。
|-　スキル更新: なし（今ランでは context-length 失敗の新たな型だが、既存の case-(a)/(b) 判定規程で処理可能であった）。
## [2026-10-18] trending-topics | shelley-trending-topics.timer
|- 期間: 10-16の間10-18（3日）。
|- 内訳: v2ex 85 / juejin 86 / 36kr 0 / zhihu 0 / wechat 48。
|- 36kr+zhihu ゼロ Volumeは 09-23/09-26/10-02/10-13続きに8目（still watch item、据え置）。
|- 新規ページスイ: なし（全件19件 entities/concepts ページ存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini=gemini-google、Vibe Coding=vibe-coding、Cursor=cursor、MCP=mcp、RAG=rag、混元=tencent-hunyuan、Kimi=kimi-moonshot、Anthropic=anthropic、微调=fine-tuning、Function Calling=function-calling、多模态=multimodal、RLHF/对齐=rlhf-alignment、安全=ai-safety-subconscious）。
|- クローリング候補: なし。 source_count>=3に14件はすべて slug直接登録（deepseek/kimi/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem） まため間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、多模态=deepseek/chatglm hints、Function Calling=prompt-agent-function-call-skill-mcp係、微调=vram-optimization 系hints、RLHF/对齐=censorship-bypass 安全对齐 hints、安全=TC260 伦理指引 hints、規制=china-ai-regulation slug系）。 全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor）意図未登録。 文心一言/Baidu今回もトレンディング未登録（間接カバー済み、要判断据え置、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定: 新規ページなし、新規 YAML再提案なし（steady state）。 log.mdのみコミット。
|## [2026-10-18] newsletter-triage | ネニュースレーター空キュー no-op + 追いのし collect
|-　判定: case-(a) 空キュー。プリスクリプトは parse 失敗を報告したが、output ファイル末尾の checkpoint（run_id 20261018T070044Z、ok=true、candidate_count=0）は正常で、LLM 段も decisions:[] を正常生成していた（第14回目の空キュー isomorphic インスタンス）。
|-　内容: 今日新規のネニュースレーター収集はなし。取得判定 take 0 / reference 0 / skip 0。wiki ページ編集なし。
|-　追いのし collect: 10-16 ウェーブの ChinAI digest（461cdca2）+ raw 6件（multi-URL Substack dupes 含む）が未追跡で残っていたため、本ランで inbox: newsletter collect として catch-up コミット。
|-　スキル更新: なし。
## [2026-10-19] trending-topics | shelley-trending-topics.timer
|- 期間: 10-16〜10-19(3日)。
|- 内訳: v2ex 84 / juejin 87 / 36kr 0 / zhihu 0 / wechat 52。
|- 36kr+zhihu ゼロVolumeは 09-23/09-26/10-02/10-13/10-16/10-18続き9目（still watch item、据え置）。
|- 新規ページ推奨: なし（全件22件に entities/concepts ページ存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini=gemini-google、Vibe Coding=vibe-coding、MCP=mcp、Cursor=cursor、Kimi=kimi-moonshot、RAG=rag、混元=tencent-hunyuan、AI安全=ai-safety-subconscious、微調=fine-tuning、Function Calling=function-calling、OpenClaw=openclaw、RLHF/対齐=rlhf-alignment、オープンソースモデル=china-open-source-ai、多模态=multimodal、規制=china-ai-regulation、豆包=doubao-bytedance）。
|- クローリング候補: なし。source_count>=3の13件はすべて slug直接登録または間接カバー済み。全球エンティティ(Claude/OpenAI/GPT/Anthropic/Gemini/Cursor)は意図未登録。文心一言/Baiduは今回もトレンディング未登録。
|- 判定: 新規ページなし、新規 YAMLなし（steady state）。log.mdのみコミット。
|## [2026-10-19] newsletter-triage | ニュースレーターなし（空キュー・no-op）
|- 判定: case-(a) 空キュー。プリスクリプトは parse 失敗（ok:false）を報告したが、output ファイル末尾の `## Response` に正常 JSON（decisions=[]、run_id 20261019T070038Z、ok=true、candidate_count=0）が整然しており、LLM 段は成功していた（第15回目の空キュー isomorphic インスタンス）。
|- 内容: 今日の新規ニュースレーター収集は 0 件、対象メール 0 件。取得判定 take 0 / reference 0 / skip 0。wiki ページ編集なし。
|- 新規ファイル確認: inbox/newsletters、wiki/raw/articles に 2026-10-18 以降の新規/未追跡ファイルなし（find -newermt、git status とも空）。追いこみ collect は不要（10-17 収集分はすでに 87732d8 でコミット済み）。
|- スキル更新: なし。

## [2026-10-20] trending-topics | shelley-trending-topics.timer
|- 期間：10-17〜10-20（3日）
|- 内訳: v2ex 84 / juejin 86 / 36kr 0 / zhihu 0 / wechat 51。
|- 36kr+zhihu ゼロボリュームは 09-23/09-26/10-02/10-13/10-16/10-18に続き10回目（watch item、据え置き）。
|- 新規ページ推奨：なし（全件23件に entities/concepts ページ存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini/Google=gemini-google、Vibe Coding=vibe-coding、MCP=mcp、Cursor=cursor、RAG=rag、Kimi/Moonshot=kimi-moonshot、Anthropic=anthropic、混元/Tencent=tencent-hunyuan、Function Calling=function-calling、多模态=multimodal、微調/Fine-tuning=fine-tuning、AI安全=ai-safety-subconscious、Llama/Meta=llama-meta、豆包/ByteDance=doubao-bytedance、Qwen/通义千问=qwen、RLHF/対齐=rlhf-alignment、オープンソースモデル=china-open-source-ai、量化/Quantization=quantization）。
|- クローリング候補: なし。source_count>=3の19件はすべてslug直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-local-deployment/china-open-source-ai）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、多模态=deepseek/chatglm hints、Function Calling=prompt-agent-function-call-skill-mcp係、微調=vram-optimization 系 hints、RLHF/対齐=censorship-bypass 安全対齐 hints、AI安全=TC260 伦理指引 hints、量化=vram-optimization hints）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み・要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定: 新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|## [2026-10-21] trending-topics | shelley-trending-topics.timer
|- 期間：10-18〜10-21（3日）。
|- 内訳: v2ex 83 / juejin 83 / 36kr 0 / zhihu 0 / wechat 50。
|- 36kr+zhihu ゼロボリューム 09-23/09-26/10-02/10-13/10-16/10-18に続き11回目（監視アイテム、据え置き）。
|- 新規ペイジ推奨：なし（全件26件ペイジが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, Hunyuan/Tencent=tencent-hunyuan, Function Calling=function-calling, multimodal=multimodal, Fine-tuning=fine-tuning, AI safety=ai-safety-subconscious, Llama/Meta=llama-meta, Doubao/ByteDance=doubao-bytedance, Qwen=qwen, RLHF=rlhf-alignment, OSS model=china-open-source-ai, Quantization=quantization）。
|- クローリング候補：なし。source_count>=3の19件すべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-local-deployment/china-open-source-ai）、間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, multimodal=deepseek/chatglm hints, Function Calling=prompt-agent-function-call-skill-mcp, Fine-tuning=vram-optimization hints, RLHF/alignment=censorship-bypass hints, AI safety=TC260 hints, Quantization=vram-optimization hints）。全球エンティティ（Claude/OpenAI/GPT/Anthropic/Gemini/Cursor/Llama）に意図的未登録。文心一言/Baidu 今回もトレンディング未登録（間接カバー済み、要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定：新規ペイジなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-10-21] newsletter-triage | ChinAI (case-a empty-queue no-op + catch-up collect)
|
|- ケース: case-(a) パースのみの失敗（pre-run ok=false、「failed to parse JSON response」）。チェックポイントは整然（ok=true, run_id 20261021T070035Z, candidates=0）、outputファイル尾部の ## Response に正しい decisions:[] JSONを確認し、これを作業ファイルとして扱う（10-19前例と同型）。zero-mail日。
|- コレクションキャッチアップ: ChinAI #378（2026-10-19取得、digest 61a8ef4f + raw 7件、前日ジョブがログのみコミットしたことで未追跡状態で残置）を inbox: newsletter collect でキャッチアップコミット。全て本日コレクションではないが未コミットの取得物として 10-14/10-18 前例規則に従う。
|- 技術ノート: techtaiwan raw（0674ce3b）のfetched_at更新のみの変更は未処理のまま（こちらの対象外）。ChinAI #378の次回トリアージへ委ねる。
|- 判定: take 0 / reference 0 / skip 0（チェックポイント空）。wikiページへの変更なし。
|
|## [2026-10-22] trending-topics | shelley-trending-topics.timer
|- 期間：10-19〜10-22（3日）。
|- 内訳: v2ex 80 / juejin 79 / 36kr 0 / zhihu 0 / wechat 46。
|- 36kr+zhihu ゼロボリューム 09-23/09-26/10-02/10-13/10-16/10-18に続き12回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし（全25件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 混元/Tencent=tencent-hunyuan, Qwen=qwen, Llama/Meta=llama-meta, 豆包/ByteDance=doubao-bytedance, AI安全=ai-safety-subconscious, ChatGLM/智谱=glm-zhipu, Function Calling=function-calling, MiniMax=minimax, RLHF/対齐=rlhf-alignment, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, 量化=quantization）。
|- クローリング候補：なし（source_count>=3の15件すべて直接登録（deepseek/qwen/chatglm/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, 多模态=deepseek/chatglm hints）、全球エンティティ（Claude/OpenAI/GPT/Gemini/Llama）は意図的未登録、文心一言/Baidu今回もトレンディング未登録（間接カバー済み、要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。 log.mdログのみコミット。
|## [2026-10-22] newsletter-triage | ニュースレターなし（空キュー・no-op）
|- ケース: case-(a) パースのみの失敗（pre-run ok=false、「failed to parse JSON response」）。チェックポイントは整然（ok=true, run_id 20261022T070042Z, candidates=0）、outputファイル尾部の ## Response に正しい decisions:[] JSONを確認し、これを作業ファイルとして抱える（10-21前例と同型）。zero-mail日。
|- コレクション: 今日コレクションは0件（inbox/newsletters・wiki/raw/articlesに今日取得ファイルなし）。最近の未解決コレクションはなし（ChinAI #378は10-21にcatch-upコミット済み）。collectコミットなし。
|- 技術ノート: techtaiwan raw（0674ce3b）のfetched_at更新のみの変更は未処理のまま（こちらの対象外、10-21と同様）。
|- 判定: take 0 / reference 0 / skip 0（チェックポイント空）。wikiページへの変更なし。
|
|## [2026-10-23] trending-topics | shelley-trending-topics.timer
|- 期間：10-20〜10-23（3日）。
|- 内訳: v2ex 80 / juejin 78 / 36kr 0 / zhihu 0 / wechat 47。
|- 36kr+zhihu ゼロボリューム 09-23/09-26/10-02/10-13/10-16/10-18に続き13回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし（全18件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, 混元/Tencent=tencent-hunyuan, Qwen=qwen, 豆包/ByteDance=doubao-bytedance, AI安全=ai-safety-subconscious, ChatGLM/智谱=glm-zhipu, Function Calling=function-calling, MiniMax=minimax, RLHF/対齐=rlhf-alignment, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, 量化=quantization）。
|- クローリング候補：なし（source_count>=3はすべて直接登録（deepseek/qwen/chatglm/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, 多模态=deepseek/chatglm hints）、全球エンティティ（Claude/OpenAI/GPT/Gemini/Llama）は意図的未登録、文心一言/Baidu今回もトレンディング未登録（間接カバー済み、要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定：新規ページなし、新規 YAML候補なし（steady state）。 log.mdログのみコミット。
|## [2026-10-23] newsletter-triage | ニュースレターなし（空キュー・no-op）
|-　ケース: case-(a) パースのみの失敗（pre-run ok=false、「failed to parse JSON response」）。チェックポイントは整然（ok=true, run_id 20261023T070000Z, candidates=0）、outputファイル尾部の ## Response に正しい decisions:[] JSONを確認（10-22前例と同型）。zero-mail日。
|-　コレクション: 今日コレクションは0件（inbox/newsletters・wiki/raw/articlesに今日取得ファイルなし）。最近の未解決コレクションはなし（ChinAI #378は10-21にcatch-upコミット済み）。collectコミットなし。
|-　技術ノート: techtaiwan raw（0674ce3b）のfetched_at更新のみの変更は未処理のまま（こちらの対象外、10-21/10-22と同じ）。
|-　判定: take 0 / reference 0 / skip 0（チェックポイント空）。wikiページへの変更なし。
|
|## [2026-10-24] trending-topics | shelley-trending-topics.timer
|- 期間：10-21〜10-24（3日）。
|- 内訳: v2ex 82 / juejin 79 / 36kr 0 / zhihu 0 / wechat 47。
|- 36kr+zhihu ゼロボリューム 09-23/09-26/10-02/10-13/10-16/10-18 / 10-19/10-20/10-21/10-22/10-23に続き14回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全18件ページが存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini/Google=gemini-google、Vibe Coding=vibe-coding、MCP=mcp、Cursor=cursor、RAG=rag、Kimi/Moonshot=kimi-moonshot、Anthropic=anthropic、MiniMax=minimax、混元/Tencent=tencent-hunyuan、Qwen=qwen、豆包/ByteDance=doubao-bytedance、微調=fine-tuning、量化=quantization。
|- クローリング候補：なし（source_count>=3の16件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、Anthropic=claude系、微調=vram-optimization 系 hints、量化=vram-optimization hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意図的未登録。文心一言/Baiduは今回もトレンディング未登録（間接カバー済み、要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。


|
|## [2026-10-24] newsletter-triage | shelley-newsletter-triage.timer
|-　ケース: case-(b) upstream LLM failure. pre-run ok=false ("failed to parse JSON response"), ## Response is empty, ## Error holds HTTP 503 (Local LLM server is busy). チェックポイントは整然 (ok=true, run_id 20261024T070035Z, candidates=12)。トリアージLLMの応答なし、回収できない。
|-　コレクション: Tech Taiwan (Liang-rong Chen)「Nvidia Turns to Samsung to Shake Up the AI Substrate Market」 digest f2253083 + raw 12件。すべて未追跡。
|-　dedup: 12 candidates = 実質 5 unique articles (main 13782B の multi-URL Substack dupes 6件、TSMC決算/サブストレート補足 1713B の dupes 3件、AblePrint、CEOインタビュー、Black Swan interview highlight)。multi-URL digest dedup 手順通り。
|-　判定: ジョブコントロールにより case-(b)で自前の take 判定はしない。wikiページへの変更なし、チェックポイントの take 判定なし。本日は collect-only コミット (inbox: newsletter collect)のみ。
|-　次ジョブへ: 未トリアージの 5 unique 件は次回の正規トリアージに回す(エヌビディア・サムスン・ユニマクロンのサブストレート構造変革が主題)。
|-　技術ノート: techtaiwan raw (0674ce3b)の fetched_at 更新のみの変更は本コミットに含める(今日のコレクションの一部)。

|
## [2026-10-25] trending-topics | shelley-trending-topics.timer
|期間：10-22〜10-25（3日）。
|内訳: v2ex 83 / juejin 82 / 36kr 0 / zhihu 0 / wechat 47。
|- 36kr+zhihu ゼロボリュームは 09-23/09-26/10-02/10-13/10-16/10-18 / 10-19/10-20/10-21/10-22/10-23/10-24に続き15回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全23件ページが存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini/Google=gemini-google、Vibe Coding=vibe-coding、MCP=mcp、Cursor=cursor、RAG=rag、Kimi/Moonshot=kimi-moonshot、Anthropic=anthropic、MiniMax=minimax、混元/Tencent=tencent-hunyuan、Qwen=qwen、豆包/ByteDance=doubao-bytedance、ChatGLM/智谱=glm-zhipu、Llama/Meta=llama-meta、ローカルデプロイ=china-local-deployment、Function Calling=function-calling、オープンソースモデル=china-open-source-ai、微調=fine-tuning、量化=quantization。
|- クローリング候補：なし（source_count>=3の19件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、Anthropic=claude系、微調=vram-optimization 系 hints、量化=vram-optimization hints）。今日初回登録（chatglm、ローカルデプロイ=china-local-deployment、Function Calling=function-calling、オープンソースモデル=china-open-source-ai hints、Llama/Meta=llama-metaは全球エンティティとして意図的未登録を維持）。
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|
|## [2026-10-25] newsletter-triage | empty-queue no-op (run_id 20261025T070048Z)
|- ケース：プリランスクリプトは `ok: false`（JSONパース失敗）を報告したが、アウトプットファイル尾部の `## Response` に有効な JSON が整然として残っており、case-(a) パースのみの失敗と判定。
|- チェックポイント：run_id 20261025T070048Z、candidate_count=0、decisions=[]（ダイジェストなしのゼロボリューム・デイ、カンデートなしの正しい empty-queue ノーオペレーション）。
|- 収集状況：今日分の新規ダイジェストなし（最近は 10-24 の Tech Taiwan Nvidia/Samsung 関連、すでにコミット済み）、`inbox/newsletters/` と `wiki/raw/articles/` に未追跡の残り物なし（`git status` クリーン、`find -newermt 2026-10-25` 空）。
|- 判定：take 0件、wiki変更なし、コミットは log.md のみ。

|## [2026-10-26] trending-topics | shelley-trending-topics.timer
|期間：10-22〜10-25（3日）。
|内訳: v2ex 83 / juejin 82 / 36kr 0 / zhihu 0 / wechat 47。
|- 36kr+zhihu ゼロボリューム 09-23/09-26/10-02/10-13/10-16/10-18 / 10-19/10-20/10-21/10-22/10-23/10-24/10-25に続き16回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全24件ページが存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini/Google=gemini-google、Vibe Coding=vibe-coding、MCP=mcp、Cursor=cursor、RAG=rag、Kimi/Moonshot=kimi-moonshot、Anthropic=anthropic、MiniMax=minimax、混元/Tencent=tencent-hunyuan、Qwen=qwen、豆包/ByteDance=doubao-bytedance、ChatGLM/智谱=glm-zhipu、Llama/Meta=llama-meta、ローカルデプロイ=china-local-deployment、Function Calling=function-calling、オープンソースモデル=china-open-source-ai、多模态=multimodal、AI安全=ai-safety-subconscious、RLHF/対齐=rlhf-alignment、Vector DB=vector-db。
|- クローリング候補：なし（source_count>=3の20件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、Anthropic=claude系、量化=vram-optimization hints、AI安全=china-ai-regulation系 hints、RLHF/対齐=china-ai-regulation hints、多模态=deepseek/chatglm マルチモーダル hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax/Llama/Meta）意図的未登録を維持。文心一言/Baidu今回もAIトレンディング未登録（間接カバー済み、要判定据え置き、再提案履歴 09-07/09-09/09-23/09-26）。今日はfine-tuning概念がAIトレンディングから外れた。
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-10-26] newsletter-triage | shelley-newsletter-triage.timer
|- run_id 20261026T070010Z、case-(a) ゼロキュー no-op。ニュースレター収集は空（収集ファイルは394バイトのボイラープレート、新規ダイジェスト未着信、最新 2026-10-23 ダイジェストはすでにコミット）。
|- カンデデート0件、take/reference/skip なし。ノーオペレーション判定。
|- 未追跡ストレーなし（git status で inbox/newsletters、wiki/raw/articles に 新規ファイルなしを確認）。コミットは log.md のみ。

|
|## [2026-10-27] trending-topics | shelley-trending-topics.timer
|期間：10-24〜10-27。内訳: v2ex 79件 / juejin 83件 / 36kr 0件 / zhihu 0件 / wechat 45件。
| - 36kr+zhihu ゼロボリューム 09-23/09-26/10-02/10-13/10-16/10-18 / 10-19/10-20/10-21/10-22/10-23/10-24/10-25/10-26に続き17回目（監視アイテム、据え置き）。
| - 新規ページ推奨：なし。全27件ページが存在: AI Agent=ai-agent、Claude=claude、OpenAI=openai、GPT=gpt、DeepSeek=deepseek、Gemini/Google=gemini-google、Vibe Coding=vibe-coding、MCP=mcp、Cursor=cursor、RAG=rag、Kimi/Moonshot=kimi-moonshot、Anthropic=anthropic、MiniMax=minimax、混元/Tencent=tencent-hunyuan、Qwen=qwen、豆包/ByteDance=doubao-bytedance、ChatGLM/智谱=glm-zhipu、Llama/Meta=llama-meta、ローカルデプロイ=china-local-deployment、Function Calling=function-calling、オープンソースモデル=china-open-source-ai、多模态=multimodal、AI安全=ai-safety-subconscious、RLHF/対齐=rlhf-alignment、Vector DB=vector-db。
| - クローリング候補：なし（source_count>=3の22件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints、RAG=dify hints、Anthropic=claude系、量化=vram-optimization hints、AI安全=china-ai-regulation系 hints、RLHF/対齐=china-ai-regulation hints、多模态=deepseek/chatglm マルチモーダル hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax/Llama/Meta）は意図的未登録を維持。
| - 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-10-27] newsletter-triage | shelley-newsletter-triage.timer
|
|\- run_id 20261027T070014Z, case-(a) ノーオペレーション (zero-queue no-op). ニュースレターカンデデート is the 394-byte ボイラープレート, 新規ダイジェスト未着信（最新 2026-10-23 ダイジェストはすでにコミット済み，10-26 runで記録済み）.
|
|\- カンデデート 0, no take/reference/skip. ノーオペレーション. No untracked strays (git status clean for inbox/newsletters, wiki/raw/articles). Commit is log.md only.
|

|
||## [2026-10-28] trending-topics | shelley-trending-topics.timer
||期間：10-25〜10-28
||内訳: v2ex 82件 / juejin 81件 / 36kr 0件 / zhihu 0件 / wechat 45件
||- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27に続き18回目（監視アイテム、据え置き）。
||- 新規ページ推奨：なし。全24件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, MiniMax=minimax, HunYuan/Tencent=tencent-hunyuan, Qwen=qwen, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Llama/Meta=llama-meta, local-deploy=china-local-deployment, Function Calling=function-calling, OSS-model=china-open-source-ai, multimodal=multimodal, AI-safety=ai-safety-subconscious, RLHF=rlhf-alignment, Vector DB=vector-db。
||- クローリング候補：なし（source_count>=3の20件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, multimodal=deepseek/chatglm hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax/Llama/Meta）は意図的未登録を維持。
||- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-10-28] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261028T070012Z, case-(a) ノーオペレーション (空キュー no-op, 22nd isomorphic instance).
|- ニュースレターカンデデート is ボイラープレート, 新規ダイジェスト未着信 (latest digest 2026-10-23 すでにコミット済み).
|- カンデデート 0, take/reference/skip 0. git status clean for inbox/newsletters and wiki/raw/articles (no strays). log.md only commit.
|

|
|## [2026-10-29] trending-topics | shelley-trending-topics.timer
||期間：10-26〜10-29
||内訳: v2ex 82件 / juejin 80件 / 36kr 0件 / zhihu 0件 / wechat 45件
||- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27に続き19回目（監視アイテム、据え置き）。
||- 新規ページ推奨：なし。全24件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, MiniMax=minimax, HunYuan/Tencent=tencent-hunyuan, Qwen=qwen, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Llama/Meta=llama-meta, local-deploy=china-local-deployment, Function Calling=function-calling, OSS-model=china-open-source-ai, multimodal=multimodal, AI-safety=ai-safety-subconscious, RLHF=rlhf-alignment, Vector DB=vector-db。
||- クローリング候補：なし（source_count>=3の17件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, multimodal=deepseek/chatglm hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax/Llama/Meta）は意図的未登録を維持。
||- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## # [2026-10-29] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261029T070059Z, case-(a) ノーオペレーション (空キュー no-op, 24th isomorphic instance). pre-run script はok:false のparse failure だが ## Response のJSON は整然で生存。
|- ニュースレターカンデデート は394-byte ボイラープレートで確認、新規ダイジェスト未着信 (latest digest 2026-10-23 すでにコミット済み。)
|- カンデデート 0, take/reference/skip なし、 git status 全件 clean for inbox/newsletters / wiki/raw/articles で滞留なし。 log.md のみ commit。
|

|
|## [2026-10-30] trending-topics | shelley-trending-topics.timer
|期間：10-27〜10-30
|内訳: v2ex 81件 / juejin 79件 / 36kr 0件 / zhihu 0件 / wechat 45件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29に続き20回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全20件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, MiniMax=minimax, HunYuan/Tencent=tencent-hunyuan, Qwen=qwen, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Llama/Meta=llama-meta, local-deploy=china-local-deployment, Function Calling=function-calling, OSS-model=china-open-source-ai, multimodal=multimodal, AI-safety=ai-safety-subconscious, RLHF=rlhf-alignment。
|- クローリング候補：なし（source_count>=3の14件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, multimodal=deepseek/chatglm hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax/Llama/Meta）は意図的未登録を維持。
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-10-30] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261030T070006Z, case-(a) ノーオペレーション (カンデイト ノーオペレーション, 25th isomorphic instance). pre-run script is ok:false parse failure but ## Response JSON is intact and salvageable.
|- ニュースレターカンデイト wa 394-byte ボイラープレート変種 de kakunin, 新規ダイジェスト未着信 (latest digest 2026-10-23 すでにコミット済み。)
|- カンデイト 0, take/reference/skip nashi, git status wa 全件 クリーン (inbox/newsletters / wiki/raw/articles), 滞留 nashi. log.md only commit.
|

|## [2026-10-31] trending-topics | shelley-trending-topics.timer
|期間：10-28〜10-31
|内訳: v2ex 80件 / juejin 78件 / 36kr 0件 / zhihu 0件 / wechat 46件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30に続き21回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全20件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, MiniMax=minimax, HunYuan/Tencent=tencent-hunyuan, Qwen=qwen, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Llama/Meta=llama-meta, local-deploy=china-local-deployment, Function Calling=function-calling, OSS-model=china-open-source-ai, multimodal=multimodal, AI-safety=ai-safety-subconscious, RLHF=rlhf-alignment。
|- クローリング候補：なし（source_count>=3の13件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, 混元=tencent-hunyuan登録済み）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|-判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-10-31] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261031T070055Z, case-(a) ノーオペレーション (カンデイト ノーオペレーション, 26th isomorphic instance). pre-run script is ok:false parse failure but ## Response JSON is intact and salvageable.
|- ニュースレターカンデイト wa 394-byte ボイラープレート変種 de kakunin, 新規ダイジェスト未着信 (latest digest 2026-10-23 すでにコミット済み。)
|- カンデイト 0, take/reference/skip nashi, git status wa 全件 クリーン (inbox/newsletters / wiki/raw/articles), 滞留 nashi. log.md only commit.
|
|## [2026-11-01] trending-topics | shelley-trending-topics.timer
| 期間：10-28〜10-31
| 内訳: v2ex 81件 / juejin 80件 / 36kr 0件 / zhihu 0件 / wechat 47件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31に続き22回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全24件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Qwen=qwen, Vector DB=vector-db, Llama/Meta=llama-meta, 多模态=multimodal, 微調=fine-tuning, 混元/Tencent=tencent-hunyuan, Function Calling=function-calling, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 量化=quantization。
|- クローリング候補：なし（source_count>=3の13件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, 混元=tencent-hunyuan登録済み）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|
|## [2026-11-01] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261101T070037Z, case-(a) ノーオペレーション (27th isomorphic empty-queue no-op). pre-run script is ok:false parse failure but ## Response JSON is intact and salvageable.
|- ニュースレターカンデイト wa 394-byte ボイラープレート変種 de kakunin, 新規ダイジェスト未着信 (latest digest 2026-10-23 すでにコミット済み。)
|- カンデイト 0, take/reference/skip nashi, git status wa 全件 クリーン (inbox/newsletters / wiki/raw/articles), 滞留 nashi. log.md only commit.
|

|
|## [2026-11-02] trending-topics | shelley-trending-topics.timer
|期間：10-30〜11-02
|内訳: v2ex 81件 / juejin 80件 / 36kr 0件 / zhihu 0件 / wechat 47件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01に続き23回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全24件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Qwen=qwen, Vector DB=vector-db, Llama/Meta=llama-meta, 多模态=multimodal, 微調=fine-tuning, 混元/Tencent=tencent-hunyuan, Function Calling=function-calling, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 量化=quantization。
|- クローリング候補：なし（source_count>=3の13件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, 混元=tencent-hunyuan登録済み）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-02] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261102T070035Z, case-(a) ノーオペレーション (28th isomorphic empty-queue no-op). pre-run script is ok:false parse failure but ## Response JSON is intact and salvageable.
|- ニュースレターカンデイト wa 394-byte ボイラープレート 変種 de kakunin, 新規ダイジェスト未着信 (latest digest 2026-10-23 すでにコミット済み。)
|- カンデイト 0, take/reference/skip nashi, git status wa 全件 クリーン (inbox/newsletters / wiki/raw/articles), 滞留 nashi. log.md only commit.
|

|
|## [2026-11-03] trending-topics | shelley-trending-topics.timer
|期間：10-31〜11-03
|内訳: v2ex 83件 / juejin 82件 / 36kr 0件 / zhihu 0件 / wechat 47件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02に続き24回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全24件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, ChatGLM=glm-zhipu, Qwen=qwen, Vector DB=vector-db, Llama/Meta=llama-meta, 多模态=multimodal, 微調=fine-tuning, 混元/Tencent=tencent-hunyuan, Function Calling=function-calling, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 量化=quantization。
|- クローリング候補：なし（source_count>=3の13件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints, AI-safety=china-ai-regulation系 hints, RLHF=china-ai-regulation hints, 混元=tencent-hunyuan登録済み）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-03] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261103T070056Z, case-(a) ノーオペレーション (29th isomorphic empty-queue no-op, 11-02 に続く). pre-run script is ok:false parse failure but ## Response JSON is intact and salvageable.
|- ニュースレターカンデイト wa 394-byte ボイラープレート 変種 de 確認, 新規 digest 未着信 (最近 digest 2026-10-23 コミット済み).
|- カンデイト 0, take/reference/skip なし, git status では 全件 クリーン (inbox/newsletters / wiki/raw/articles), 滞留 なし. ウィキ編集するポイントなし. log.md only commit.
|

|
|## [2026-11-03] crawl-triage | shelley-triage
|
|- run_id 20261103T090141Z, case-(b) manual triage. pre-run script ok:false (parse failure) but ## Response held a fully skip-only decisions array (take 0, all body-less V2EX / saturation recollection) - not honored as queue; manual fresh-day triage instead (job type = crawl-triage, manual takes permitted).
|- checkpoint: 60 raw candidates -> hash dedupe 60->8 (53x aafeba3f saturation recollection of 2017-12 article + 7x body-less V2EX), steady-state fingerprint. Fresh-day inbox scan (11-01..11-03, juejin/v2ex/wechat) judged the durable set.
|- take 1: concepts/longcat.md - LongCat-2.5 section already recorded by the 11-02 trending run (1.6T params / ~48B active sparse MoE, native multimodal for long-horizon agent tasks). This run verified the raw body (Meituan official juejin account, hash b40f612d) and upgraded verification status to official-account-sourced (still no independent confirmation). No new page (concepts/longcat.md), updated date -> 2026-11-03.
|- skip (saturation-recollection): DeepSeek Harness pair - 09-29 official desktop article (already covered on entities/deepseek.md 09-30 section) and 08-13 launch tutorial re-crawl (covered 09-16 section); Superpowers uninstall pair (hash af80a16b, 6th+ recrawl, covered on concepts/agent-skills.md); Kimi K3 local-deploy satire (K3 local-deploy three-ten-million joke, old-date absurd framing).
|- skip (preview-only / low durability): Claude Code 6-setting cost measurement (Opus 0.69 -> Haiku 0.02 USD, preview only, no body), Alibaba Cloud AgentCore interview + AI-search new engine + ADA product launches (thin previews, single official post each), tool-surface explainer series additions, promo/showcase posts, tutorial explainers of covered themes.
|- inbox commit path not exercised: today-dated inbox files are re-collections of previously processed content (same content hashes across dates); no new unique source material to stage to wiki/raw/articles/.
|- wiki index no structural change (no new page). log.md + longcat.md only; narrow staging.

|## [2026-11-04] trending-topics | shelley-trending-topics.timer
|
|期間：11-01〜11-04
|内訳: v2ex 82件 / juejin 81件 / 36kr 0件 / zhihu 0件 / wechat 47件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03に続き25回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全23件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, Vector DB=vector-db, Llama/Meta=llama-meta, 多模态=multimodal, Function Calling=function-calling, 量化=quantization。
|- クローリング候補：なし（source_count>=3の13件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-04] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261104T070031Z, case-(a) ノーオペレーション (30th isomorphic empty-queue no-op, 11-03 に続く). pre-run script is ok:false parse failure but ## Response JSON is intact and salvageable.
|- ニュースレターカンデイト wa 394-byte ボイラープレート 変種 de 確認, 新規 digest 未着信 (最近 digest 2026-10-23 コミット済み).
|- カンデイト 0, take/reference/skip なし, git status では 全件 クリーン (inbox/newsletters / wiki/raw/articles), 滞留 なし. ウィキ編集するポイントなし. log.md only commit.
|
|
|-注記: run_id 20261104T070031Z [SKIP] レコード de, ひらがな 「みちびき」 を「みちびい」 (U+3044 終結) de 出力 した。全て 有効 なひらがな のため CN-denylist と CJK インベントリ はクリーン、発見 は flow read のみ。修正 1 ラウンド (probe: per-char hex + unicodedata.name -> chr()-tuple good 形 で extracted-string replace, assert count==1)。パトン: みちびき = U+307F U+3061 U+3073 U+304D.
|
|## [2026-11-05] trending-topics | shelley-trending-topics.timer
|
|期間：11-02〜11-05
|内訳: v2ex 85件 / juejin 81件 / 36kr 0件 / zhihu 0件 / wechat 48件
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04に続き26回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全22件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, Vector DB=vector-db, Llama/Meta=llama-meta, 多模态=multimodal, Function Calling=function-calling, 量化=quantization。
|- クローリング候補：なし（source_count>=3の13件はすべて直接登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-06] trending-topics | shelley-trending-topics.timer
|
|期間：11-03〜11-06
|内訳: v2ex 81件 / juejin 81件 / 36kr 0件 / zhihu 0件 / wechat 50件。
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05に継き27回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全22件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, Llama/Meta=llama-meta, 多模态=multimodal, 量化=quantization, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, オープンソースモデル=china-open-source-ai, ChatGLM/智谱=glm-zhipu。
|- クローリング候補：なし（source_count>=3の15件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, quantization=vram-optimization hints）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/Llama/Meta）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-07] trending-topics | shelley-trending-topics.timer
|
|期間：11-04〜11-07
|内訳: v2ex 82件 / juejin 78件 / 36kr 0件 / zhihu 0件 / wechat 49件。
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06に続き28回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全21件ページが存在: AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, オープンソースモデル=china-open-source-ai, 規制/コンプライアンス=china-ai-regulation, 量化=quantization。
|- クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, 量化=vram-optimization hints, 規制=china-ai-regulation, AI安全/対齐=各コンセプトページ）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-08] trending-topics | shelley-trending-topics.timer
|
|期間：11-05〜11-08
|内訳: v2ex 80件 / juejin 79件 / 36kr 0件 / zhihu 0件 / wechat 49件。
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06に続き29回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全19件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling。Function Callingはsource_count 2件だがページ存在。
|- クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, 量化=vram-optimization hints, 規制=china-ai-regulation, AI安全/対齐=各コンセプトページ）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|## [2026-11-09] trending-topics | shelley-trending-topics.timer
|
|期間：11-06〜11-09
|内訳: v2ex 82件 / juejin 76件 / 36kr 0件 / zhihu 0件 / wechat 46件。
|- 36kr+zhihu ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08に続き30回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全18件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment。
|- クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系, AI安全/対齐=各コンセプトページ）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）意图的未登録を維持。
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|## [2026-11-10] trending-topics | shelley-trending-topics.timer
|
|期間：11-07〜11-10
|内訳: v2ex 83件 / juejin 81件 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09に続き31回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全20件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling。
|- クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-10] newsletter-triage | no-op (empty queue) + catch-up collect
|
|　run_id 20261110T070035Zのプリランスクリプトが `ok:false`（parse-only）だったが、output ファイル末尾の `## Response` に有効な空 queue JSON（decisions=[]、candidate_count=0、チェックポイント ok=true）が整形で残っていたため case-(a) と判定。今日分の新規ダイジェストなし、take/reference 決定なしのノーオペレーション。
|
|　catch-up collect：`git status` で 2026-11-06 着の Tech Taiwan「Is 30% of TSMC's Advanced Chip Capacity in the U.S. Enough? Former Chairman Mark Liu Weighs In」ダイジェスト 70feb9df + raw 6件（同一記事の multi-URL Substack 重複、fetched_at 2026-11-07）が未追跡。直近の collect commit（33d3c1e）は 11-05 号 MediaTek EMIB-T（e0c71776）のみで 11-06 号を欠いている。`inbox: newsletter collect 2026-11-10` としてキャッチアップコミット。取りこみ判定は次回の運営者 triage に委ねる（今回のランではいかなる wiki ページも未編集）。
|
|　その他：Maildir は空、trending-topics 今日分（2eac622）はすでにコミット済み。[SKIP] レコードを cron output ファイルに追記。
|## [2026-11-11] trending-topics | shelley-trending-topics.timer
|
|期間：11-08〜11-11
|内訳: v2ex 86件 / juejin 81件 / 36kr 0件 / zhihu 0件 / wechat 46件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10に続き32回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全23件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling、Fine-tuning=fine-tuning、Llama/Meta=llama-meta。
|- クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
## [2026-11-12] trending-topics | shelley-trending-topics.timer
|
|期間：11-09〜11-12
|内訳: v2ex 86件 / juejin 86件 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11に続き33回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全24件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling、Fine-tuning=fine-tuning、Llama/Meta=llama-meta、Vector DB=vector-db。
|- クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ）。全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

## [2026-11-13] trending-topics | shelley-trending-topics.timer
|
|期間：11-09〜11-13
|内訳: v2ex 87件 /juejin 84件 /36kr 0件 /zhihu 0件 /wechat 46件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12に続き34回目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全25件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Fine-tuning=fine-tuning, Llama/Meta=llama-meta, Vector DB=vector-db。
|- クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-13] newsletter-triage | no-op (empty queue)
|
|- pre-run script is ok:false (parse error), but ## Response holds the valid empty-queue JSON, so case-(a) parse-only recovery. チェックポイント is normal (ok:true), run_id 20261113T070035Z.
|- collect file newsletter_collect_20261113T070035Z.json is the 394-byte ボイラープレート variant, カンデデート 0, 新規 ダイジェスト なし (latest digest = 2026-11-10 issue eba16501, committed). Zero-mail day, ノーオペレーション.
|- catch-up collect: git status shows the 2026-11-11 wave digest eba16501 (Jensen Huang suspected-spy) + 6 raw (same-article multi-URL Substack duplicates) still untracked. The 11-11/11-12 runs committed trending-topics log only and did not run the コレクト commit. Commit as `inbox: newsletter collect 2026-11-13` and leave 取り込み decisions to the next 運営者 トリアージ (this run edits zero wiki pages).
|- トリアージ result: decisions [], take 0 / reference 0 / skip 0. 一時 ウィキページ 未取得 全て非.
|

|

|## [2026-11-14] trending-topics | shelley-trending-topics.timer
|
|期間：11-11〜11-14
|内訳: v2ex 86件 / juejin 80件 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13に続き35目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全25件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, 多模态=multimodal, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Fine-tuning=fine-tuning, Llama/Meta=llama-meta, Vector DB=vector-db。
|クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意図的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|## [2026-11-14] newsletter-ingest | Tech Taiwan (run_id 20261114T070038Z)
|
|- pre-run script ok:false (parse error) but ## Response holds intact decisions JSON = case-(a) parse-only recovery. 7 candidates = 1 article (multi-URL Substack dupes + 2 stubs): take 1 / reference 1 / skip 5.
|- take: entities/nvidia.md (NEW, watch-skeleton). ジェンスン・ファン (黄仁勲) resignation report escalated from the 11-10 suspected-spy chain (digest eba16501, collect da47c48) to an assertive claim on 11-13: CFO interim CEO + board seat surrendered. Single-source, preview-only body (471 chars), marked 単一ソース・未検証 — never assert as fact until mainstream confirmation.
|- reference: open.substack 2739c563 raw kept as secondary evidence copy.
|- CPO / Taiwan supply-chain angle cross-referenced from concepts/semiconductor-packaging.md (連携 note added there).
|- index.md: new entity line under エンティティ (nvidia, between moore-threads and openai).
|
|
|## [2026-11-15] trending-topics | shelley-trending-topics.timer
|
|期間：11-12〜11-15
|内訳: v2ex 86件 / juejin 76件 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14に続き36目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全22件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db。
クローリング候補：なし（source_count>=3の14件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|## [2026-11-15] newsletter-triage | no-op (empty queue)
|
|- pre-run script is ok:false (parse error), but ## Response holds the valid empty-queue JSON, so case-(a) parse-only recovery. チェックポイント is normal (ok:true), run_id 20261115T070038Z.
|- collect file newsletter_collect_20261115T070038Z.json is the 394-byte ボイラープレート variant, カンデデート 0, 新規 ダイジェスト なし (latest digest = 2026-11-13 issue 46a1efd6, committed). Zero-mail day, ノーオペレーション.
|- トリアージ result: コレクト side zero strays (latest untracked working-tree change is a standing fetched_at touch only). decisions [], take 0 / reference 0 / skip 0, ウィキページ 取り込み なし (this run edits zero wiki pages).
|
|## [2026-11-15] crawl-triage | shelley-triage
|
|- run_id 20261115T090206Z, トリアジ case-(a) parse-only. pre-run script ok:false (parse failure) but ## Response held a fully skip-only decisions array (take 0 / reference 0 / skip 60) - honored as queue as-is.
|- チェックポイント: 60 raw candidates -> hash dedupe 60->8 (53x aafeba3f 再収集 of 2017-12 article + 7x 未取得本文 V2EX), steady-state fingerprint unchanged.
|- take 0 / reference 0 - 永続価値 なし, wiki カンデデート writes なし (new 0 / update 0). Same-day morning newsletter-triage (16b87a0) and trending-topics (fd684fd) do not overlap.
|- digest/collect strays 0, ノーオペレーション, log.md only commit. [SKIP] record appended to cron output file 2026-11-15_09-21-18.md.

|
|## [2026-11-16] trending-topics | shelley-trending-topics.timer
|
|期間：11-13〜11-16
|内訳: v2ex 82件 / juejin 76件 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15に続き37目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全22件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db。
クローリング候補：なし（source_count>=3の15件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-17] trending-topics | shelley-trending-topics.timer
|
|期間：11-14〜11-17
|内訳: v2ex 80件 / juejin 77件 / 36kr 0件 / zhihu 0件 / wechat 46件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16に続き38目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全22件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db。
クローリング候補：なし（source_count>=3の14件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-17] トリアジ | no-op (empty queue)
|
|- pre-run script ok:false (parse error), but ## Response holds the valid empty-queue JSON = case-(a) parse-only recovery. チェックポイント is normal (ok:true), run_id 20261117T070039Z.
|- collect file newsletter_collect_20261117T070039Z.json is the 394-byte ボイラープレート variant, カンデデート 0, 新規ダイジェスト なし (latest digest = 2026-11-13 issue 46a1efd6, committed). Zero-mail day, ノーオペレーション.
|- 取り込み side zero strays (find -newermt + git status both empty). decisions [], take 0 / reference 0 / skip 0, コミット is log.md only (this run edits zero wiki pages).
|

|
|## [2026-11-18] trending-topics | shelley-trending-topics.timer
|
|期間：11-15〜11-18
|内訳: v2ex 81件 / juejin 78件 / 36kr 0件 / zhihu 0件 / wechat 46件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17に続き39目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。全22件ページが存在：AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db。
クローリング候補：なし（source_count>=3の15件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-18] トリアジ | no-op (empty queue)
|
|- pre-run script ok:false (parse error), but ## Response holds the valid empty-queue JSON = case-(a) parse-only recovery. checkpoint is normal (ok:true), run_id 20261118T070002Z.
|- collect file newsletter_collect_20261118T070002Z.json is the 394-byte ボイラープレート variant, カンデデート 0, 新規ダイジェスト なし (latest digest = 2026-11-13 issue 46a1efd6, committed). Zero-mail day, ノーオペレーション.
|- ingest side zero strays (find -newermt + git status both empty). decisions [], take 0 / reference 0 / skip 0, commit is log.md only (this run edits zero wiki pages).
|

|
|## [2026-11-19] trending-topics | shelley-trending-topics.timer
|
|期間：11-16〜11-19
|内訳: v2ex 83 / juejin 77 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18に続き40目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-20] trending-topics | shelley-trending-topics.timer
|
|期間：11-17〜11-20
|内訳: v2ex 84 / juejin 78 / 36kr 0件 / zhihu 0件 / wechat 48件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19に続き41目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-11-21] trending-topics | shelley-trending-topics.timer
|
|11-18〜11-21
|内訳: v2ex 84 / juejin 78 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20に続き42目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバー済み（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|## [2026-11-22] trending-topics | shelley-trending-topics.timer
|
|11-19〜11-22
|内訳: v2ex 83 / juejin 78 / 36kr 0件 / zhihu 0件 / wechat 47件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21に続き43目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
クローリング候補：なし（source_count>=3の15件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|## [2026-11-23] trending-topics | shelley-trending-topics.timer
|
||11-20〜11-23
||内訳: v2ex 79 / juejin 79 / 36kr 0件 / zhihu 0件 / wechat 46件。
||- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22に続き44目（監視アイテム、据え置き）。
||- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-11-23] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261123T071750Z (pre-run run_id 20261123T070033Z) - case-(a) ノーオペレーション.
|- pre-run script 新規ダイジェスト なし: newsletter checkpoint ok=true, candidate 0, トリアジ なし.
|- collect archive ボイラープレート 394 bytes, latest digest 2026-11-13 (46a1efd6, committed da1e432).
|- prior wave 2026-11-20 Tech Taiwan Nvidia-doubling digest e76ef742 + 5 raw sat untracked (11-21/11-22 waves committed log-only) - catch-up collect commit today.
|- wiki ウィキページ なし, トリアジ なし (decisions []) - case-(a) ノーオペレーション.
|
|## [2026-11-24] trending-topics | shelley-trending-topics.timer
|
|11-20〜11-24
|内訳: v2ex 79 / juejin 79 / 36kr 0件 / zhihu 0件 / wechat 48件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23に続き45目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-11-24] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261124T071330Z - case-(a) ノーオペレーション.
|- pre-run script 新規 ダイジェスト なし: チェックポイント ok=true, candidate 0, トリアージ なし.
|- collect archive ボイラープレート 394 bytes, latest digest 2026-11-20 (e76ef742, committed 43b9e0f).
|- ウィキページ なし, ニュースレター カンデデート take なし (decisions []) - case-(a) ノーオペレーション.

|## [2026-11-25] trending-topics | shelley-trending-topics.timer
|
|11-22〜11-25
|内訳: v2ex 80 / juejin 80 / 36kr 0件 / zhihu 0件 / wechat 32件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24に続き46目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, ローカルデプロイ=china-local-deployment, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|
|## [2026-11-26] trending-topics | shelley-trending-topics.timer
|
|11-22〜11-26
|内訳: v2ex 83 / juejin 81 / 36kr 0件 / zhihu 0件 / wechat 17件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25に続き47目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|
|## [2026-11-26] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261126T070047Z - case-(a) ノーオペレーション.
|- pre-run script 新規 ダイジェスト なし: checkpoint ok=true, candidate 0, トリアージ なし.
|- collect archive ボイラープレート 394 バイト, 最新 ダイジェスト 2026-11-24 (16f1d970, catch-up commit 7fb37b0).
|- ウィキページ なし, ニュースレーター カンデデート take なし (decisions []) - case-(a) ノーオペレーション.
|- 保存 collect: 最新 ダイジェスト 2026-11-24 (16f1d970) + raw 5 files (multi-URL dedup) ga mizumi holdup state datta tame, run_id 20261126T070047Z no catch-up commit 7fb37b0 toshite コミット.
|
|## [2026-11-27] trending-topics | shelley-trending-topics.timer
|
|11-22〜11-27
|内訳: v2ex 82 / juejin 82 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26に続き48目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-27] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261127T070025Z - case-(a) ノーオペレーション.
|- pre-run script 新規 ダイジェスト なし: checkpoint ok=true, カンデデート 0, トリアージ なし.
|- collect アーカイブ ボイラープレート 394 バイト, 最新 ダイジェスト 2026-11-24 (16f1d970, commit 7fb37b0).
|- ウィキ page なし, newsletter カンデデート take なし (decisions []) - case-(a) ノーオペレーション.
|- 保存 collect なし: 2026-11-24 digest 16f1d970 + raw 5 files commit すみ, prior-wave strays なし (-newermt + git status verified, steady state).
|

|
|## [2026-11-28] trending-topics | shelley-trending-topics.timer
|
|11-25〜11-28
|内訳: v2ex 81 / juejin 81 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27に続き49目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning。
クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-11-28] crawl-triage | shelley-triage.timer
|
|- run_id 20261128T211957Z - case-(b) 手動 トリアージ.
|- pre-run script ok=false (parse fail) / ## Response = トリアージ 次第 (take 0 / 本文受順 4 / スキップ 2). checkpoint latest.json run_id 20261128T090611Z, カンデデート 60.
|- checkpoint カンデデート: 53 = 2017 article aafeba3f group (再収集重複), v2ex 7 = 旧 スレッド (未取得). カンデデート 60 -> 実質 8 一意 = known teikei 定形崩壊.
|- 新規 トリアージ (shinki take) 4: juejin today-file preview only.
|- 1. juejin d92fd6ff (kleigsm, 11-28) prompt hardening raises injection success rate 0.50 -> 1.00; who/what/after 3-layer defense -> 更新 concepts/llm-security.md (更新 11-28 section).
|- 2. juejin a48150ab (11-28) MiniMax internal frontier model reverse-engineering eval: multi-agent clone of closed binary analysis tool in 2M lines Rust -> 更新 entities/minimax.md (11-28 section).
|- 3. juejin 20d7f3c8 (11-28) Claude desktop Install as app beta (11-24) artifact-as-app -> 更新 entities/anthropic.md (11-28 section).
|- 4. juejin ed195f1a (11-28) 27B FP8 vs AWQ-INT4 702-round A/B on dual-4090 48G: 98.3% vs 97.7%, INT4 prefill 4.9x -> 更新 concepts/quantization.md (11-28 section).
|- skip (main): DSH plugin/tutorial/Off-duty bell (08-13 release saturation recollection), 32 Skills + MCP (page-existing), Cursor->Codex (2026-05 old), super-mario horse-race (test), distillation explainer (page-existing), red-team already take, Qoder/K3 (08-04 old), Pi (07-27 old), 1B LLM cost sim (preview), 2028 Skills (10-13 old), memory sync tool, translation tool (promo), recharge (ad), NVIDIA job.
|

|
|## [2026-11-29] trending-topics | shelley-trending-topics.timer
|
|11-26〜11-29
|内訳: v2ex 80 / juejin 81 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28に続き50目（監視アイテム、据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|[2026-11-30] trending-topics | shelley-trending-topics.timer
|
|11-27〜11-30
内訳: v2ex 78 / juejin 81 / 36kr 0件 / zhihu 0件 / wechat 15件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29に続き51目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|
|## [2026-11-30] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261130T070023Z - case-(a) ノーオペレーション.
|- pre-run script 新規 ダイジェスト なし: checkpoint ok=true, カンデデート 0, トリアージ なし.
|- collect アーカイブ ボイラープレート 394 バイト, 最新 ダイジェスト 2026-11-27 (135d0ace).
|- ウィキ ページ なし, ニュースレター カンデデート take なし (decisions []) - case-(a) ノーオペレーション.
|- 保存 collect: 2026-11-27 ダイジェスト 135d0ace + raw 6 files 保存 すみ (this run inbox: newsletter collect, prior-wave strays catch-up).
|
|## [2026-11-30] crawl-triage | shelley-triage.timer
|
|- pre-run parse failure only (ok=false), ## Response JSON block intact -> case-(a) recover, decisions array honored as work queue.
|- run_id 20261130T090501Z (candidates 60): aafeba3f fingerprint saturation recollection 53 + old v2ex 7, ユニーク 8 (checklist 60->8).
|- decisions take 2 / reference 3 / カンデデート スキップ 45 (saturation recollection + old v2ex, 保存).
|- take: entities/alibaba.md (Lingjun Zhenwu M890 Day0 Xing4.1-Preview, single-source) / concepts/llm-security.md (7-class website AI agent attacks, preview-only).
|- reference only, no page edit: Antigravity ban-risk / T3 Code console / Juju Chaoshi Qingtianzhu (outside candidates array).
|- Wiki: 新規 page 0 / update 2 (entities/alibaba, concepts/llm-security). index.md + log.md only.
|

|
|
|## [2026-12-01] trending-topics | shelley-trending-topics.timer
|
|11-29〜12-01
|内訳: v2ex 79 / juejin 86 / 36kr 0件 / zhihu 0件 / wechat 15件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30に続き52目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning。
|クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
## [2026-12-02] trending-topics | shelley-trending-topics.timer
|
|11-30〜12-02
|内訳: v2ex 81 / juejin 100 / 36kr 0件 / zhihu 0件 / wechat 15件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01に続き53目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
## [2026-12-03] trending-topics | shelley-trending-topics.timer
|
|12-01〜12-03
|内訳: v2ex 83 / juejin 107 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02に続き54目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
クローリング候補：なし（source_count>=3の17件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-03] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261203T070007Z - case-(a) ノーオペレーション.
|- pre-run script parse-only failure (ok=false), ## Response JSON intact -> case-(a) recover, チェック empty queue honored.
|- collect archive ボイラープレート 394 bytes, latest ダイジェスト 2026-11-27 (135d0ace), 新規 ダイジェスト なし.
|- ニュースレター カンデデート take なし (decisions []) - case-(a) ノーオペレーション.
|

|
|## [2026-12-04] trending-topics | shelley-trending-topics.timer
|
|12-02〜12-04
|内訳: v2ex 83 / juejin 109 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03に続き55目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
クローリング候補：なし（source_count>=3の18件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|
|## [2026-12-04] ニュースレター-triage | shelley-ニュースレター-triage.timer
|
|- run_id 20261204T070042Z - case-(a) ノーオペレーション.
|- pre-run script parse-only failure (ok=false), ## Response JSON intact -> case-(a) recover, チェック empty queue honored.
|- collect archive ボイラープレート 394 bytes, latest ダイジェスト 2026-11-27 (135d0ace), 新規 ダイジェスト なし.
|- カンデデート 0, 新規 なし, log.md commit only.
|

|
|## [2026-12-05] trending-topics | shelley-trending-topics.timer
|
|12-03〜12-05
|- 内訳: v2ex 84 / juejin 97 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04に続き56目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-12-06] trending-topics | shelley-trending-topics.timer
|
|12-04〜12-06
|- 内訳: v2ex 86 / juejin 94 / 36kr 0件 / zhihu 0件 / wechat 0件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05に続き57目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-12-06] トリアージ | newsletter (ingest run_id 20261206T071250Z)
|
|- case-(a) parse-only: pre-run script reported ok:false (parse error), but ## Response held the intact empty-queue JSON (checkpoint 20261206T070035Z, ok:true) - recovered as the legitimate empty queue, no decisions to honor.
|- collect side: collect file is the 394-byte ボイラープレート variant, カンデデート 0 (なし) - true zero-mail day.
|- 新規 ダイジェスト: なし (latest digest 2026-12-04 d1cbe841, staged by this run's catch-up collect below).
|- catch-up collect: prior wave's 2026-12-05 collection (Tech Taiwan Ren-Zhengfei/Huawei digest d1cbe841 + 5 multi-URL Substack raws 38ed7774/914b80f7/90b3bc14/f503b41e/06d2a80d) sat untracked - staged as inbox: newsletter collect 2026-12-06. Take decisions deferred to the next authorized triage (decisions=[] means zero wiki edits this run).
|- ノーオペレーション: wiki なし, index.md なし. コレクト なし (未取得本文 / duplicate items なし).
|

|
|## [2026-12-07] trending-topics | shelley-trending-topics.timer
|
||12-04〜12-07
|- 内訳: v2ex 85 / juejin 95 / 36kr 0件 / zhihu 0件 / wechat 15件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06に続き58目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|- クローリング候補：なし（source_count>=3の18件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|## [2026-12-07] crawl-triage | トリアージ failure (case-b), manual triage
|
|LLM triage stage died with 'Response truncated due to output length limit' (pre-run ok:false). Checkpoint 20261206T210229Z intact: 60 candidates -> 8 unique by content hash (53x aafeba3f 2017-12 saturation recollection + 7 stale v2ex, all 1970-01-01 frontmatter = case-(b) daily-collapse fingerprint, run 42+).
|
|Manual トリアージ over fresh-day inbox (juejin/v2ex 2026-12-06~07). Take 2 / Reference 2 / Skip the rest:
|-　Take: V2EX Apache Casbin AI Agent authorization whitepaper (66907f86, 2026-12-06, author-declared community post, full body) -> concepts/on-device-ai-agent-security.md dated section: Zero Trust Authorization for AI Agents -- delegation-chain intersection / external-content read revokes side-effect tools / 3-tier 10-capability model. 単一ソース・未検証 (third-party self-report, not CAICT).
|-　Reference: juejin Agent Harness architecture comparison Pi/OpenCode/Hermes/OpenClaw (41b03a90, Cosolar, 12-04, preview-only) -> concepts/harness-engineering.md dated bullet (series continuation, no new durable facts).
|-　Reference: juejin Strata vs llama.cpp 200K long-context A/B (800ddada, 12-05, preview-only) -> same author as the Qwen4-35B-A3B 8->80 tok/s optimization already recorded in qwen.md 11/19-12/6 section; one dated cross-reference bullet, claims stay 未検証.
|-　Skip (durable 永続価値 absent): Gemini Computer-Use via Antigravity+Cua Driver (6da957f7, preview-only third-party driver workaround, single source), Qwen4-35B-A3B optimization re-collected under 12-07 filename (same hash d6ca3fb5, saturation-recollection of committed qwen.md take), Seed2.1pro test (a31d7491, frontmatter 09-18 = old recrawl), FastAPI tutorial re-collect (d9869960), V2EX promo/regional/vip spam set.
|
|Same-day trending-topics (c452d11) and newsletter no-op (f94c3ac) do not overlap with this run's subjects. 手動 トリアージ split is this agent's own judgment (no LLM decisions existed).

|
|## [2026-12-08] trending-topics | shelley-trending-topics.timer
|
|12-05〜12-08
|- 内訳: v2ex 83 / juejin 93 / 36kr 0件 / zhihu 0件 / wechat 15件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07に続き59目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|- クローリング候補：なし（source_count>=3の19件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-12-08] crawl-triage | トリアージ failure (case-b), manual トリアージ
|
|LLM triage stage died: pre-run ok:false 'failed to parse JSON response' with an empty ## Response (no decisions array) = case-(b). チェックポイント 20261208T090514Z intact: 60 candidates -> 8 unique by content hash (53x aafeba3f 2017-12 saturation 再収集 + 7 stale v2ex dated 2026-04-19/21 and 07-28) = daily-collapse fingerprint (run 44+). 36kr/zhihu/juejin/wechat all 0 in checkpoint.
|
|Manual トリアージ over fresh-day inbox (juejin/v2ex 2026-12-08, + two 12-05/12-07 dated juejin bodies). Take 1 / 参照 3 / rest スキップ:
|- Take: v2ex Claude Verification Portal 'Being Checked' hang (c9f071c1, 12-08, body received) -> entities/anthropic.md dated subsection: 12-month KYC arc's new failure mode = verification-portal stuck in Being Checked state. 単一ソース・未検証.
|- 参照: juejin /rewind checkpoint + two-phase rollback for Coding Agent (b4eb96b6, echoVic, 12-07, preview-only) -> concepts/harness-engineering.md dated bullet: pre-turn snapshot / JSONL+Blob store / 6 rollback exits / two-phase commit -- same theme as 11-06 'Undo/Rollback tool layer' record.
|- 参照: v2ex Gemini Pro quota recalibration pair (a122e9c6 score 6 + 67b115a0 score 0, 12-08) -> entities/gemini-google.md one dated bullet: Antigravity 5h/weekly quota ratio change (weekly -26% after 2 prompts on Gemini 4 Carbon Medium), two independent voices = supply-fragility observation, claims stay 単一ソース・未検証.
|- 参照: juejin honeytoken-vs-agent (08324a44, 12-05, preview-only) -> concepts/on-device-ai-agent-security.md one dated bullet (honeypot-token decoys as multi-layer guardrail, no body).
|- スキップ (no 永続価値): qwen4-35b-a3b uncensored HF 'rumor' (b434dc35, score 43 but (no body)), DeepSeek Harness plugin promo pair (11cba8dd/e4d00229 = 08-19 saturation 再収集 family + 468ec87d side-project promo), 20-item DeepSeek Harness list, SenseNova-U1-6 deploy how-to, WorkBuddy promo pair, AgentCore enterprise advertorials x2 (06f1ca6a/0ee3c77f), Pi-DeepSeek-v4-Flash praise post, BizBuddy (10-04 old date), Self-Consistency explainer (927a43d2), 未取得本文 v2ex misc (BTC/server rental/CMB VISA/account-hosting/Slipout promo/anti-mix colleague vent/AI writes complex code/app-store growth/Google Flow film), 7 stale v2ex checkpoint items, 53x aafeba3f.
|
|Same-day trending-topics job (fdc2e18, 59th 36kr+zhihu zero) does not overlap with this job's subjects. 0 new pages / 3 pages updated. log.md+index.md commit after page commits.
|

|
|## [2026-12-08] crawl-triage(2) | crawl-triage rerun
|
|トリアージ rerun (evening wave, 20261208T211726Z): pre-run ok:false 'failed to parse JSON response' but チェックポイント 20261208T090514Z intact (ok:true), チェックポイント decisions 全て skip (7 stale v2ex + 53x aafeba3f 2017-12 再収集) = 未取得本文 daily-collapse fingerprint. 反映 baseline: morning manual トリアージ (commits 8514f61 / 1181c85) already covered the same wave.
|
|fresh-day scan (juejin/v2ex 2026-12-08 only; checkpoint has zero fresh): take 1 / 反映 0 / skip 8+.
|-take: juejin 'Gemini API 支持在对话中途更新指令' (c557c672, 12-08, score 0) -> entities/gemini-google.md 新規 dated subsection 二: Interactions API mid-conversation system-instruction/tool update keeping prompt cache warm; 単一ソース-未検証 (preview-only, no official announcement in crawl scope).
|-skip (no 永続価値): c67114e6 QoderCN promo (frontmatter 2026-11-05, old, preview-only; Qoder CN arc already on qwen.md), d01ec498 AI-detector-evasion finetune (score 0, preview-only side project), 11cba8dd / e4d00229 DeepSeek Harness plugin lists (morning skip-list family), 06f1ca6a AgentCore advertorial (morning skip-list), 884257af Pi-DeepSeek praise (morning skip-list), WorkBuddy pair afbdbae5/9fd25c71 (morning skip-list), tutorial 3fa9e4a8 basic model call.
|
|0 新規ページ / 1 更新ページ. no collect strays (12-08 inbox committed in morning run 8514f61). トリアージ すみ.

|## [2026-12-09] trending-topics | shelley-trending-topics.timer
|
|12-06〜12-08
|- 内訳: v2ex 82 / juejin 93 / 36kr 0件 / zhihu 0件 / wechat 15件。
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08に続き60目（監視アイテム，据え置き）。
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|- クローリング候補：なし（source_count>=3の21件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|## [2026-12-10] trending-topics | shelley-trending-topics.timer
|
|12-07〜12-10
|
|- 内訳: v2ex 84 / juejin 89 / 36kr 0件 / zhihu 0件 / wechat 15件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09に続き61目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の21件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-11] trending-topics | shelley-trending-topics.timer
|
|12-08〜12-11
|
|- 内訳: v2ex 85 / juejin 92 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10に続き62目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の21件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-11] トリアジ-triage | shelley-ニュースレター-triage.timer
|
|- run_id 20261211T070006Z - case-(a) ノーオペレーション.
|- pre-run script parse-only failure (ok=false), ## Response JSON intact -> case-(a) recover, トリアジ empty queue honored.
|- collect archive ボイラープレート 394 bytes, latest ダイジェスト 2026-12-09 (debf9866, Pat Gelsinger interview, processed 2026-12-10), 新規 ダイジェスト なし.
|- ニュースレター カンデデート 0, 新規 take なし (decisions []) - case-(a) ノーオペレーション.
|- catch-up collect: prior wave (2026-12-10) digest debf9866 + 13 multi-URL Substack raws sat untracked -> staged as inbox: newsletter collect 2026-12-11 (commit ff57017). Take decisions deferred to the next authorized トリアジ (decisions=[] means zero wiki edits this run).
|
|## [2026-12-11] crawl-triage(2) | shelley-triage.timer
|-
|- チェックポイント run_id 20261211T090509Z (2026-12-11 09:05 UTC wave; latest.json re-read at report time unchanged).
|- pre-run ok:false + ## Error = RuntimeError 'Response truncated due to output length limit' = case (b) (トリアージ LLM stage failure, no decisions).
|- チェックポイント 60 候補 -> hash dedupe 8 unique (53x aafeba3f 2017-article flood = permanent norm; 7 v2ex zanmu (no-body) placeholders, all previously logged).
|- manual トリアージ: take 0 / reference 0 / スキップ 8 on the deduped set + 56 fresh-day inbox files (juejin 29 + v2ex 27) scanned - all re-collection or promo/tutorial/no-body:
|-   - juejin today files 再収集 12-10 taken posts by post ID (Gemini Nano Banana 3 24628dee, Microsoft Skill Recorder 7ab54875, Codex+Jev 76816b31 all covered by the 12-10 commit per register d17e964 dedup rule).
|-   - DeepSeek Harness trio (e911a6c5 frontmatter 08-14, 0a760426 08-16, 27801ae3 08-19) = saturation-recollection of the 09-30 deepseek.md take (27801ae3 logged skipped since 10-01).
|-   - remaining juejin = SEO explainers / side-project promo / job posts; v2ex today = 未取得本文 + promo (ChatGPT top-up, gift cards, Gemini sub resale).
|- 報告 contract = structured report (not strict-JSON), so this log entry + [SKIP] record to the output_path file, log.md-only narrow commit; 0 wiki page edits (no durable new facts).
|-

|## [2026-12-12] trending-topics | shelley-trending-topics.timer
|
|12-09〜12-12
|
|- 内訳: v2ex 83 / juejin 90 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11に続き63目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|
|## [2026-12-13] trending-topics | shelley-trending-topics.timer
|
|12-10〜12-13
|
|- 内訳: v2ex 81 / juejin 91 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12に続き64目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-14] trending-topics | shelley-trending-topics.timer
|
|12-11〜12-14
|
|- 内訳: v2ex 80 / juejin 93 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13に続き65目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|
|## [2026-12-14] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261214T070051Z - case-(a) ノーオペレーション.
|- pre-run script parse-only failure (ok=false), ## Response JSON intact -> case-(a) recover, トリアジ empty queue honored.
|- collect archive ボイラープレート 394 bytes, latest ダイジェスト 2026-12-11 (38d2ddf7, AI-bubble/Stargate digest, processed 2026-12-12), 新規 ダイジェスト なし.
|- ニュースレター カンデデート 0, 新規 take なし (decisions []) - case-(a) ノーオペレーション.
|- catch-up collect: prior wave (2026-12-12) digest 38d2ddf7 + 5 multi-URL Substack raws sat untracked -> staged by this run as inbox: newsletter collect 2026-12-14. Take decisions deferred to the next authorized トリアジ (全て 再収集, 未取得本文 daily-collapse, 新規 durable facts なし).
|- 0 wiki page edits, log.md-only narrow commit.
|
|
|## [2026-12-15] trending-topics | shelley-trending-topics.timer
|
|12-12〜12-15
|
|- 内訳: v2ex 83 / juejin 95 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14に続き66目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-16] trending-topics | shelley-trending-topics.timer
|
|12-14〜12-16
|
|- 内訳: v2ex 83 / juejin 88 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16に続き67目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-16] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261216T070053Z - case-(a) ノーオペレーション.
|
|- pre-run parse-only failure (ok=false), ## Response JSON intact -> case-(a) recover, トリアージ empty queue honored.
|
|- collect archive ボイラープレート 394 bytes, latest ダイジェスト 2026-12-11 (38d2ddf7, processed 2026-12-12), 新規 ダイジェスト なし.
|
|- ニュースレター カンデデート 0, 新規 take なし (decisions []) - case-(a) ノーオペレーション.
|
|- 2026-12-14 wave raw 5 files already committed by the 2026-12-15 catch-up collect (5197842), コミット 済み. 新規 raw/digest なし.
|
|- 0 wiki page edits, log.md-only narrow commit.
|

|
|## [2026-12-17] trending-topics | shelley-trending-topics.timer
|
|12-14〜12-17
|
|- 内訳: v2ex 84 / juejin 71 / 36kr 0件 / zhihu 0件 / wechat 30件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17に続き68目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|[2026-12-18] trending-topics | shelley-trending-topics.timer
|
|12-15〜12-18
|
|- 内訳: v2ex 84 / juejin 78 / 36kr 0件 / zhihu 0件 / wechat 30件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18に続き69目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|
|## [2026-12-19] trending-topics | shelley-trending-topics.timer
|
|12-16〜12-19
|
|- 内訳: v2ex 85 / juejin 79 / 36kr 0件 / zhihu 0件 / wechat 15件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19に続き70目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|## [2026-12-19] newsletter-triage | shelley-newsletter-triage.timer
|
|- run_id 20261219T070032Z - case-(a) recover.
|
|- pre-run script parse-only failure (ok=false), ## Response JSON intact -> case-(a) recover, トリアージ queue honored.
|
|- ニュースレター ダイジェスト 1 新規 (Tech Taiwan 2026-12-18, digest 7322dc51), candidates 6 (1 article x multi-URL dedup).
|
|- take 1 / reference 1 / skip 4 - take is 単一ソース 続報 of the existing 連続 watch on entities/nvidia.md.
|
|- entities/nvidia.md updated: 続報 追記 section (2026-12-18: stock halved from Oct high, reported 2026-11-23 CEO return - contradicts the 11-13 resignation assertion, recorded as single-source self-contradiction, not asserted as fact). 本文 is preview-only 823 chars (full text 未取得).
|
|- reference (Tech Taiwan profile link, 139 chars) - no new durable facts, already covered. skip 4 = duplicate Substack delivery URLs of the same article.
|
|- collect: digest 7322dc51 + 6 raw files (a4383a0d take, 0674ce3b reference, 4 duplicate raws) committed as inbox: newsletter collect 2026-12-19.
|
|- 1 wiki page updated, 0 new pages. append-only invariant checked, deletions なし.


|
|## [2026-12-20] trending-topics | shelley-trending-topics.timer
|
|12-17〜12-20
|
|- 内訳: v2ex 84 / juejin 91 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20に続き71目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|

|## [2026-12-20] newsletter-triage | Tech Taiwan (case-a empty-queue no-op)
|
|- run_id: 20261220T070011Z (pre-run parser ok:false, ## Response JSON intact -> case-(a) parse-only recovery)
|
|- 新規収集: 0 candidates (collect file 394-byte ボイラープレート), ゼロボリューム day.
|
|- トリアージ 決定: take 0 / reference 0 / skip 0 (なし) -> ノーオペレーション.
|
|- ダイジェスト: 2026-12-18 Tech Taiwan Nvidia-stock article (7322dc51) + 5 multi-URL Substack raw copies were untracked -> catch-up commit (inbox: newsletter collect 2026-12-20).
|
|- wiki edits: none. 収集 なし.
|
|
|## [2026-12-21] trending-topics | shelley-trending-topics.timer
|
|12-18〜12-21
|
|- 内訳: v2ex 82 / juejin 78 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21に続き72目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|
|## [2026-12-21] newsletter-triage | Tech Taiwan (case-a empty-queue no-op)
|
|- run_id: 20261221T070026Z (pre-run parser ok:false, ## Response JSON intact -> case-(a) parse-only recovery)
|
|- 新規収集: 0 candidates (collect file 394-byte ボイラープレート), ゼロボリューム day.
|
|- トリアージ 決定: take 0 / reference 0 / skip 0 (なし) -> ノーオペレーション.
|
|- ダイジェスト: 最新コミット済みは 2026-12-18 Tech Taiwan Nvidia-stock article (7322dc51)。今日の新規ダイジェストなし、collect ストレイもなし。
|
|- wiki edits: none. 収集 なし.
|
|## [2026-12-22] trending-topics | shelley-trending-topics.timer
|
|12-19〜12-22
|
|- 内訳: v2ex 82 / juejin 79 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22に続き73目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の20件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|

|## [2026-12-23] trending-topics | shelley-trending-topics.timer
|12-20〜12-23
|
|- 内訳: v2ex 82 / juejin 78 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23に続き74目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の18件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|

|## [2026-12-23] newsletter-triage | Tech Taiwan (case-a empty-queue no-op)
|
|- run_id: 20261223T070045Z (pre-run parser ok:false, ## Response JSON intact -> case-(a) parse-only recovery)
|
|- 新規収集: 0 candidates (collect file 394-byte ボイラープレート, latest digest 2026-12-18 committed), 今日 zero-volume.
|
|- トリアージ: take 0 / reference 0 / skip 0 (なし) -> ノーオペレーション.
|
|- ダイジェスト: 2026-12-18 Tech Taiwan Nvidia-stock article (7322dc51) is the latest, already committed. 今日の新規ダイジェストなし、ストレイもなし.
|
|- wiki edits: none. 収集なし.
|## [2026-12-24] trending-topics | shelley-trending-topics.timer
|12-21〜12-24
|
|- 内訳: v2ex 82 / juejin 82 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|- ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24に続き75目（監視アイテム，据え置き）。
|
|- 新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, DouBao/ByteDance=doubao-bytedance, Qwen=qwen, 混元/Tencent=tencent-hunyuan, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, Function Calling=function-calling, Llama/Meta=llama-meta, Vector DB=vector-db, 多模态=multimodal, 微調=fine-tuning, MiniMax=minimax。
|
|- クローリング候補：なし（source_count>=3の14件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐=各コンセプトページ, 多模态=各モデルエンティティ hints），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor）は意圖的未登録を維持）
|
|- 判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|

|
|
|## [2026-12-24] newsletter-triage | Tech Taiwan (case-a empty-queue no-op)
|
|- run_id: 20261224T070057Z (pre-run parser ok:false, ## Response JSON intact -> case-(a) parse-only recovery)
|
|- 新規収集: 0 candidates (collect file 394-byte ボイラープレート, latest digest 2026-12-18 committed), 今日 ゼロボリューム.
|
|- トリアージ: take 0 / reference 0 / skip 0 （なし） -> ノーオペレーション.
|
|- ダイジェスト: 2026-12-18 Tech Taiwan Nvidia-stock article (7322dc51) is the 最新, already committed. 今日ノーオペレーション (また なし).
|
|- wiki edits: none.
|

|
|## [2026-12-25] trending-topics | shelley-trending-topics.timer
|12-22〜12-25
|
|内訳: v2ex 81 / juejin 84 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25に続き76目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|
|## [2026-12-26] trending-topics | shelley-trending-topics.timer
|12-22〜12-26
|
|内訳: v2ex 81 / juejin 83 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26に続き77目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|
|## [2026-12-26] crawl-triage | crawl-and-triage (evening)
|- run_id 20261226T210230Z / checkpoint run_id 20261226T090542Z: pre-run script said ok:false (failed to parse JSON response) but '## Response' held the intact strict-JSON decisions array = case-(a) parse-only. Checkpoint 60 candidates -> 8 unique (53x aafeba3f 2017 flood = permanent baseline, 7 unique body-less v2ex stale re-queues dated Apr-Jul, all skip).
|- fresh-day manual take (checkpoint outside scope, my own triage): juejin 56 files today. take 3: Qwen4-35B-A3B 开源首日深度拆解 (Margrop 12-23, 35B/実効56.8B/20.5B Engram 外存卸载 -> entities/qwen.md 12-26 続報); GLM-5.4 权重公开+显存账单 (afumu 12-24 -> entities/glm-zhipu.md 新節); MCP 工具路由器 6個/召回96% (海螺_AIHCC 12-25 -> concepts/mcp.md 新節). reference 0 / skip 残 (score 0 プレビューのみ解説・恒例再収集 (阿里版Codex 11-05 score50, DeepSeek Harness 插件 11-13, Hy4-flash 11-20, Harness工程 09-30 saturation-recollection), 非AI ERP広告, 恒例空候補).
|- 全件 単一ソース・プレビューのみ・未検証。収集は朝の 09:00 wave + 21:00 wave、 同日 trending job (cbb1399) とは対象が重複しない。
|- commits: pages 0e556c7 / inbox collect 7f81a99 / log+index 12a0321。

|
|## [2026-12-27] trending-topics | shelley-trending-topics.timer
|12-24〜12-27
|
|内訳: v2ex 80 / juejin 84 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27に続き78目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-12-27] newsletter-triage | ChinAI (case-a no-op)
|
|-　トリアージ、チェック ok:true、ゼロボリューム、カンデデート 0、決定なし。本日は新規ダイジェストはなし、wikiページ編集なし。
|-　case-(a) parse-only failure: pre-run ok:false だが、## Response の decisions JSON は完全で、復活可能な no-op queue。
|-　catch-up collect: 前波 2026-12-25 ChinAI digest c31acd1e （TSMC Texas Fab） + raw 6件（multi-URL Substack dupes） 未追跡だったため、本日 commit 6d437e7 で inbox: newsletter collect stage。
|-　決定なし、ページ編集なし。 run_id 20261227T070033Z。
|

|
|## [2026-12-28] trending-topics | shelley-trending-topics.timer
|12-25〜12-28
|
|内訳: v2ex 79 / juejin 88 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27/12-28に続き79目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|
|## [2026-12-28] newsletter-triage | ChinAI (case-a empty-queue no-op)
|
|- 20261228T070027Z トリアージ run: ニュースレター candidate 0, ダイジェスト zero-volume, no-op.
|
|- case-(a) parse-only failure: pre-run ok:false, but ## Response decisions JSON intact (decisions=[], empty queue). No take/reference decisions, no wiki edits.
|- collect strays: none. 394-byte boilerplate checkpoint, latest digest 2026-12-25 (ChinAI c31acd1e) already committed 2026-12-27 (6d437e7). find -newermt 2026-12-28 and git status both zero strays.
|- trending-topics job fired earlier today (0907d74), so today's wave is not collect strays.
|-　スキル更新: wiki-entity-upgrade に dead-token guard 規則追加 (assert list = tokens actually emitted, build lines first; トリアージ run orphan-token class).
|

|
|## [2026-12-29] trending-topics | shelley-trending-topics.timer
|12-26〜12-29
|
|内訳: v2ex 80 / juejin 90 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27/12-28/12-29に続き80目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-12-29] newsletter-triage | ChinAI (case-a empty-queue no-op)
|
|- 20261229T070041Z トリアージ run: ニュースレター カンデイト 0, ダイジェスト zero-volume, no-op.
|
|- case-(a) parse-only failure: pre-run ok:false, but ## Response decisions JSON intact (decisions=[], empty queue). No take/reference decisions, no wiki edits.
|- collect strays: none. 394-byte boilerplate checkpoint, latest digest 2026-12-25 (ChinAI c31acd1e) already committed. find -newermt 2026-12-29 and git status both zero strays.
|- trending-topics job fired earlier today (5d70a0b), so today's wave is not collect strays.
|- スキル更新: lexicon_probe.py で docstring 内の \uXXXX エスケープが coding: ascii 宣言を破壊する不具合を確認。テンプレートは使い、プローブは /tmp 退避コミットで回避。
|
|
|## [2026-12-30] trending-topics | shelley-trending-topics.timer
|12-27〜12-30
|
|内訳: v2ex 83 / juejin 93 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27/12-28/12-29/12-30に続き81目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|## [2026-12-30] newsletter-triage | ChinAI (case-a empty-queue no-op)
|
|- 20261230T070050Z トリアージ run: ニュースレター カンデート 0, ダイジェスト zero-volume, no-op.
|
|- case-(a) parse-only failure: pre-run ok:false, but ## Response decisions JSON intact (decisions=[], empty queue). No take/reference decisions, no wiki edits.
|- collect strays: none. 394-byte ボイラープレート checkpoint, latest digest 2026-12-25 (ChinAI c31acd1e) already コミットed. find -newermt 2026-12-30 and git status both zero strays.
|- trending-topics job fired earlier today (3a518c3), so today's wave is not collect strays.
|- 最新 digest: 2026-12-25 (ChinAI c31acd1e). 決定 なし, 変更 なし.
|
|
|## [2026-12-31] trending-topics | shelley-trending-topics.timer
|12-28〜12-31
|
|内訳: v2ex 89 / juejin 95 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27/12-28/12-29/12-30に続き82目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。

|## [2026-12-31] newsletter-triage | ChinAI (case-a empty-queue no-op)
|
|- 20261231T070023Z triage run: candidate 0, ダイジェストなし, zero-volume, no-op.
|
|- case-(a) parse-only failure: pre-run ok:false, but ## Response decisions JSON intact (decisions=[], empty queue). No take/reference decisions, no wiki edits.
|- collect strays: none. 394-byte ボイラープレート checkpoint, latest digest 2026-12-25 (ChinAI c31acd1e) already コミットed. find -newermt 2026-12-30 and git status both zero strays.
|- trending-topics job fired earlier today (8e56680), so today's wave is not collect strays.
|- latest digest: 2026-12-25 (ChinAI c31acd1e). 決定 変更 なし.
|
|
|
|
|
|
|## [2026-12-31] crawl-triage | run_id 20261231T210529Z
|
|- case-(b) (## Response empty, RuntimeError: Response truncated due to output length limit), injected checkpoint intact. Same-day rerun, dedup基準 = morning commit 1886705.
|- checkpoint: 60 候補 -> 8 一意 (定型崩壊: aafeba3f 複製53件 + v2ex 旧候補7件, 53x aafeba3f flood).
|- 今日新規 inbox scan: juejin/v2ex fresh files = release-reaction day-N, promo, tutorial, side-project showcase, plugin list -- 以上 skip. Durable topics (蒸留, Harness, 論題解説系列, agent security) already covered by 12-17/12-24/12-29/12-31 morning commits.
|- take 0 / reference 0 / skip all. 判定: 今日 wa 新規ページ nashi, 参考 のみ. 同日朝 no crawl-triage (1886705) 対象 が 重複していない.
|

|
|## [2027-01-01] trending-topics | shelley-trending-topics.timer
|12-30〜01-01
|
|内訳: v2ex 89 / juejin 104 / 36kr 0件 / zhihu 0件 / wechat 0件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27/12-28/12-29/12-30/01-01に続き83目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の16件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|## [2027-01-01] crawl-triage | run_id 20270101T210136Z
|
|- case-(a) parse-only: pre-run ok:false (failed to parse JSON) but ## Response held intact decisions array (take 3 / reference 3 / skip 14). Decisions honored as work queue.
|- checkpoint: run_id 20270101T210136Z (ok:true, injected intact). take 3 items verified fresh (content-hash unique, no prior coverage).
|- take1 文心智能体プラットフォーム停運（12-31 0時, 100万開発者, Token/显存コスト収益化失敗）→ entities/baidu-ernie.md 新節。concepts/china-ai-agent-ecosystem.md の AgentBuilder 行は閉鎖ステータス要更新（次回フォローアップ）。
|- take2 智元（AgiBot）浦東クラスタ成果（新智元, プレビューのみ・本文未受領）→ entities/agi-bot.md 日付付き節。WITA备案は concepts/china-ai-model-filing.md 11-30節で既出のため相互参照のみ。微创 MicroGenius 世界初の「大模型自主手術」動物実験は隣接企業・単一ソース未検証で併記。
|- take3 Grok 5測試開始の主張（v2ex score 29, spacexsi.com 経由, Opus 5.6/GPT-6.3 Astra 超え主張）→ entities/spacex.md 日付付き節。単一ソース・未検証ラベル。xAI専業ページ作成時に移管予定。
|- reference 3 / skip 14 は checkpoint 判定に従い処理済み（RAG入門x3, Kimi吹捧, AGENTS.md解説シリーズ等は既存概念ページ網羅済み）。
|- 同日朝の active-crawl（harness-engineering）と trending-topics（3655c8f）とは対象が重複しない。
|

|## [2027-01-02] trending-topics | shelley-trending-topics.timer
|12-30〜01-02
|
|内訳: v2ex 87 / juejin 101 / 36kr 0件 / zhihu 0件 / wechat 15件。
|
|ゼロボリューム 10-25/10-26/10-27/10-28/10-29/10-30/10-31/11-01/11-02/11-03/11-04/11-05/11-06/11-07/11-08/11-09/11-10/11-11/11-12/11-13/11-14/11-15/11-16/11-17/11-18/11-19/11-20/11-21/11-22/11-23/11-24/11-25/11-26/11-27/11-28/11-29/11-30/12-01/12-02/12-03/12-04/12-05/12-06/12-07/12-08/12-09/12-10/12-11/12-12/12-13/12-14/12-16/12-17/12-18/12-19/12-20/12-21/12-22/12-23/12-24/12-25/12-26/12-27/12-28/12-29/12-30/01-01/01-02に続き84目（監視アイテム，据え置き）
|
|新規ページ推奨：なし。AI Agent=ai-agent, Claude=claude, OpenAI=openai, GPT=gpt, DeepSeek=deepseek, Gemini/Google=gemini-google, Vibe Coding=vibe-coding, MCP=mcp, Cursor=cursor, RAG=rag, Kimi/Moonshot=kimi-moonshot, Anthropic=anthropic, 豆包/ByteDance=doubao-bytedance, Qwen=qwen, AI安全=ai-safety-subconscious, RLHF/対齐=rlhf-alignment, 多模态=multimodal, MiniMax=minimax, Function Calling=function-calling, 微調=fine-tuning, 文心一言/Baidu=baidu-ernie, 規制/コンプライアンス=china-ai-regulation。
|
|クローリング候補：なし（source_count>=3の18件はすべて直接ページ登録（deepseek/qwen/kimi/doubao/tencent-hunyuan/mcp-china/vibe-coding-china/cursor-china-adoption/china-ai-agent-ecosystem/china-open-source-ai/china-local-deployment/chatglm）または間接カバーすみ（AI Agent=china-ai-agent-ecosystem hints, RAG=dify hints, Anthropic=claude系，量化=vram-optimization hints, AI安全/対齐は各コンセプトページ, 多模态は各モデルエンティティ hints, 規制=china-ai-regulation, 文心一言=china-ai-agent-ecosystem間接），全球エンティティ（Claude/OpenAI/GPT/Gemini/Cursor/MiniMax）は意圖的未登録を維持）
|
|判定：新規ページなし、新規 YAML提案なし（steady state）。log.mdのみコミット。
|## [2027-01-02] newsletter-triage | ChinAI (case-a empty-queue no-op)
|
|- 20270102T070043Z triage run: candidate 0, ダイジェストなし, zero-volume, no-op.
|
|- case-(a) parse-only failure: pre-run ok:false, but ## Response decisions JSON intact (decisions=[], empty queue). No take/reference decisions, no wiki edits.
|- collect strays: none. 394-byte ボイラープレート checkpoint, latest digest 2026-12-25 (ChinAI c31acd1e) already committed. find -newermt 2027-01-01 and git status both zero strays.
|- trending-topics job fired earlier today (b76a31c), so today's wave is not collect strays.
|- latest digest: 2026-12-25 (ChinAI c31acd1e). 決定 変更なし. トリアージ job no-op.
|
|## [2027-01-02] crawl-triage(2) | run_id 20270101T210136Z (case-a parse-only, manual fresh-day triage)
|
|- case-(a) parse-only: pre-run ok:false (failed to parse JSON response) but ## Response held intact decisions JSON (18 decisions, take 0 / reference 0 / skip 18, checkpoint_run_id 20270101T210136Z). Checkpoint is the stale 60-candidate evening wave (53x aafeba3f flood) - all skip verdicts are saturation-recollections, honored as no-op.
|- manual fresh-day triage (my own take/reference/skip split since the LLM decisions covered only the stale checkpoint): 45 fresh inbox files for 2027-01-02 (juejin 15 + v2ex 30), hash-dedup vs older copies applied.
|- take 3: (1) 验收全绿页面空白 (樊小肆 12-31, score 5) -> premature-turn-termination.md dated section: reminder-injection ineffective, externalization of acceptance checks effective, 13 runs -> only 2 usable outputs. (2) 不配合的 Claude 安全分析 (掘金安东尼 01-01, score 0) -> agent-team-swarm: subagent split as guardrail risk-isolation layer (750+ subagents, 200k lines, vuln-repro isolated). (3) Anthropic Rattle / CuTT 撞车 (zrr1999 01-02, score 0) -> anthropic.md dated section, preview-only single-source claim. All marked 未検証.
|- reference 1: 本地沙盒实测 87 款 AI Agent CLI 压缩基准 (PerrinYong 01-01, score 0, preview-only) - logged here only, no page change (concrete numbers not scraped).
|- skip (main): 87款CLI 以外の再収集群 (Orca 22463d31 x4 / AGENTS.md 08a3a267 x3 / GLM 免费额度 39c03f94 x3 / TEA 34d694a9 x3 / Alma 记忆 6bae75b4 x2 / AI-Gateway c49139cb x9 / Pi d4ba26f0 x34 / Anthropic Git f6b74083 / Blender 92cf927e x3 / 导演工作台 ab4f3fc1 x2 = saturation-recollections), 文心停运 b7bb3a74 (already taken 01-01 commit aa785be), v2ex promo (Plus 代充 c49b0472 / API 中转推广 476d259f / 兑换码 35da107f), side-project showcases (HushDock, eros3-ai, 桌面助手, 字幕app, Rust-Tauri 工具), 暂无内容/闲聊系 (销售岗位, 启发式学习, agy 重置, 额度重置), 不封号解密微信db (privacy-gray tool promo), AI 破甲方案 (jailbreak solicitation).
|- no overlap with today's trending (b76a31c) and morning newsletter-triage no-op (0afe948).
|- raw articles: 3 saved to wiki/raw/articles/ (d9f80072 / dd203807 / adb02215).
|- commits: 61e8269 (pages + raw), this entry + index in follow-up commit.
|
