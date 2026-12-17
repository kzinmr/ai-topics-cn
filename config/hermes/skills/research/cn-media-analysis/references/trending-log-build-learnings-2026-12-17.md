# trending-log build learnings 2026-12-17 (commit 38ccebd, 68th zero-volume day)

PURE-GRAB CLEAN RUN: zero shipped build defects on the first successful build
after anchor convergence.

## What worked (winning shape)
- grab() of ALL six reusable lines (period, inner, counter, newpage, cand,
  verdict) from the immediately-preceding committed entry, with per-char
  codepoint dumps of the ref region used to converge FAILED anchors instead
  of re-guessing hex digits. Three grab anchors died on first build (CJK
  anchors were mis-typed one codepoint off on disk -- ENV INT-LITERAL
  CORRUPTION family, 12-11 precedent). Convergence: dump the committed line
  as per-char hex via a standalone probe, copy the exact values into the
  anchor. Round cost: 2 (vs 3 on 12-11).
- Counter line: date-list slice between the zerovol token and the
  "ni-tsuzuki" anchor via index arithmetic, regex fullmatch validate, append
  /12-17, bump int(prev)+1. Never retype the date list (holds, since 10-25).
- inner line: single-token replace on grabbed committed text (v2ex 83->84,
  juejin 88->71); wechat count swapped via regex tail-capture group so the
  ken/fullstop tokens are never re-typed.
- flow_check gate (new, reusable): double-space scan, doubled-bigram deny
  list built with W(*cps) (de-de / no-no / ken-ken / ni-ni / ha-ha / o-o /
  maru-maru), counter-regex assert, dates end-in check, each "|-" bullet
  exactly one dash, pipe-wrapper presence. All green pre-commit.

## New / recurring leak-birth sites this run
1. ascii-decl gate fired TWICE more: (a) build-script comment line contained
   raw ken+fullstop in a quoted example string; (b) verify-script trailing
   comments carried CJK word labels next to the hex tuples. 5th+ documented
   instance -- RULE: never put a CJK gloss in a comment of an ascii-declared
   script; label tokens with romaji keys only, and run the ord>127 line scan
   BEFORE executing any /tmp script, build or verify.
2. Verify-side phantom check word (12-15 class, new instance on trending
   build): the 12-17 entry legitimately contains NO "syuushuu" token, yet a
   check-word list recalled from prior runs included it -- count-0 FAIL on a
   fully clean commit. RULE: derive the good-tuple check list from the
   entry's ACTUAL grabbed shapes (grep the committed ref entry for which
   lexicon words it carries) or from the prior run's verify script -- never
   from memory of "words a trending entry usually has". The tree-vs-blob
   equality check plus grabbed-token counts is the sufficient gate; deny
   tuple scan (U+6536 / U+7EE7 / U+5BF9 / U+9F48 / U+6555) stays
   region-scoped.
3. Count-0 probe on my own expectation (the indirect-cover-sumi stem) was a
   probe-side corrupted literal, not evidence -- the committed line dump
   showed the correct register shape. RULE: a count-0 result for a word you
   BELIEVE is present triggers an unconditional region dump before any
   "fix".

## Watch-source status
- 36kr=0 / zhihu=0 pair: 68th day (list copied+appended, int-bumped; the
  committed list legitimately skips 12-15 -- do NOT "fix" the gap).
- wechat RECOVERED to 30 after 12-16's 0 (joined the zeros on 12-11). Per the
  12-16 watch rule: recovery just gets reported, NO counter change (the
  counter pair is 36kr+zhihu only); the non-zero report count is itself the
  recovery evidence, no inbox -newermt probe needed.
- SKILL.md is at the 100k cap -- this run's learnings live in references/
  only (11ad mandate). skill_manage patch on SKILL.md now REJECTS with the
  cap error, so per-run notes CANNOT go into the body at all until a
  consolidation pass.

## Reusable assets (rebuild from this file if /tmp is wiped)
- build script shape: grab-6-lines + single-token replace + regex
  tail-capture for count swaps.
- flow_check script: bigram / double-space / bullet-shape gate, literals via
  chr-int tuples only.
- per-char hex dump of the committed ref region = the FIRST response to any
  grab-fail assert (never re-guess a hex digit).
