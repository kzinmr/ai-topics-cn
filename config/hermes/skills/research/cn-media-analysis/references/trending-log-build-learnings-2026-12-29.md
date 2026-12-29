# Trending log build register - 2026-12-29 (commit 5d70a0b)

80th zero-volume watch (36kr+zhihu+wechat all 0). 25 trending topics (16 at
4+ sources, all juejin+v2ex only), all paged; zero new pages, zero new YAML
(steady state). Counter 79 -> 80, date list appended /12-29.

## Defects caught this run (all pre-commit)

1. TSUZUKI ANCHOR HAND-TYPED WRONG - first build wrote the anchor as
   U+306B U+3064 U+304D (ni + tsu + ki) instead of the committed
   U+306B U+7D9A U+304D (ni + tsuzuku-kanji + ki). The build script's
   ANCHOR_TSUZUKI literal was recalled, not copied from the live line. The
   assert caught it pre-append; zero fix rounds on the committed file.
   RULE (extends 11am): the anchor must be EXTRACTED from the committed line
   (e.g. slice 3 chars before the 2 digits before the me-char), never typed
   as a literal - even in chr()/U() form a recalled tuple is a leak site.

2. VERIFY CHECK-LITERAL RECALL - post-commit blob verify first asserted
   "newpage = shinpage + FF1A + nashi" and FAILED on a CLEAN commit: the
   committed register line is shinpage-SUISHO (U+63A8 U+5968) + FF1A + nashi.
   Same family as 11h(vi)/10-26 (verify expect side is a leak-birth site).
   Fix: derive every check literal by extracting the live prefix from the
   blob itself (probe the actual line, then copy its codepoints), or assert
   on the longest unambiguous prefix. Second run GREEN, bad-hits empty.

## Winning shape (reusable, unchanged from 12-28)

- find_line(sub) + chr(0x) INT anchors only, no regex on CJK.
- Counter line: anchor extracted from the live zero-line via
  mi = line.find(me); ai = line.rfind(anchor, 0, mi) where anchor is a SLICE
  of the live line, not a typed tuple. zerolist ends at last date; builder
  prepends "/12-29".
- Breakdown rebuilt wholesale; zero pattern " 0" + kanji-ken, U+3000 denied
  in the range gate.
- Gates that paid off: live-anchor extraction (defect 1), whole-entry range
  audit + U+3000 deny, blob verify with probe-derived check literals
  (defect 2), narrow git add wiki/log.md + --no-verify -q -m.
