# Trending log build register -- 2026-12-14 (steady state, 65th zero-vol, 20 topics all covered)

Run: shelley-trending-topics.timer, 2026-12-14. Volumes v2ex 80 / juejin 93 / 36kr 0 / zhihu 0 / wechat 0.
20 trending topics, all paged, zero new YAML -- steady state continues. Counter line: datelist copy + append
prevdate, count 64 -> 65. Breakdown line = full-line grab from the immediately-preceding committed entry +
two single-token digit .replace() splices, positional zip() char-diff gate (all diffs digits) -- clean.

## New fingerprints this run

1. *Hand-composed parenthetical dropped one mora* -- the counter tail (monitoring-items parenthetical,
   full-width-paren + monitoring-ITEMS + full-width-comma + sueoki + full-width-paren) shipped missing the
   trailing U+304D after the oku char U+7F6E. NOT a grab defect -- the counter line is recomposed from a
   grabbed datelist + counter_body + a hand-composed chr()-tuple parenthetical, and the zip char-diff gate
   only covered the breakdown line, making this tuple-blind to the gates. RULE: any hand-composed
   (non-grabbed) CJK clause in the entry gets a presence assert against the prev committed entry (probe the
   exact good tuple from the git show HEAD blob BEFORE composing) -- flow readback caught it this run in one
   round, zero post-commit archaeology.
2. *grab anchor class shape*: the breakdown line anchor must be pipe + BACKSLASH-escaped dash. Writing the
   anchor as pipe-SPACE-dash fails the grab even though the rendered committed line looks like it has a
   space (the dash sits immediately after the pipe). Same corrupt-looking-anchor family as the 12-13
   register: when a grab fails, dump the committed line codepoints and build the anchor from ints, never
   eyeball spacing.

## Reusable grab set (confirmed working, copy for next run)

- zerovol token: regex from U(0x30BC,0x30ED,0x30DC,0x30EA,0x30E5,0x30FC,0x30E0) (U+30DC U+30EA form).
- counter: search zerovol + space + datelist + tsuzuki-N-moku via U()-built pattern, 2 groups:
  group1=datelist, group2=N; assert datelist endswith prevdate; newdatelist = datelist + slash + prevdate;
  count = N+1.
- breakdown full line: pattern = pipe + escaped dash + negated class through the wechat zero token + full stop.
- newpage / crawl / verdict line bodies: grab verbatim, splice nothing (same-coverage day).
- period line: rebuild fully from chr() consts (start-date + U+301C + end-date) -- do NOT splice the prev
  period line (2-char date shift at both ends).

Verdict: keep the winning shape (grab + splice + zip-diff gates); ADD the presence-assert for the hand-
composed counter parenthetical as step 0.
