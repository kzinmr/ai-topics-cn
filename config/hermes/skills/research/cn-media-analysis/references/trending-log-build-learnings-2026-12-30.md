# Trending log build register - 2026-12-30 (commit 3a518c3)

81st zero-volume watch (36kr+zhihu+wechat all 0). 25 trending topics (15 at
4+ sources, all juejin+v2ex only), all paged; zero new pages, zero new YAML
(steady state). Counter 80 -> 81, date list appended /12-30. OpenClaw
(v2ex, source_count=2) trending again - already has slug + entity page,
no action.

## Defects caught this run (all pre-commit / immediate post-append)

1. PERIOD-LINE GRAB CARRIES THE "|" WRAPPER - find_line returns the raw
   line "|12-26~12-29"; slicing at the tilde without lstrip("|") shipped
   "|12-26" as the new start (assert len==5 caught it). RULE: lstrip("|")
   on EVERY grabbed token before slicing/composing (same family as the
   11-03 leading-wrapper class - the wrapper also breaks length asserts,
   not just re.match).

2. FIND_LINE SUBSTRING UNDER-SPECIFIED - "shinpage" matched 2 lines (the
   heading-adjacent verdict also contains it once the region bound moved),
   and the naive "shinpage+FF1A+nashi" matched 0 because the committed
   register is shinpage-SUISHO+FF1A+nashi. Converged by dumping repr() of
   the live line via a one-off probe, then widening the anchor to include
   SUISHO (U+63A8 U+5968). Same lesson as 12-29 defect 2: anchors come
   from a live dump, never from belief.

3. DOUBLE-PIPE AT COMPOSITION - the template prepends "|" to content lines
   that were grabbed WITH their wrapper, so 6 body lines shipped "||".
   The flowing-prose readback of the printed entry caught it; fixed by a
   scoped region replace("||","|") + per-line not-startswith("||") gate
   (never a global file replace). RULE: either strip the wrapper at grab
   time or don't prepend in the template - pick ONE pipe owner per line.

## Winning shape (unchanged from 12-29 + these gates)

- Live region bound: rfind heading -> find next entry heading; find_line
  over that region only.
- Counter splice at the digit zone before the me-char; zerolist ends at
  the last date; builder prepends "/MM-DD"; anchor slice from live line.
- Breakdown rebuilt by single-token digit .replace() on the grabbed line.
- Gates: whole-script ord>127 pre-scan (killed one em-dash in a comment),
  entry range audit + U+3000/kenken/"- - "/de-de/no-no deny, blob verify
  with chr(0x) INT check tuples + known-bad absence.
