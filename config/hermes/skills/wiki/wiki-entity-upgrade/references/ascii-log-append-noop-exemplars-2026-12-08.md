## 2026-12-08 ingest no-op (run_id 20261208T070045Z, 39th isomorphic)

Case-(a) parse-only: pre-run `ok:false` ("failed to parse JSON response") but the output
file's `## Response` held intact empty-queue JSON (decisions=[], checkpoint ok:true,
candidate_count=0). Two-fact check green: collect 394-byte boilerplate, latest digest
2026-12-04 (d1cbe841, committed). Zero strays (`find -newermt 2026-12-08` empty). Prior
register commit 793a325 had already landed (07:13:49) BEFORE this ingest session — the
12-08 register exemplar was already on disk, so this run appended only the [SKIP] record
to the output file (NOT in git; no log.md/index.md edits, per 10-19 no-op exemplar).

NEW leak classes this run (all caught pre-delivery; 3 repair rounds, within budget):
1. NON-ASCII IN AN ASCII-DECLARED BUILDER: a bare 件 kanji typed directly into a lines
   entry (not via T(...)) → `SyntaxError: encoding problem: ascii` even though every
   other CJK was an int tuple. Gate reconfirmed: run the ord>127 line-dump scan on the
   write_file'd builder BEFORE terminal-executing.
2. KATAKANA-HYBRID COLLECT TOKEN RE-FIRE: 取り込み shipped as 取りコみ (U+30B3 katakana
   コ mid-word) — same class as 11-23. Committed log.md authority: 取り込み (U+53D6
   U+308A U+8FBC U+307F, ×7). The good-tuple gate passed vacuously because the build
   asserted its OWN wrong tuple; only the corpus probe (committed-HEAD copy at
   /tmp/committed_log_1208.md) + flow read caught it. RULE reconfirmed: probe EVERY
   token against `git show HEAD:wiki/log.md` counts before building, not just suspected
   ones — the inline skill lexicon has no 取り込み entry at all, so recall ships phantoms.
3. NEWSLETTER LONG-VOWEL VARIANT: build shipped ニュースレッター (extra tsu U+30C3,
   count 0) while committed log.md canonical is ニュースレター (no tsu, ×13). The
   derived-bad-form assert with the tsu-bearing tuple caught it. Count the BARE word,
   not prefixes — the with-tsu appearances in a naive Counter dump are the no-tsu form
   followed by a counter/adjacent token.
4. ENGLISH-COPULA + VALID-KANJI-WORD-CHOICE GRAMMAR DEFECT: a clause shipped
   "チェックポイント is 整形" — English copula spliced between two JP tokens, and 整形
   (valid kanji, ×11 committed as a *different* concept) stood for "intact". Machine
   gates blind (both tokens individually valid+committed); only the flow read caught it.
   Fix: drop the English copula, use the committed 正常 (U+6B63 U+5E38, ×12) as a
   parenthetical gloss after the ASCII-framed noun — ASCII frame stays the grammatical
   backbone (11-24 rule extension: the flow read also validates WHICH committed word
   carries the intended meaning, not just token validity).

Committed-form lexicon verified this run (HEAD copy): ノーオペレーション ×34,
チェックポイント ×82, ボイラープレート ×22, 空キュー ×19, カンデデート (double-mora)
canonical, キュー ×24, ニュースレター ×13 (no tsu), 取り込み ×7, 正常 ×12, 件 U+4EF6.
Register commit: 793a325 (prior wave). Session: [SKIP] record only, zero repo writes.
