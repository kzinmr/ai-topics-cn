

## 2026-12-13 trending log.md append (commit 6a345fc) - findings

- WINNING SHAPE unchanged: grab dates-list + counter from committed prev entry via
  tsuzuki-anchor rfind(' ') trick (NO ZERO prefix in the grab), recompose the
  zero-vol line with a chr()-built ZERO constant. The prev entry renders the
  zero-vol word as U+30BC U+30ED U+30DC U+30EA U+30E5 U+30FC U+30E0 (note U+30DC
  U+30EA, NOT U+30D3 U+30E9 as hand-typed from belief - another ENV int-literal
  corruption instance, 4th day of the class per 12-10/12-11/12-12 regs).
- Verdict-line grab must use a NON-GREEDY any-char class ([^
]*) or the line
  stops at the first full stop inside (steady state).
- Date-list gate: use [0-9] classes in re.match patterns written via patch tool
  (backslash-d double-escaping through patch/replace chains produced a silently
  non-matching pattern twice; [0-9] sidesteps the class entirely).
- Fixed-line asserts vs committed prev entry (pages/cand/verdict verbatim equal,
  divide line positional digit-only diff) all green pre-append; blob verify via
  git show HEAD:wiki/log.md + out-of-range scan clean.
- Counter: 63 -> 64 (36kr+zhihu+wechat zero-vol, unbroken since 10-25).
