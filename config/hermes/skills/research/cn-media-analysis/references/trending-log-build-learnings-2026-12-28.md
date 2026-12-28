# Trending log build register - 2026-12-28 (commit 0907d74)

79th zero-volume watch (36kr+zhihu+wechat all 0). Roster stable at 24 trending
topics (15 at 4+ sources, all juejin+v2ex only), all paged; zero new pages,
zero new YAML (steady state). Counter 78 -> 79, date list appended /12-28.

## Defects caught this run (all pre-commit)

1. IDEOGRAPHIC-SPACE LEAK IN ZERO-COUNT PATTERN - first build shipped
   "0" + U+3000 + ken in the breakdown line. The committed register shape is
   U+0030 + U+4EF6 directly (no U+3000) - verified by codepoint dump of the
   committed breakdown line BEFORE the fix. The pre-append range audit needed
   an explicit "o != 0x3000" deny assert (the 3000-30FF range gate alone lets
   U+3000 through - add this deny to the standard gate set for this report
   type). Caught pre-append; zero fix rounds on the committed file.

2. COUNTER-LINE ANCHOR SLICE OFF-BY-N FAMILY (repeat of 12-22 pitfall #1
   variant). The line "...12-27 ni-tsuzuki-ki 78 me(...)" has the structure
   zerolist + anchor(3ch) + digits(2) + me. First attempts sliced
   [ai+len(anchor)+1:] (assuming a slash between anchor and digits - there is
   none; the slash belongs to the LAST DATE "/12-27"), then mi-3 assumed a
   slash before the digits (also wrong - the anchor ends at ki, digits
   follow immediately). Converged after a live repr() dump of
   line[ai-12:ai], line[ai:ai+3], line[ai+3:mi], line[mi:mi+12]. RULE
   (extends 11am): before splicing the counter line, dump the four regions
   around the anchor as repr() in a probe FIRST, then write the slice once -
   never guess what sits between anchor, digits, and me.

## Winning shape (reusable)

- find_anchor(anchor) + line_at(idx) (rfind newline / find newline) for every
  copied line; chr(0x) INT anchors only, no regex on CJK.
- Counter line: anchor = ni-tsuzuki-ki via rfind; prev_num = line[ai+3:mi]
  (assert == "78"); zerolist = line[:di+len("12-27")] with di =
  rfind("12-27", 0, ai); rebuild = new_zerolist + anchor + "79" + me + rest.
  The date list ENDS at "12-27" (no trailing slash); the "/12-28" prefix slash
  is added by the builder.
- Breakdown line: rebuild wholesale; zero pattern = " 0" + U+4EF6 (kanji, no
  U+3000, verified against committed dump); head_shape = U+5185 U+8A33 U+003A
  U+0020 (halfwidth colon + space).
- Gates that paid off: whole-entry range audit + explicit U+3000 deny +
  zero-shape membership assert against the committed line; post-commit blob
  verify via git show + INT-tuple good/bad probes (no pipes, io.open).

## Net lesson vs prior registers

The counter-line splice is now a THREE-site guess zone (before anchor,
anchor-to-digits, digits-to-me) - one repr dump of those four regions costs
one round and eliminates all three guesses. Two rounds were burned before the
dump this run; doing the dump before the first build should make counter
defects zero-round.
