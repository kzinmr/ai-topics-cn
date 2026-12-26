# Newsletter Empty-Day No-Op — Build Register (append-only, newest dated section at bottom)

Companion register for the `cn-media-analysis` empty-day (case-a) no-op path. The
SKILL.md pitfall points here; the full dated post-mortems live in the repo copy at
`~/ai-topics-cn/config/hermes/skills/research/cn-media-analysis/references/newsletter-empty-day-learnings.md`.
**Copy-divergence hazard (confirmed 2026-11-04):** the live skill dir
`~/.hermes/skills/cn-media-analysis/references/` can be a SEPARATE working copy from
the git repo copy. If `skill_view` shows this register missing a date that the repo
copy has, read the repo copy as canonical (it is git-tracked in `~/ai-topics-cn` and
committed with narrow staging: `git add <explicit path> && git commit --no-verify -m`).

## Converged build shape (reuse verbatim, confirmed 2026-11-04 run_id 20261104T070031Z, clean first-build delivery, 0 post-delivery rounds)

Pre-run verification (two facts, then emit contracted JSON directly):
1. `wc -c ~/.hermes/cron/data/newsletter/newsletter_collect_<run_id>.json` == 394
   (the boilerplate variant).
2. `ls inbox/newsletters/ | tail` shows no digest for today's date.

Then: no `triage_latest.json` read, no wiki/repo writes, no commit, strict JSON only
(job contract forbids `[SILENT]`).

Builder (write ASCII /tmp script, run via terminal):
- Whole-sentence `put(key, val, expect)` entries s1..s4 ONLY — never fragment-compose
  the summary (fragment composition is where のの / copula-splice / particle-orphan
  leaks are born; whole sentences make every CJK char a copy event).
- Expects copy-derived, never recalled: canonical katakana tuples from the SKILL.md
  10-23 bullet — ニュースレター U+30CB U+30E5 U+30FC U+30B9 U+30EC U+30BF U+30FC,
  ボイラープレート U+30DC U+30A4 U+30E9 U+30FC U+30D7 U+30EC U+30FC U+30C8 (NOT
  ボイラプレート / no ム), ダイジェスト U+30C0 U+30A4 U+30B8 U+30A7 U+30B9 U+30C8,
  収集 = 収 U+53CE (JP form, NOT CN 收 U+6536).
- **RARE-KANJI EXPECT RULE (confirmed 2026-11-05 run_id 20261105T070012Z):** for any
  lexicon word NOT in the canonical katakana/kanji tuples above whose kanji is rare
  (the 新規/shinki 規 class — U+898F, not the lookalike U+8987/8982/8986 block), DO
  NOT hand-type its expect. Derive the expect from the val expression itself:
  `_v = (…U(...)+…); _e = " ".join("U+%04X" % ord(c) for c in _v); put(k,_v,_e)`.
  The expect literal is itself a recall event and the leak-birth site — on 11-05 the
  val was perfect every round but a hand-recalled U+8987 expect fired identically for
  THREE fix rounds (patch and /tmp replace both re-typed the same wrong cp from visual
  memory, 11e(i) rare-kanji mutation). Corollaries: (i) when the SAME assert fires
  identically 2+ times, STOP re-typing — live-probe a committed sample instead
  (`git show HEAD:wiki/log.md` blob, regex 新+one-CJK-char → U+65B0 U+898F x329
  settled it in one probe); (ii) `unicodedata.name()` on a suspect cp only returns
  `CJK UNIFIED IDEOGRAPH-XXXX` (no semantic hint) and CANNOT adjudicate rare kanji —
  only committed-text can; (iii) a regex strip-patch on the build script can also eat
  the adjacent `summary =` line — after any strip, re-grep dependent lines before
  rerunning. The cp-derived-expect shape also makes future rounds copy events, so the
  fix-script budget returns to 0–1.
- `# -*- coding: ascii -*-` on the build script is a FEATURE, not an obstacle: it
  force-dies with `SyntaxError: encoding problem: ascii` the moment any raw CJK
  separator (、。) is typed instead of routed through a put()/`\uXXXX` literal. That
  crash IS the 11m(5) guard firing. Fix = move every separator into the lexicon;
  NEVER delete the declaration. Applies equally to fix/patch scripts.
- Pre-run guards that caught everything on 2026-11-04: (a) the ascii SyntaxError
  above; (b) a malformed `put()` call (copy-paste leftover with a duplicated arg)
  fired its own expect assert before first execution. Budget 0–1 fix rounds.
- Pre-run presence gates (2026-12-20 extension): gate every content token AND
  every multi-token frame/collocation (e.g. an ASCII slug + its following
  particle+verb) you intend to reuse from a prior register — individually-attested
  fragments can compose a 0-count phantom frame. Deny asserts must PRINT the hit
  (codepoints) before asserting; a blind deny death wastes rounds. Scope bad-form
  denies to the composed summary region, never blob-wide (legit homonyms exist
  elsewhere in log.md).
- Deny asserts over the composed JSON: トライアトル, ノーオパ, ディジェスト,
  ボイラプレート, ネースレター, のの, でです, ででした, ととして, なかったでした
  (copula double), + surrogate pre-grep `\\ud[89a-f]` + octal pre-grep `\\[0-7]`.
- Flow-readback of the printed summary before delivering; the shape
  `run_id <ID> no-op でした。今日はニュースレターの収集がなかったものでした。
  ニュースレター一件も新着はありません。394バイトのボイラープレートバージョンでした。`
  validated (「ものでした」 explanatory-past copula reads acceptably).
- Summary-sentence ASCII slug `no-op` is fine inside JP (5 chars n-o-hyphen-o-p;
  an expect for it must be the 5-char uppercase tuple — a 4-char hand-typed expect
  is the known 11k(i) char-drop leak).
- Verify written file via `read_file` as proof before pasting as the cron response.

## Dated sections

(Repo copy holds the full dated post-mortems; this file carries the reusable
protocol. Append new dated leak-class sections to the REPO copy via the sanctioned
/tmp `io.open(...,'a')` ASCII script, then mirror a one-line pointer here.)

### 2026-11-17 (run_id 20261117T070039Z)

# Newsletter empty-day register addendum 2026-11-17 (run_id 20261117T070039Z)

Clean case-a no-op. Pre-run two facts green: collect file 394 bytes, no
2026-11-1x digest in inbox/newsletters (latest 2026-11-13). Zero candidates,
zero decisions, zero repo writes.

New leak-birth sites this run (all caught pre-delivery; 4 build-script rounds,
0 delivered-defect rounds):

1. PHANTOM-VERB CLASS EXTENSION: the 11-11/11-09 presence gate caught polite
   copulas ARIMASEN (0x3042...x0) and DESU (x0) in committed log.md — this
   register's committed shape is plain-form (xNashi x496, xDeshita appears
   only inside longer compounds). Rule: for empty-day summaries, prefer
   plain-form predicates (xNashi / xDeshita) and run the phantom gate on
   EVERY predicate token, not just content words — a 0-count verb ships green
   under val==expect just like a phantom noun.
2. NASHI KATAKANA-INTRUSION: xNashi was first hand-typed as U+306A U+30B7
   (shi katakana) — phantom probe count=0 caught it; committed register is
   hiragana U+306A U+3057. Hiragana particles are ALSO recall sites, not just
   kanji/katakana.
3. COUNTER-NEGATION CONTRADICTION (tuple-blind, flow-readback-only): the
   first passing build shipped x0-ken + xNashi on the same predicate
   ("0 items none" — contradictory). Flow readback is the primary gate for
   semantics; codepoint asserts cannot see it.

Korekara-wa was a phantom too (probe fired) — dropped, s5 became
xinjouhou-no-shuushuu-mo-hoji-nashi.

### 2026-11-18 (run_id 20261118T070002Z) — 3 build rounds, 0 delivered defects

Clean case-a no-op. Two facts green pre-run: collect file 394 bytes (wc -c),
latest inbox/newsletters = 2026-11-13 (no 11-18 digest). decisions [], no repo
writes. Delivered: 0件 / 394バイトのボイラープレートバージョン / 新受なし / no-opです /
判定0件でした。

NEW leak-birth sites this run (both NEW classes for this register):

1. HAND-COMPOSED SENTENCE PHANTOM KATAKANA/VERB CLASS — the whole-sentence
   put() rule kills the FRAGMENT seam leaks but not the content-word recall
   event itself, and a phantom multi-mora katakana or verb passes val==expect
   green (11-09/11-11 phantom gate extension). Three phantoms shipped past
   every codepoint assert and died ONLY at the flow readback:
   - イ ン バ ッ ク ス (fabricated "inbox" katakana — never in committed log);
   - 冷却しました ("cooled" as a no-op verb — phantom, 0 in committed blob);
   - デ ッ シ ョ ン ("decision" katakana — 0 in committed blob; the register's
     verdict word is 判定 U+5224 U+5B9A x111).
   RULE: before the first build, run the phantom presence gate (log.count>0
   over committed wiki/log.md blob) on EVERY non-trivial content word AND
   predicate token — verbs included — not just rare kanji. A 0-count token is
   swapped to a committed synonym (新着→新規受信, decision→判定, cooled→dropped);
   never ship it green on val==expect. Copy the committed shape via a live
   regex probe (the 新規受信なし line settled s3 in one probe).

2. VERIFY/GOOD-ASSERT CHECK-SIDE TYPED-CJK LEAK (11h(iii)/10-26 family, NEW
   site: the in-build-script GOOD list, not only the post-commit verify). A
   GOOD membership check literal typed as raw CJK (I wrote the 受信 check as
   the wrong-homoglyph pair) false-FAILED on a CLEAN written file — the FAIL
   was the check side, the file was perfect. RULE: build EVERY check word
   (deny AND good, in-build and post-commit) via chr(0x....) HEX-INT literals
   copied from a live codepoint dump — never a typed CJK literal. On any GOOD
   "missing" assert, dump the written file's codepoints FIRST: the file is
   usually clean and the check literal is the wrong-homoglyph recall.

Protocol wins to keep: ascii-decl guard held (no raw-CJK death this run —
comments pure ASCII), deny list + surrogate/octal pre-greps all green, cp()-
derived expects caught the expect-side typos (the U+898F 規 family). Budget
was 3 build rounds (2 phantom swaps + 1 check-side fix), 0 delivered rounds.

## 2026-12-11 run (run_id 20261211T070006Z, log-only commit b626cbf + collect ff57017)

Case-(a) parse-only no-op (pre-run ok=false, injected ## Response JSON intact with
decisions=[]). 394-byte collect boilerplate, checkpoint ok:true, latest digest
2026-12-09 (debf9866, Pat Gelsinger interview, processed 2026-12-10). Catch-up
collect commit ff57017 staged that digest + 13 multi-URL Substack raws from the
2026-12-10 wave; log entry b626cbf. Zero wiki page edits.

Fingerprints:

1. TRIAGE-FORM PROBE DECISION: committed log.md carries  (short, x9) and
    (long, x93) - the short form is the established variant in
   newsletter-triage entry HEADERS/body (12-03, 12-04, 11-27 exemplars), so the
   entry used the short form deliberately (4th gate = grep the WORD in committed
   log.md; file-wide frequency alone would have picked wrong here). Gate asserts
   pinned BOTH: good short count>=1 AND long-form count==0 in the region.
2. Dead-token guard: first builder draft carried two dead tokens (CHK placeholder
   expression, TORI unused) - removed before first run per the 11-13 rule; also
   dropped unused HONBU/SAIZE tokens mid-build after editing bullets.
3. First-build katakana all converged via probe-verified int tuples (NL with
   derived NL_BAD count==0, NOOP long-O form, CAND double-DE + single-DE bad
   assert, BOIL, DIJ). Zero fix rounds.
4. Flow read after machine gates confirmed grammar/word order clean.
5. Append-only invariant git diff grep -c '^-[^-]' == 0; pipe-prefix invariant
   over region; CN deny (U+6536/7EE7/5BF9/9F48/8282/67E5/5B9E/7684/5148/5FDC/7741)
   clean over region.

## 2026-12-20 run (run_id 20261220T070011Z, zero repo writes, full detail in references/nl-empty-2026-12-20.md)

Clean case-a no-op: 394-byte collect boilerplate, no 2026-12-20 digest (latest
committed digest 2026-12-18), decisions [], strict JSON delivered. 5 build rounds,
0 delivered defects. NEW CLASSES (see the dated register for the converged S1-S4
shape to copy next run):

1. PHANTOM-FRAME CLASS: individually-attested tokens can form a 0-count COMBO —
   the 12-18 register's 「no-opとして確認」 frame (U+3068 U+3057 U+3066 +
   U+30AB U+30AF U+30CB,0x30F3) probed count=0 in the committed blob. Presence-gate
   multi-token frames/collocations reused from prior registers, not just tokens;
   on 0, drop the frame (converged: 「no-opで」 + ten-mark).
2. DENY ASSERTS MUST PRINT THE HIT before asserting (`if d in summary: print(...)`
   + codepoints) — a blind deny death cost rounds; the hit was the phantom frame
   from (1), i.e. real signal caught cheaply once it prints.
3. BLOB-WIDE single-DE カンデデート deny is OVER-STRICT (legit word elsewhere in
   log.md — recollect family); scope it to the composed summary region only.
4. Attested S4 predicate stack (probed): 変更なし x15, アップデートなし x3,
   決定なし x1, 新規情報なし x24; deshita x0 (plain-form nashi only), 「全決定」 x0
   and 「収集なし」 x0 are PHANTOMS — 12-18's S3 「全決定なし」 shape is REJECTED.
5. ZERO-BURYUMU = U+30BC U+30ED U+30DC U+30EA U+30E5 U+30FC U+30E0 (U+30DC, NOT
   U+30D0) -- hand-typed U+30D0 died the pre-build gate as the 12-13 register warned.

## 2026-12-21 run (run_id 20261221T070026Z, zero repo writes, full detail in repo copy newsletter-empty-day-learnings.md)

Clean case-a no-op: 394-byte collect boilerplate, no 2026-12-21 digest (latest
committed digest 2026-12-18 Nvidia-stock 7322dc51), decisions [], strict JSON.
~7 fix rounds, 0 delivered. NEW CLASSES:
1. TRIPLE-PARTICLE: KONO (this) shipped as U+3053 U+306E U+306E (ko-ni-no, 3 chars)
   vs correct U+3053 U+306E (2). The no-no deny (U+306E U+306E) is a TRUE positive
   here -- keep it active, dump the written string, never delete the deny to
   silence an assert.
2. ASCII-SLUG-FOR-CJK-PHANTOM: katakana 'collect file' is 0-count in blob; the
   committed 12-20 entry writes it as ASCII 'collect file'. Fall back to the ASCII
   term when a katakana transliteration of an English tech token is 0-count.
3. DENY LITERAL IS A RECALL SITE: mis-typed a deny as U+30CE U+30CE (katakana
   no-no) vs U+306E U+306E (hiragana) -- burned rounds; dump written string first.
4. PHANTOM FRAME 'today-wa-kettei-nashi' (0-count) rejected; converged S1-S4
   shape now in the repo register -- copy it, re-derive tokens via U() INT tuples
   + presence-gate on 'git show HEAD:wiki/log.md'.
5. kettei (decision) = JP U+6C7A U+5B9A; CN U+51B3 is a 0-count deny (11-05 rule).
6. execute_code BLOCKED in cron -- rebuild scripts via write_file/patch, not loops.

