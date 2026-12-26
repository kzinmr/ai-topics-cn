---
title: "NVIDIA（エヌビディア）— Jensen Huang 辞任報道と CPO/台湾サプライチェーン"
created: 2026-11-14
updated: 2026-12-19
tags: [company, ai, gpu, semiconductor, nvidia, jensen-huang, cpo]
aliases: ["Nvidia", "NVIDIA", "エヌビディア", "Jensen Huang", "黄仁勲"]
source_lang: zh-CN
status: skeleton-watch
---

# NVIDIA（エヌビディア）

> **Key stat**: Jensen Huang 辞任・CFO 暫定 CEO 就任報道（2026-11-13、Tech Taiwan）
> **重要度**: 高（単一ソース・未検証）— AI半導体供給網の求心力である共同創業者の去就は、台湾サプライチェーンと CPO（Co-Packaged Optics）シフトの持続性論に直結

## 概要

NVIDIA は GPU を中核とする AI アクセラレータ 大手で、中国 AI エコシステムでは演算基盤としての依存度が高く、黄仁勲（Jensen Huang）個人の存在感が会社と一体化して語られることが特徴。

本ページは現状 **ウォッチ用スケルトン** であり、Tech Taiwan（胡說科技）ニュースレター連続報道の記録を主眼とする。

## 経営体制報道（2026-11 連続チェーン）

### 2026-11-10: 疑似スパイ疑惑（単一ソース・未検証）

Tech Taiwan 2026-11-10 号が「Jensen Huang's Alleged Ties to a Suspected Chinese Spy: What Could Bring Him Down?」を配信。女性疑似スパイとの関係による CEO 退陣可能性を論じた観測記事。raw 保存（digest eba16501、commit da47c48）。

### 2026-11-13: 辞任の断定報道（単一ソース・未検証）

同 2026-11-13 号「Can Nvidia and Its Taiwanese Suppliers Keep Soaring Without Jensen Huang? CPO Holds the Key」は、3 日目で観測から断定へエスカレート：

- 「Jensen Huang has indeed resigned」（ジェンスン・ファンは実際に辞任した）
- CFO が暫定 CEO に昇格
- 取締役会 seat も返上し、共同創業した企業から完全に退いた（「fight to the bitter end」でも「背後からの支配維持」でもない）
- 元 NVIDIA 幹部の引用: "Nvidia is Jensen Huang, and Jensen Huang is Nvidia."

**重大な留保**: 主力メディアによる確認が一切ない単一ソース報道であり、本文も 471 字のプレビューしか受領していない（全文は paywall/未スクレイプ）。**事実として断定しないこと。** 続報（公式発表・他メディア追認）を確認でき次第、格上げまたは否定を記録する。

### 2026-12-18: 株価半減と「見落とされた3つの物語」（続報、単一ソース・本文プレビューのみ）

Tech Taiwan 2026-12-18 号「Nvidia's Stock Has Halved. Three Overlooked Stories Reveal Its Real Vulnerability」（digest 7322dc51）。11-13 の辞任断定報道から約1ヶ月後の同チェーン続報で、受領本文（823 字・プレビューのみ、全文は未スクレイプ）から確認できる事象は以下:

- Huang は **2026-11-23 に CEO に復帰**したと記述される — 11-13 の「CFO が暫定 CEO 昇格・完全に退いた」断定と同一ソース内で整合しない。単一ソース内部の自己矛盾として記録（事実として断定しない）
- 復帰後約1ヶ月、10日間で3度の議会証言など公の場にスーツまたは濃紺生地のジャケットで登場。シグネチャーのレザー ジャケットは「リデンプション・ドレスイング（redemption dressing）」（Vogue 表現）と報じられる
- **Nvidia 株価は 10 月の史上最高値から半減**（直前の一夜に 11% 急反発との記述あり）
- 記事の骨子は「議会証言のドラマに埋もれた 3 つの見落とされた物語」から本当の脆弱性を探る構成だが、その 3 物語の本文はプレビュー外で未取得

**判定**: 単一ソース・未検証のウォッチ継続。11-23 CEO 復帰の記述は 11-13 辞任断定と矛盾しており、チェーン全体の信頼性低下のシグナルとして注意。続報（3 物語の全文、主流メディアの追認/否定）を確認でき次第、格上げまたは否定を記録する。

### 論点: CPO と台湾サプライチェーンの持続性

記事の見立ては、Huang 不在下で NVIDIA と台湾供給網（CPO = Co-Packaged Optics 系企業を含む）が上昇を継続できるか。CPO・先進パッケージングの技術側は [[semiconductor-packaging]] を参照。

## 関連

- [[semiconductor-packaging]] — CPO/CoWoS など先進パッケージング競争
- [[anthropic]] / [[openai]] — 主要カスタマー側の動き（未整理）
- [[tencent-hunyuan]] / [[deepseek]] — 中国側からの NVIDIA 依存文脈（黄仁勲発言の過去記録は log.md 参照）

## Sources

- Tech Taiwan（cwnewsroom@substack.com）2026-11-10 号 digest eba16501（inbox/newsletters/、commit da47c48）
- Tech Taiwan 2026-11-13 号 digest 46a1efd6（inbox/newsletters/）
- Tech Taiwan 2026-12-18 号 digest 7322dc51（inbox/newsletters/、run_id 20261219T070032Z）
- raw: wiki/raw/articles/substack.com--redirect-2-...--54da9459.md（take 正規コピー）、open.substack.com--...--2739c563.md（reference 証跡）
- raw: wiki/raw/articles/substack.com--redirect-2-...--a4383a0d.md（2026-12-18 take 正規コピー、823 字プレビュー）、substack.com--techtaiwan--0674ce3b.md（reference 証跡）、app-link/open.substack 重複 4 件は skip
