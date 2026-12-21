# Trending log build learnings 2026-12-21 (append-only, newest at bottom)

## 2026-12-21 trending log.md append (commit 032d602, 72nd zero-volume, steady state)

- WINNING SHAPE reused: bounded ref window cur[rfind(prev HEAD) : find('|## [prevdate] newsletter-triage')]
  + grab() copy of zerolabel / tsuzuki-counter / page_line / crawl_line / verdict / iwake-head.
- LEAK CLASS RECONFIRMED - corrupt escape ON DISK in a hand-typed grab anchor: the SUSHIN anchor shipped
  U+85A6 where the committed file has U+5968. Memory-side both dumps LOOK identical; the grab
  assert is the only reliable detector. Recovery per 11-11 rule: probe committed line codepoints from a
  /tmp script (io.open + codepoint join), then fix the anchor via chr()-built literals in a
  SECOND /tmp script that rewrites the build file - never re-type the hex digit.
- COMPOSITION SEAM (tuple-blind, flow-readback-only): grabbed iwake-head (U+5185 U+8A33 U+003A,
  halfwidth colon) + appended 'v2ex 82' shipped with NO space after the colon. Fix = single
  whole-string replace with count==1 assert, built via chr() tuples. Rule: after grabbing a label+colon
  token, probe the committed context +-2 chars BEFORE deciding whether the space belongs to the token.
- wechat: 12-19=15, 12-20=0, 12-21=0; find inbox/wechat-media -newermt 2026-12-18 = 0 files ->
  crawl-side absence confirmed (same pattern as the 12-20 register watch rule). NOT folded into the
  pair counter (36kr+zhihu only, 72nd). Narrative stays user-facing-report-only.
- Counter copy rule held: grabbed tsuzuki-71 from committed entry, int-bumped to 72, date list appended
  /12-21 only. Blob verify via git show HEAD + chr(0x)-literal tuples all green.
- ASCII-DECL GATE BIT AGAIN (5th instance): the first register-append draft embedded raw CJK in the
  section text (quoted glyph names) - the ord>127 whole-file pre-run scan caught it BEFORE execution.
  Rewrite rule: register prose = pure ASCII, every CJK glyph referenced as U+XXXX only.

