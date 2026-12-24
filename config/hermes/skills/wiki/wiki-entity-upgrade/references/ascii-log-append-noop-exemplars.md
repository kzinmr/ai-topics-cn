# Newsletter-triage no-op run exemplars

## Fingerprint checklist (case-(a) empty-queue no-op — run these BEFORE writing anything)

1. `## Response` in the output_path file holds a parseable ```json block with
   `decisions: []` and `checkpoint_run_id` -> case-(a), honor as work queue.
   (If `## Response` is empty / HTTP 5xx body -> case-(b): collect-only or
   [SILENT] per job type, NEVER invent decisions.)
2. Collect file `~/.hermes/cron/data/newsletter/newsletter_collect_<run_id>.json`
   is the 394-byte boilerplate (ok:true, processed/skipped empty).
3. `ls -t inbox/newsletters/ | head` — newest digest predates today AND is
   already committed (`git log -- <digest-path>`).
4. `find inbox/newsletters wiki/raw/articles -newermt <today> -type f` -> empty.
5. `git status --short -- inbox/newsletters wiki/raw/articles` — no `??` strays
   (if strays exist and no `inbox: newsletter collect` commit covers them,
   do the catch-up collect commit FIRST — see counter-example 2026-10-07).
6. `git log --oneline -5` — no today's newsletter ingest commit yet; a same-day
   trending commit is NOT a collect stray (different timer, fires ~1h apart).

All six pass -> the entire run is: log.md no-op entry + [SKIP] record + single
narrow log.md-only commit. Do not read triage_latest.json, do not crawl inbox.

## Worked instance: 2026-10-29, run_id 20261029T070059Z (24th isomorphic)

- Pre-run script: `ok:false, "failed to parse JSON response"` — red herring;
  `## Response` held clean empty-queue JSON (case-a).
- Checklist: collect 394-byte OK, latest digest 2026-10-23 (f2253083, committed)
  OK, -newermt empty OK, git status zero strays OK, today's trending commits
  (6ba4c66, f7b92c1) from earlier wave — not strays OK.
- log.md append: ASCII-frame script, `|`-prefixed lines, `|-\u3000` bullets,
  run_id header `|## [2026-10-29] newsletter-triage | shelley-newsletter-triage.timer`.
- Defect round 1 (3 defects, one fix script): stray U+6D2A tail after the
  COMMITZUMI token, `commit.` stray period, missing space before particle DE.
- Defect round 2: U+6B20+U+7559 (a valid-looking but nonexistent word) ->
  U+6EDE U+7559 (churyu/tairyu) — caught only by the flow read.
- Commit afe5bf2 (log.md only, 0 deletion lines) + [SKIP] record appended to
  the output file with its own 2-round fix.

## Failure modes that cost rounds THIS run (memorize)

| Mode | Symptom | Prevention |
|------|---------|------------|
| `r"...\u30d0..."` raw-string grab pattern | `AssertionError: grab failed` though token present | single-backslash `\uXXXX`, NO r-prefix, in regex patterns |
| CJK char in script IDENTIFIER | `SyntaxError: encoding problem: ascii` at launch | pre-run scan every line for ord>127 incl. identifiers |
| `git checkout -- wiki/log.md` before fix script | fix dies on `rfind(HEAD)` — own uncommitted entry wiped | re-run append.py && fix.py; checkout only for sibling damage |
| Double-defect token (dup char + homoglyph) | partial fix leaves the homoglyph, passes 2nd tail read | fix the WHOLE token in one extracted-string replace, re-probe per-char hex |

## Isomorphic-instance lineage (latest)

10-22 b0cd299, 10-23 008b438, 10-24 27ef876 (case-b 503 variant),
10-25 32703b8, 10-27, 10-28 aed54bd (23rd), 10-29 afe5bf2 (24th).
The 394-byte collect file + latest-digest-2026-10-23 + zero-strays triple is
the standing zero-mail-day fingerprint.

## 2026-11-03 (run_id 20261103T070056Z) - 29th isomorphic empty-queue no-op

Case-(a): pre-run ok:false parse-only, ## Response JSON intact with decisions: []. Collect file 394-byte boilerplate, no new digest since 2026-10-23, -newermt 2026-11-03 and git status both zero strays, trending job fired earlier same day (520b7a1). ASCII-frame log append with chr()-tuple katakana + denylist + good-tuple asserts + flow read.

NEW leak fingerprint - valid-but-wrong HIRAGANA word via wrong tuple: the tsuzuku counter/particle word shipped in a wrong 3-char hiragana form (tsu+gi instead of i+go+to) - all valid hiragana, invisible to the CN denylist, caught by the tail prose read. This extends the 10-25 katakana-shortening family to hiragana: build hiragana counter/particle words via full chr() tuples with a per-char unicodedata.name() dump. Also leaked: a copula splice (extra copula tail appended after a nashi phrase) and the completed/sumi kanji U+6E08 mis-shipped as the rare water-name kanji U+6E1F - all three fixed in one probe+fix round (within the 2-round budget), then the flow read flagged awkward spacing, cleaned by one final full-line patch quote. Grab-of-committed-form failed because the previous (11-02) entry carried no such token - probe grab targets for existence before relying on copy-derivation. Converged: log-only narrow commit 28b11fd, [SKIP] record appended to output_path file. Sibling dirty working tree carried 09-04-era v2ex files unrelated to this run - left alone.

## 2026-11-24 — run_id 20261124T071330Z (35th isomorphic empty-queue no-op, log-only commit 4f5efb4)

**Case**: case-(a) parse-only — pre-run `ok:false` but `## Response` held intact empty-decisions JSON. Collect 394-byte boilerplate, latest digest 2026-11-20 (e76ef742, committed 43b9e0f), `find -newermt` + `git status` zero strays, trending fired earlier same day (dc321a0). No catch-up collect needed.

**FIRST REAL NEW-LEXICON PROBE REJECTION**: the no-op katakana word is NOT in the skill's inline hex lexicon. A recall-built tuple emitted the short-vowel-with-イ form (NO U+30CE + イ U+30A4 + ō U+30FC + オ U+30DA …) — count 0 across committed log.md. The 4th gate (grep the WORD in committed log.md, take the committed variant) caught it pre-append: canonical committed form is the long-Ō-NO-オ form U+30CE U+30FC U+30AA U+30DA U+30EC U+30FC U+30B7 U+30E7 U+30F3 (×22). RULE: probe-REJECT → consult corpus, never emit the un-vetted tuple; katakana long-vowel + small-kana insertion is the dominant phantom-token class.

**TOKEN-WISE GATES ARE WORD-ORDER-BLIND**: initial build passed good-tuple counts, CN denylist, and the CJK inventory dump — yet the last line spliced tokens into an incoherent order (news-leader + candidate + triage where triage was the verb). Machine gates verify each token is a valid committed word; ONLY the flowing-prose read validates sentence grammar. Keep the ASCII frame as the grammatical backbone and splice CJK tokens as single noun/modifier units.

**FIX BUDGET COVERS GRAMMAR, NOT ONLY TYPOS**: both ≤2 fix rounds were spent re-ordering one line (round 1 word order, round 2 inverted modifier → explicit ASCII "take" for the empty-decisions meaning). Committed within budget. [SKIP] record to output_path needed one extra 1-round fix (dropped なし particle) — budget is per target file.

## 2026-11-04 (run_id 20261104T070031Z) - 30th isomorphic empty-queue no-op

Case-(a): pre-run ok:false parse-only, ## Response JSON intact with decisions: [].
Collect file 394-byte boilerplate, no new digest since 2026-10-23, -newermt
2026-11-04 and git status both zero strays, trending job fired earlier same day
(ebd1919 + f54f439 + eb0ae18). ASCII-frame log append via repo ascii-log-append.py
+ chr()-tuple katakana + CN-denylist + CJK inventory + flow read.

NEW leak fingerprint (first occurrence on the INGEST-side log; same family as the
10-19/10-10 report-side leaks): NEWSLETTER shipped NE-first (U+30CD where NI
U+30CB intended) in the second bullet. The CN-denylist scan AND the CJK inventory
both passed CLEAN (NE is a legitimate katakana char) and the tail prose read read
plausibly; caught only by the per-token good-tuple assert
region.count(T(0x30CB,0x30E5,0x30FC,0x30B9,0x30EC,0x30BF,0x30FC))==1 run over the
WRITTEN region. CONVERGENCE RULE: good-tuple presence asserts over the appended
region are mandatory for EVERY katakana word in ingest-side log appends too, not
just report-side JSON builds -- immediately post-append, before the flow read.
Scoped replace caution: the same NE-first word has 3 prior occurrences in
committed log.md history (good:bad tuple counts 25:3 file-wide) -- never do a
file-wide replace; anchor via s.rfind(run_id) and repair the tail region only.

Converged in 1 fix round (extracted-string replace, chr()-built bad/good tuples,
assert count==1 on bad then 0 after): log-only narrow commit 482b61e (append-only
invariant git diff ^-[^-] == 0, marker grep count 1) + [SKIP] record appended to
the output_path file (converged first try, zero fix rounds).

SECOND leak this run (the residual vector is now HIRAGANA, not katakana): the [SKIP] record shipped a 4-char hiragana lead-word token with a trailing U+3044 where U+304D was intended (valid-but-wrong hiragana word). The CN-denylist, the CJK inventory AND the first prose read all passed; caught only by the SECOND flow read. Fix: 1 round via probe (per-char hex + unicodedata.name) -> extracted-string replace with a chr()-built good tuple. Skill-patch bullet then added to log.md (commit 6f3e53b).

NOTE on the fix-round itself: while writing the skill-patch bullet I leaked FIVE more valid-but-wrong tokens in that SAME bullet (a loanword shortening for "round", a wrong katakana for "pattern", a katakana-mixed rendering of the hiragana word, plus a duplicated append from two scripts racing the same file). Recovery path that WORKED: git checkout -- the file (only the uncommitted fix-round bullet was lost, not the prior committed entry), then re-append via an ASCII-frame script whose hiragana tokens are grabbed from the committed log.md (grab() helper) rather than typed. NEW TOOL: scripts/skip_record_builder.py -- copy-derives NEWSLETTER/CANDIDATE/BOILERPLATE/NOOP/RECORD/HIRAGANA/MICHIBIKI from the committed log.md tail via single-backslash grab() patterns, appends the [SKIP] record, runs per-token good-tuple + CN-denylist asserts over the written region, prints the tail repr for the flow read. RULE: every katakana AND hiragana token in a build script must be (a) copied from a committed ancestor via grab() or (b) chr()-tuple built with a unicodedata.name() printout, NEVER typed directly, including inside comment/explanation text.


## 2026-11-10 (run_id 20261110T070035Z) - 31st isomorphic empty-queue no-op

Case-(a): pre-run ok:false parse-only, output-file tail `## Response` JSON intact
with decisions: [], candidate_count=0, checkpoint ok=true. 394-byte collect
boilerplate; Maildir empty; trending job already committed (2eac622).

NEW variant this run: prior-wave untracked strays (second occurrence of the
10-07/10-14 counter-example) -- Tech Taiwan 2026-11-06 digest 70feb9df (Mark Liu
TSMC US capacity) + 6 raw (multi-URL Substack dupes, fetched_at 2026-11-07) sat
untracked because the 11-05 collect commit (33d3c1e) covered only the 11-05
MediaTek EMIB-T digest. Catch-up `inbox: newsletter collect 2026-11-10` (858faed)
+ no-op log entry, two-commit discipline.

NEW build-script corruption class: the ascii-log-append.py lines JSON was written
with DOUBLE-escaped \\uXXXX, so json.load emitted LITERAL backslash-u text into
log.md -- all 11 good-tuple asserts fired count=0 simultaneously (the corruption
signature: uniform count=0 across every token, vs typos which fail one or two),
while the CN-denylist/inventory passed VACUOUSLY (no CJK present at all).
Recovery in 1 round: /tmp decode script scoped to find(marker)..find("\n",
find(next-bullet-anchor)), pre-check on escape-form tokens, re.sub(r"\\u([0-9a-fA-F]{4})")
decode over the region only, re-assert decoded tuples, no residue. THEN the usual
valid-but-wrong-word class appeared in the decoded text (3 tokens: wrong kanji
for the operator word, truncated verb, wrong two-kanji compound for "this run")
-- all caught by tail prose read, fixed in 1 chr()-tuple extracted-string round.
Total 2 fix rounds on log.md, within budget. Log-only commit 2983932, append-only
invariant 0 deletions, [SKIP] record appended to the cron output file (ASCII-only,
converged first try). RULE: after ANY ascii-log-append.py run, the good-tuple
assert is the FIRST gate -- uniform count=0 across all tokens means the lines
JSON was double-escaped; write single-backslash \\uXXXX escapes (valid JSON) or
copy-derived literals, never \\\\u.

## 2026-11-27 (run_id 20261127T070025Z, 37th isomorphic empty-queue no-op, case-(a) parse-only)

- pre-run ok:false parse-only; ## Response held intact empty-queue JSON = case-(a).
- collect 394-byte boilerplate; latest digest 2026-11-24 (16f1d970) committed 7fb37b0; -newermt + git status zero strays (prior-wave catch-up 7fb37b0 already covered them).
- NEW-LEXICON PROBE rejected the hand-built katakana 'sudu-no' (count 0 in committed corpus) -> romaji '(sudu)' fallback shipped; fix round 1 removed the parenthetical because committed hiragana SUMI (U+3059 U+307F) already sat before it = composition redundancy machine gates cannot see (token-wise), flow-read only.
- builder v1 carried a lone katakana in an assert MESSAGE string -> SyntaxError: encoding problem: ascii. Message/COMMENT strings count as non-ascii sources same as identifiers; recovery = ord>127 line-dump scan script, never hand-edit the dying builder.
- commits: log-only 040df38 (append-only invariant 0 deletions, push clean); [SKIP] record first-try to output_path; exemplar append converged first-try.

## 2026-11-30 (run_id 20261130T070023Z)

- Case-(a) empty-queue ノーオペレーション (カンデデート 0) + catch-up collect (37th isomorphic family instance).
- Builder: pure-ASCII int-tuple script, reference lexicon grabbed from the committed 2026-11-27 entry via disk-read count asserts; PAGE token (U+30DA U+30FC U+30B8) was absent from the 11-27 reference REGION, so grab() needed a file-wide fallback source (extend grab(tok, desc, source=s) - a region-scoped grab fails on tokens the anchor entry happens not to use).
- Flow-read catch: the first build shipped a code-mixing defect - one bullet mixed an English verb frame with the 保存すみ pair. Machine gates (good-tuple, CN-denylist, katakana inventory) were ALL green - same token-wise blindness as the 11-24 grammar class. Grammar fix round 1: rebuild the line as an ASCII frame with the JP token pairs hoisted to sentence-initial noun position.
- Recovery pattern for a mis-worded UNCOMMITTED tail: pure-ASCII truncate script with the uncommitted-only guard (assert phrase not in `git show HEAD:wiki/log.md` output), rfind the entry header, cut, re-run the fixed builder. Never `git checkout --`.
- Catch-up collect 918016d: 2026-11-27 ダイジェスト 135d0ace (TechTaiwan, 最新) + 6 raw multi-URL duplicates, 3rd digest of the Jensen-Huang chain; 保存 log b287420, append-only invariant 0 deletions; [SKIP] record first-try to output_path.
- Same-day morning 確認 (検証): trending (f2a8202) and active-crawl (5144d1c) fired earlier, so the 07:00 wave is not collect strays; the standing techtaiwan raw fetched_at touch (0674ce3b) left alone.

## 2026-12-04 (run_id 20261204T070042Z, 37th isomorphic empty-queue no-op, log-only commit 7ba79a2)

- case-(a) parse-only failure (pre-run ok=false), ## Response JSON intact with decisions=[], checkpoint empty queue honored. 394-byte collect boilerplate, latest digest 2026-11-27 (135d0ace) committed, -newermt + git status zero collect strays, trending fired earlier same day (f2c79f2), standing techtaiwan raw 0674ce3b fetched_at touch left alone.
- NEW leak class in the FIX round (11-26 class (1) recurrence on the skip-record line): the hand-typed short no-op katakana form (NI-inserted two-mora variant, i.e. the ノイーオペレーション shape) leaked in one build and the FIRST repair re-leaked the identical BAD form on its right side, so the fixed file still failed the good-tuple gate while every token rendered plausibly. CONVERGENCE: repair sides must BOTH come from chr()-int tuples verified against committed log.md counts (the committed ノーオペレーション is x32; the BAD variant is x0 file-wide, so the corpus probe is the arbiter, never recall).
- Builder convergence unchanged: pure-ASCII hex codepoint table (no CJK byte in script source), tokens pre-probed with s.count(tok) over committed log.md (カンデデート double-DE form x23 committed taken per 4th gate), good-tuple>=1 + derived-bad-form==0 + pipe-prefix + CN-denylist + append-only 0-deletions over the rfind-scoped region, then tail prose read. [SKIP] record first-try to output_path.

## 2026-12-06 ingest no-op (run_id 20261206T071250Z, 38th isomorphic)

Case-(a) parse-only (pre-run ok:false, ## Response intact empty-queue JSON, checkpoint
20261206T070035Z ok:true, candidate_count 0, 394-byte collect boilerplate). Catch-up
collect companion: prior 2026-12-05 wave's Tech Taiwan Ren-Zhengfei/Huawei digest
d1cbe841 + 5 multi-URL Substack raws sat untracked -> staged as its own collect commit
(9edd820) before the log-only no-op commit (f94c3ac), two-commit discipline.

NEW FINGERPRINT - placeholder-assignment chain in the builder: TORIKOMI was written as
three sequential "placeholder, replaced below" reassignments; the LAST one (kanji + four
repeated U+307F) shipped 0x307F x4 into the entry, rendering as garbage reduplication
that a token-wise gate cannot see (each kana valid+committed). The good-tuple assert only
saved it because the bogus tuple was defined but the entry line used it verbatim - the
dead-token guard would have fired had I dropped the line. RULE: no placeholder chains;
define each lexicon token exactly once from a probed int tuple. Recovery was the standard
grab-from-committed-text + scoped replace round (GOOD=0x30B3 0x30EC 0x30AF 0x30C8, the
committed katakana collect form, copied live from a prior "collect side zero strays"
line), 1 fix round, within budget.

Second small catch: the [SKIP]-record idempotency guard `if "[SKIP]" in s` false-fired on
the pre-run file because the INJECTED SKILL BODY itself mentions [SKIP] - guard must
anchor on the record's unique header form, never a bare token.

Lexicon probes this run (committed log.md counts): TRIAGE-long x83 vs short x9 (take
long), NOOP long-O form x33 vs NI-phantom x0, CAND double-DE x24 vs single-DE x1,
BOIL x21, SHINDIG spaced x8, katakana-collect x2 (torikomi kanji+kana hybrid x0 -
rejected pre-build per probe-REJECT rule). Flow read caught nothing else; append-only
invariant 0 deletions both commits.

## 2026-12-08 ingest no-op (run_id 20261208T070045Z, 39th isomorphic)

Case-(a) parse-only (pre-run ok:false, ## Response intact empty-queue JSON, checkpoint
20261208T070045Z ok:true, candidate_count 0, 394-byte collect boilerplate). Register
commit 793a325 had already landed pre-session; zero repo writes this run (no log/index
edits per 10-19 no-op exemplar; [SKIP] record appended to output_path only).

Four leak classes, all caught pre-delivery (3 repair rounds, within budget):
1. bare kanji typed into an ascii-declared builder line (件) -> SyntaxError encoding
   problem: ascii; ord>127 line-dump scan BEFORE executing.
2. 取り込み shipped as katakana-hybrid 取りコみ (U+30B3) - good-tuple passed vacuously
   (build asserted its own wrong tuple); only the committed-HEAD corpus probe + flow
   read caught it. Committed authority: 取り込み U+53D6 U+308A U+8FBC U+307F x7.
3. ニュースレター shipped with an extra tsu (ニュースレッター, count 0) - committed
   canonical is no-tsu x13; derived-bad-form count==0 assert caught it. Count the BARE
   word in corpus probes, not prefix-joined Counter hits.
4. English-copula + valid-but-wrong-word grammar defect: "チェックポイント is 整形"
   (整形 x11 committed as a different concept) - all machine gates green, flow-read
   only; fixed to ASCII frame + committed 正常 (U+6B63 U+5E38 x12) parenthetical.
Full section: references/ascii-log-append-noop-exemplars-2026-12-08.md.


## 2026-12-14 newsletter-triage no-op (run_id 20261214T070051Z, case-(a) empty queue + catch-up collect)

Commits: catch-up collect 7308eeb + log-only eab7ae1. Isomorphic family instance:
pre-run ok=false parse-only, ## Response JSON intact, decisions=[], candidate_count=0,
394-byte collect boilerplate, latest digest 2026-12-11 (38d2ddf7, AI-bubble/Stargate,
processed 2026-12-12 - two consecutive empty days). NEW variant: the prior wave's
2026-12-12 collection (digest 38d2ddf7 + 5 multi-URL Substack raws) sat untracked ->
two-commit shape (collect first, log-only second); standing techtaiwan 0674ce3b raw
fetched_at touch left alone.

NEW LEAK FINGERPRINTS this run:
1. NEWSLEADER double-phantom (the word is in NO inline lexicon): the FIRST build
   shipped the long-U variant (U+30CB U+30E5 U+30FC U+30B9 U+30EC U+30BF U+30FC family, minority variant) AND the build
   script's deny tuple WAS that same minority form, so the good/bad asserts were
   self-agreeing (bad==0 vacuous, good==1 matched the wrong variant). The 2nd build
   dropped the long-U (NU-form, corpus x1 - itself a committed historical leak form)
   and again passed every machine gate. CONVERGENCE: for katakana words absent from
   the inline table, run the corpus Counter dump FIRST - re.finditer katakana-word
   regex over the HEAD blob, filter by a middle segment, print int tuples + counts -
   and take the MAXIMUM-count variant. The good tuple must be copy-derived from the
   dump's winning int tuple; derive bad tuples from the good one by single-char
   mutation, never from recall in parallel. Cost: truncate + rebuild + 1 repair
   round (extracted replace, both sides int-tuples, HEAD-blob uncommitted-only
   guard) = 2 rounds, within budget.
2. TOKEN-COMPOSITION SPACE: 未取得 + space + 本文 shipped where the
   committed phrase is the UNSPACED 5-kanji form 未取得本文 (attested x5 in HEAD);
   both per-token asserts passed because each part is individually committed. Put the
   FULL committed phrase in the good-tuple list, not just its parts - only the
   whole-phrase tuple and the flow-read catch spacing defects.
3. log_append_verify.py BAD list contains U+672C, so any entry legitimately using
   本文 (body) trips scripted VERIFY FAIL on a CLEAN entry. The deny targets
   standalone CN leaks; on a hit dump +-8 chars of context and only repair when the
   char sits in prose where a CN form was actually leaked.

# 2026-12-24 — run_id 20261224T070057Z (case-a empty-queue no-op)

Thirty-second isomorphic empty-queue no-op. Pre-run parser `ok:false` (failed to parse
JSON response) but `## Response` held the intact empty-queue JSON (`decisions: []`,
processed_count 0) = case-(a) parse-only recovery. Checkpoint ok:true,
candidate_count 0; collect file 394-byte boilerplate; latest digest 2026-12-18
(7322dc51) already committed; `-newermt 2026-12-24` zero new files; only working-tree
change was the standing techtaiwan raw fetched_at touch (left alone). Trending job had
already fired earlier the same day (c0485b3).

## Build outcome

- log.md append: ascii-log-append.py + grab/copy-derive (BOILER/TRIAGE/NOOP/KYOU/
  SHINKY/SHUUCHOU/ZENNOU from the committed 2026-12-23 entry) + chr()-tuples for the
  rest (ダイジェスト, ゼロボリューム, また, 最新, fullwidth parens). CN-denylist clean,
  marker grep 1, append-only invariant 0 deletions, flow read clean. ZERO typo-fix
  rounds. Log-only narrow commit a1ce386.
- [SKIP] record to output_path: same grab+tuple protocol, per-token good-tuple asserts
  over the written region + CN-denylist + pipe-prefix + fullwidth-paren balance —
  ALL GATES PASS first try.

## New fingerprint this run

**Dead unused token caught by the pre-write presence gate (11-13 rule RE-CONFIRMED,
now in the builder not post-append)**: NL (ニュースレター) and CAND (カンデデート)
were built via T() but referenced by NO line — the entry's header carries the
newsletter word in ASCII framing and "0 candidates" uses ASCII, so the tokens were
orphan constants. The pre-write sanity loop `assert tok in joined` (run BEFORE writing
the lines JSON) fired `token missing from entry` and the append never ran with dead
tokens. This is the cheaper sibling of the 11-13 post-append `missing good tuple`
failure: fold the presence check INTO the builder (iterate the token list against
`"\n".join(L)`) and delete orphans instead of post-hoc debugging. Guard also caught a
NameError when the list was edited — keep the token list and the constant definitions
in the same edit.

**Grab miss → tuple fallback pattern**: 最新 was absent from the 12-23 ref window
(grab assert fired `grab failed: saishu`); recovery was a one-shot probe script
printing per-token found/MISSING over the ref region, then switching the miss to a
chr()-tuple. Also: fullwidth parens are structural, not lexical — build them as
T(0xFF08)/T(0xFF09) wrapped around a grabbed inner token instead of grabbing the
whole （なし） compound (grab missed it because the committed form uses a different
inner word spacing).

No skill patches were needed this run (no wiki body edits, no new pitfalls beyond the
two above, both already covered by prior extensions). No collect strays → no collect
commit. Report emitted normally (not [SILENT]) — case-a no-op with a fresh log entry.
