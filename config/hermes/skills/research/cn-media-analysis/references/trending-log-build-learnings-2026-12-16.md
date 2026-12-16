# Trending-log build learnings - 2026-12-16 (commit e688e4f, 67th zero-volume day)

Run: shelley-trending-topics.timer, 2026-12-16, window 12-14..12-16 (3-day). 24 trending
topics, all paged, zero new YAML (steady state). 3 build rounds before a clean append.

## Leaks this run (all in the build script, caught pre-commit)

1. HAND-TYPED \uXXXX ANCHOR corruption (12-11/12-15 family, 3rd recurrence): the
   "recommend-word" find_line anchor shipped U+63A8 U+596C (U+596C = CJK ext glyph) for the
   committed U+63A8 U+5968 (shinjitai for "recommend"). The find_line assert died on disk,
   NOT in memory - a per-char dump of the recalled anchor looked identical to the file text.
   Converge via a standalone codepoint dump of the committed line (od -c or U+%04X print of
   a find-anchored region) and COPY the ints; never re-guess a hex digit on failed grab
   (11-21 rule reconfirmed). Recovery: sed replace of the corrupt anchor in the builder.
2. PERIOD-LINE SLICE off-by-slice: tsuzuki[:3] on the committed "12-15~12-15"-shaped grab
   shipped "|12-~12-16" (dropped the start-date digits). The 12-15 register's step-4 shape
   does not say what [:3] means - for a "MM-DD~MM-DD" token the start date is [:5], and the
   committed 12-15 period was 12-12~12-15, not what my grab anchored. Fix: rebuild the
   period line from a dump-verified committed sibling (12-14 entry shows window = prevday-2
   .. prevday is NOT stable; compute start = enddate - days+1 and assert len == 11).
3. BULLET-PREFIX DOUBLE: find_line + a template that already prepends "- " shipped
   "- - breakdown". Rule: find_line already strips pipe+space, so the template must NOT add
   the bullet; or have find_line return the raw stripped line and let the caller decide.
   Caught only by the flow readback.

## Watch-item deltas

- 36kr+zhihu pair: 67th day (list tail ...12-14/12-16, counter bumped from committed 66).
  Note: the committed 12-15 counter line's last date was 12-14 (not 12-15!) - the previous
  run's append bug shipped the wrong tail; the counter list is now 12-14/12-16 with 12-15
  missing from the date list but present in the counter. Do NOT "fix" the 12-15 line (the
  register says never escalate absent user direction; the 12-16 line is the committed truth).
- wechat: 15 articles (RECOVERED from the 12-07 stall reported by the 12-15 run - the
  -newermt 2026-12-07 find returned 16 files, so the crawler is live again). No counter
  bump (pair only). Next run: re-probe if wechat goes 0 again.
- 36kr dir mtimes: newest files 2026-08-04 = stale dir (stall confirmed), zhihu dir absent.

## Builder shape delta

Use full-line grab (find_line anchored on an ASCII token) for every line; slice-into-a-
grabbed-token only after a codepoint dump. ascii-decl OMITTED (grab shape embeds CJK).
Range audit + flow readback caught 2 of 3 leaks; the 3rd (anchor corruption) only the
disk-side assert caught.
