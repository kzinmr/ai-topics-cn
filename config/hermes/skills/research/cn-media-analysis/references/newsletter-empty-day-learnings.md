# Strict-JSON Newsletter Empty-Day No-Op — Per-Run Learnings Register

Append-only. Newest dated section at the bottom. Append via ASCII /tmp script with
`io.open(path,'a')` + double-append guard ONLY — never write_file/skill_manage write_file
on append-only files (whole-file overwrite incident class, 2026-10-16 / 2026-10-21).

## 2026-11-01 — run_id 20261101T070037Z (empty-day no-op, clean delivery)

Facts verified pre-run (the contracted two-point check):
- `wc -c ~/.hermes/cron/data/newsletter/newsletter_collect_20261101T070037Z.json` == 394 (boilerplate variant).
- `ls -t ~/ai-topics-cn/inbox/newsletters/ | head` latest = 2026-10-23 — no new digest.
Outcome: case-a no-op, decisions=[], processed_count=0, no repo writes, no commit.

New leak classes this run (all in the EXPECT side or fix-script hygiene, vals clean):

1. SERIAL hiragana-expect-typed-as-katakana (the dominant class for this run type).
   All four whole-sentence put() asserts fired because hiragana copula tails were
   hand-typed from recall in katakana codepoints:
   - でした = U+3067 U+3057 U+305F — I typed U+30C7 U+30B7 U+30BF (t-ta confusion:
     した U+3057 U+305F shipped as U+30B7 U+30BF, a valid katakana シタ string).
   - です = U+3067 U+3059 — same class.
   - ノーオペレーション: U+30DA Pe — typed U+30D4 Pi (valid-katakana, tuple-blind).
   The vals were PERFECT every time (pitfall 11e(i), serial mutation). The run burned
   4 rounds fixing expects one-per-sentence before changing strategy.
   RULE: on the SECOND serial expect assert, stop the one-by-one whack-a-mole. Apply
   the 11i(i) one-pass `re.sub(r'U\+[0-9a-fA-F]{4}', lambda m: m.group(0).upper())`
   normalization over the whole script text, and re-derive every recurring hiragana
   copula expect (でした/です/の/は) from a committed whole-SENTENCE sample, never
   single-char recall.

2. FIX scripts are also ascii-coded. The /tmp fix scripts themselves declared
   `# -*- coding: ascii -*-` and died with `SyntaxError: encoding problem: ascii`
   when I put raw CJK in their comments and comparison literals. The template caveat
   (build script must be 100% ASCII) applies EQUALLY to every fix/patch/rebuild script
   touching it. Keep fix scripts ASCII-only: all CJK as \uXXXX, comments in ASCII.

3. execute_code is BLOCKED outright in cron mode (approvals gate, "Cron jobs run
   without a user present to approve"). Plan terminal-only from the start.

4. ASCII-slug swap worked: candidate (U+0063.. literal) + は + 0件でした dodged the
   カンデデート katakana leak family entirely (pitfall 11i slug rule), and flow
   readback accepted it inside the JP sentence.

Build shape that converged (reuse for next empty-day): whole-sentence put() entries
s1..s4 ONLY (no fragment composition), DUMP-first optional, uppercase-normalize
expects once pre-run, one flowing-prose read, then write JSON with
json.dumps(..., ensure_ascii=False) + surrogate pre-grep. Fix rounds budget: 1.

## 2026-11-04 run_id 20261104T070031Z (empty-day no-op, clean first-build delivery)

Facts: script JSON ok:true, candidate_count 0; collect file 394-byte boilerplate
confirmed via wc -c; last inbox/newsletters/ entry 2026-10-23 (Nvidia/Samsung) --
no new digest. Case-a no-op: emitted contracted JSON directly (decisions [],
processed_count 0), no read of triage_latest.json, no repo writes, no commit.

Build shape: reused the converged s1..s4 whole-sentence put() pattern from the
2026-11-03 section. Defects: (1) first build attempt died with SyntaxError:
encoding problem: ascii because raw CJK separators were typed directly instead
of via put() keys -- the ascii declaration is a FEATURE that force-catches raw
CJK (11m(5) rule, new instance). (2) A malformed put() call (copy-paste leftover
with a duplicated arg) fired its own assert before first execution -- fixed,
second build delivered clean. Zero post-delivery rounds.

Register additions confirmed this run:
- Whole-sentence put() entries + expects copy-derived from the canonical
  katakana tuples in the SKILL.md 10-23 bullet caught everything pre-run.
  Budget 0-1 fix rounds held (0 needed after the two pre-run guards fired).
- Summary copula shape 'run_id ... no-op ' + copula-deshta + full-stop reads
  acceptably in flow (validated by readback, no particle gap observed).
- Deny asserts (toraiaru / no-o-pa / dejisuto variant / boirapureeto variant /
  no-no / de-desu / de-deshita / to-to-shite / nakatta-deshita) + surrogate
  pre-grep + octal pre-grep all green on the written JSON.

Delivered JSON verbatim from /tmp/newsletter_report_20261104T070031Z.json.
## 2026-11-05 run_id 20261105T070012Z (empty-day no-op, DELIVERED CLEAN after a rare-kanji expect-side fix cascade)

Facts: script JSON ok:true, candidate_count 0; collect file 394-byte boilerplate (wc -c); last inbox/newsletters/ entry 2026-10-23 -- no new digest. Case-a no-op: contracted JSON, decisions [], no repo writes, no commit.

New leak class (expect-side, val-clean every round): hand-recalled rare-kanji expect U+8987 for shinki. The assert fired every round (got U+8987 vs hand-typed expect), and THREE successive fix rounds re-typed U+8987 from visual memory (patch tool and /tmp replace both) -- expect side stayed identically wrong while the val was always perfect (11e(i) family, rare-kanji mutation).
RULES: (a) a recurring lexicon word that is rare-kanji (shinki/REGUI class) must have its expect cp()-derived from the val expression (_v=...; _e=" ".join("U+%04X"%ord(c) for c in _v); put(k,_v,_e)) -- the expect literal itself is a recall event; (b) when the SAME assert fires identically 2+ times, stop re-typing and live-probe a committed sample: git show HEAD:wiki/log.md blob, regex U+65B0 + one CJK char -> U+898F x329 was the answer in one probe; (c) unicodedata.name() on the suspect cp returns CJK-UNIFIED-IDEOGRAPH-XXXX (no semantic hint) -- it cannot adjudicate rare kanji; only a committed-text sample can; (d) ascii-decl guard fired 3 more times on raw CJK inside FIX-script comments (11m(5) class persists); (e) a regex strip-patch on the build script also ate the adjacent "summary =" line -- after any strip, re-grep dependent lines before rerunning.
Final summary_ja verified clean: 4 sentences, deny list green, surrogate/octal pre-grep green, flow readback green.


## 2026-11-09 (run_id 20261109T070021Z, clean no-op, 3 fix rounds)

Empty-mail day confirmed: collect file 394-byte boilerplate, inbox/newsletters
latest = 2026-11-06, candidates [] with _checkpoint.ok true. Contracted JSON
(decisions [], processed_count 0) emitted, no repo writes.

NEW LEAK CLASS -- corrupted COMPOUND lexicon key poisons every prefix site:
put("nl", <7-char news-letter>) shipped missing long vowel (U+30FC after U+30EC),
put("triage", <5-char tri-age>) shipped missing U+30A2. Every composition
prefixing the key (news-letter+triage, shin-ki+news-letter, triage+taishou)
inherited the corruption -- 3 shipped defects from 2 bad atoms. put() asserts
blind because expect was val (copy-of-copy). Fix: drop word-level keys for
multi-mora compounds; build WHOLE SENTENCES from single-mora U() chains
(11-04 whole-sentence rule extended: also applies to KATAKANA COMPOUNDS, not
just rare-kanji lexicon words). FLOWREAD caught all three; codepoint dump of
the WRITTEN json distinguished them from render glitches (the 10-21 page/peiji
lesson in reverse -- dump said REAL).

RECURRING: ascii coding decl died on CJK in COMMENT lines (2nd confirmation of
11-04 class) -- strip non-ASCII from comments too, scan whole file.

Deny-list additions for this report type: the short katakana forms
(tri-age-no-a, boi-la-no-longvowel-tail-splice patterns) -- codepoints in the
v5 script; assert ABSENT over the composed summary.

## 2026-11-10 run_id 20261110T070035Z (empty-day no-op, clean delivery, 1 pre-commit fix round)

Facts: script JSON ok:true, candidate_count 0; collect file 394-byte boilerplate
(wc -c); latest inbox/newsletters/ entry 2026-11-06 (TSMC) -- no new digest today.
Case-a no-op: contracted JSON emitted from /tmp file (decisions [], processed_count 0),
no triage_latest.json read, no repo writes, no commit.

NEW LEAK SITE -- rare/lookalike kanji inside a hand-composed WHOLE SENTENCE:
ikken shipped as U+4E00 U+8A72 (gai, a valid kanji) instead of U+4E00 U+4EF6 (ken).
put() asserts blind because expect was cp()-derived from the same faulty val
(phantom-lexicon class, 11-09 morning register). Caught ONLY by the mandated flow
readback before delivery; fixed with a single-token patch on the /tmp build script
(U+4EF6 landed), zero log/repo fix rounds. RULE: for counter words (iken, 1-ken)
inside whole-sentence put() entries, live-probe a committed sample of the counter
form before shipping -- the whole-sentence rule removes fragment seams but not the
kanji-recall event itself.

Everything else green on first build: s1..s4 whole sentences from single-mora U()
chains, cp()-derived expects, uppercase normalization inside put(), deny asserts
(toraiatoru / no-o-pa / dejisuto / boira / nono / copula-splice / to-to-shite /
nakattadeshita / toriaru) + CN shuu U+6536 absent + good tuples present
(news-letter 7-char, shuushuu U+53CE U+96C6, boiler-plate 8-char) + surrogate and
octal pre-greps. ascii-decl guard did NOT fire this run (comments pure ASCII).

## 2026-12-15 run (run_id 20261215T070037Z) - clean case-a no-op, 2 build rounds, 0 delivered rounds

Two-fact empty-day green: collect file 394 bytes, latest inbox/newsletters
digest 2026-12-11 (38d2ddf7, AI-bubble critique). decisions [], processed_count 0,
ZERO repo writes. Contract strict JSON (no SILENT).

New leak-birth sites this run (both caught ONLY by the mandated flow readback,
both tuple-blind - val==expect was green):

1. TOKEN-DOUBLING AT CONCAT SEAM: BYTE(U+30D0 U+30A4 U+30C8) + VER(U+30D0 U+30D0
   U+30FC...) shipped (BU+30FC)BA-BA-VERSION (double leading token). Any ASCII-
   adjacent katakana compound whose neighbor starts with the same mora must be
   flow-read at the JOIN, not just per-token.
2. COPULA-NEGATION SEMANTIC INVERSION: 'no-op de wa nakatta' (-de wa inakatta,
   'was NOT a no-op') shipped green - codepoints valid, val==expect perfect, but
   the MEANING inverted the run's own verdict. RULE: for empty-day verdict lines
   use plain affirmative copula (U+3067 U+3042 U+308B / U+3067 U+3042 U+3063 U+305F)
   and flow-read the JUDGMENT sentence for polarity, not just particles.
3. PHRASE-RECALL CLASS (11-17 counter-negation family extension): the numeral
   '00' was hand-composed as two 0x30 digits where the committed register is the
   single-digit '0' - tuple-valid but wrong phrase shape. Prefer a single digit
   for zero counts unless the committed shape proves otherwise.

Wins: chr(0x)-INT tuples only, ASCII decl (no raw CJK incl. comments), phantom
gate over git show HEAD:wiki/log.md dropped zero-glyph phantoms before build
(deshita count=0, keirei count=0 - dropped; Nashi/kekkou/pantei/zenoboryuumu
verified count>0). Single-char tuples used trailing-comma (0x306E,) form (12-13
lesson held). 2 build rounds (1 tuple-concat TypeError on int-vs-tuple + 1 flow
readback fix), 0 delivered-defect rounds.

## 2026-12-16 run_id 20261216T070053Z

- Case-(a) empty-queue no-op. Pre-run ok:false parse-only; ## Response JSON intact (decisions=[]).
- 394-byte collect boilerplate; latest digest 2026-12-11 (38d2ddf7) committed; -newermt + git status zero strays
  (2026-12-14 wave raw 5 files committed by 2026-12-15 catch-up 5197842).
- NEW leak class: bare すみ (スミ-suffix) spliced as a verb after a noun phrase -> grammar leak the good-tuple gate PASSED (token individually committed); flow read caught it.
- Fix rounds re-leaked twice (hand-built particle junk, then composition seam); converged in the 3rd repair round via live hex-dump + replace on the FULL extracted bullet line. RULE: a catch-up-done bullet should copy a committed shape (e.g. コミット 済み) instead of composing new particles.
- Log-only commit d23ed96, append-only invariant 0 deletions, [SKIP] record first-try to output_path.

## 2026-12-21 run (run_id 20261221T070026Z, zero repo writes, strict JSON, ~7 fix rounds, 0 delivered)

Two-fact empty-day green: collect file 394 bytes (wc -c), no 2026-12-21 digest
(latest committed digest 2026-12-18 Nvidia-stock 7322dc51, commit 25f8378).
decisions [], processed_count 0, no repo writes. Contract strict JSON (no SILENT).

NEW leak/verify classes this run:

1. TRIPLE-PARTICLE DEFECT (new shape of the 11-18 hiragana-recall class). The word
   KONO (this, U+3053 U+306E = ko-no, TWO chars) shipped as THREE chars
   U+3053 U+306E U+306E -- an extra trailing no. The blanket no-no deny (U+306E
   U+306E) caught it, so that deny was a TRUE positive. RULE: hiragana particles
   are recall sites; keep the no-no deny ACTIVE and let it fire on 'this' + a
   following no. Do NOT delete a deny to silence an assert -- first codepoint-dump
   the WRITTEN string; a 'this' word leaking a third mora is a real leak.

2. ASCII-SLUG-FOR-CJK-PHANTOM WORKAROUND. 'collect file' rendered in katakana
   (U+30B3 U+30EC U+30AF U+30C8 U+30D5 U+30A1 U+30A4 U+30EB) probed count=0 in the
   committed blob (PHANTOM). The committed 12-20 entry writes it as the ASCII slug
   'collect file'. RULE: when a katakana transliteration of an English tech term
   is 0-count in the blob, fall back to the ASCII term itself -- do NOT invent the
   katakana. (Proactive version of the 12-08 ASCII-paraphrase recovery.)

3. DENY-LIST ITSELF IS A LEAK SITE (reconfirmed). I twice mis-typed a deny entry
   as U+30CE U+30CE (katakana no-no) instead of U+306E U+306E (hiragana no-no). A
   deny literal is a recall event exactly like a val or good check. On any deny
   HIT, codepoint-dump the WRITTEN string before 'fixing' the build -- the HIT may
   be the deny literal being wrong. Two rounds burned on the deny-side typo here.

4. PHANTOM FRAME 'kyou-wa-kettei-nashi' (today's decision: none, 0-count). The
   12-18 register S3 'today wa kettei nashi' shape is NOT attested in the blob
   (12-20 already rejected 'zen-kettei'; this run rejects 'today wa kettei nashi'
   as a frame too). Converged 4-sentence shape that passed all gates -- copy it,
   re-derive every CJK token via U() INT tuples + presence-gate on
   'git show HEAD:wiki/log.md':
   S1 KONO-newsletter-triage-wa, checkpoint-ga-zero-buryumu-de, shin-shin-hou-nashi,
      candidate-mo-nashi,
   S2 'collect file'-wa-394-byte-no-boilerplate-de,
   S3 digest-wa-2026-12-18-ga-saishin-de,
   S4 update-nashi, wiki-change-nashi.
   (Plain-form nashi predicates only, no deshita, no ASCII comma, no CN shuu.)

5. RARE-KANJI EXPECT RECONFIRMED (11-05 rule). kettei (decision) JP form is U+6C7A
   U+5B9A (x5 in blob); the CN form U+51B3 U+5B9A is a 0-count deny. First build
   used the CN codepoint by recall and the deny fired (TRUE positive). Decision/
   decide words must be probed + built from the JP U+6C7A tuple, never recalled.

6. execute_code BLOCKED in cron (approvals gate, no user present) -- reconfirmed.
   Stripping the CJK from build-script comments (the ascii-decl SyntaxError guard)
   was done with targeted skill_manage/patch edits, not an execute_code loop. In
   cron, rebuild the whole script via write_file with pure-ASCII comments rather
   than reaching for execute_code.

7. REVIEW-TIME CLASS (the skill_manage patch tool, not the build script): a
   `skill_manage(action='patch')` whose old_string is copied from a skill_view dump
   that rendered raw CJK as \\uXXXX LITERALS can match those escapes AND store them
   literally -- silently converting a pre-existing raw-CJK line into dead
   backslash-u escape text. In this session the 12-21 build-register append silently
   corrupted the 12-20 line 5 (katakana -> literal \\u30bc...) because the patch's
   new_string carried escapes. RULE: never put CJK-bearing old/new_string into a
   skill_manage patch as \\uXXXX escapes expecting decode; the tool does NOT decode.
   Write the repair with the SAME script (ASCII) the tool already stores, or restore
   the original raw-CJK line via `git checkout -- <path>` (the register is
   git-tracked) and re-append with an ASCII /tmp io.open('a') script. After any
   skill_manage patch on a CJK file, re-skill_view the touched region and confirm
   no NEW literal \\u sequences appeared.
