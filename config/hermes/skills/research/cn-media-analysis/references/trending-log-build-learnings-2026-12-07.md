# Trending log build learnings - 2026-12-07 (58th zero-volume run, clean steady state)

Run: shelley-trending-topics.timer, 2026-12-07, log.md-only commit pushed.

## Prev-run register reuse worked (after 4 build-script rounds)
Grabbed 6 whole lines from `git show HEAD:wiki/log.md` (2026-12-06 trending entry)
via grab_line(anchor) = rfind("\n",0,k)+1 .. find("\n",k). Anchors: "12-04", "v2ex 8",
"10-25", shinpage-suisen (chr-tuple), "source_count", hantei (chr-tuple). All green.

## Counter bump (57 -> 58) - anchor WITHOUT $
Committed register tail (codepoint dump): ...12-05 U+306B U+7D9A U+304D 5 7 U+76EE U+FF08...
- The zero-volume line does NOT end at moku U+76EE - tail is (kanji-monitor-item, sueoki).
  First regex `([0-9]+)U+76EE$` FAILED. Fix: search `([0-9]+)U+76EE` with NO $ anchor,
  splice only the digits.
- Particle before tsuzuki is ni U+306B (dump it; do not trust recall of the tsuzuki family).
- Date-list append: replace("/12-05"+ni, "/12-05/12-06"+ni) with ni=U+306B.

## Period-line pipe gotcha
grab_line("12-04") returns "|12-04~12-06" WITH the leading pipe (period line has no "|- "
bullet prefix). Assert `strip().startswith("12-04")` failed; correct check is
startswith("|12-04"). Replaced end date 12-06 -> 12-07; start unchanged (3-day window).

## Candidate-count token
prev "source_count>=3no20ken" -> today 18 (18 topics >=3 this run). Build token as
">=3" + chr(0x306E) + "20" + chr(0x4EF6) and assert presence before replace.

## ZEROREGISTER katakana: bo is U+30DC and the ryu is U+30EA U+30E5
Canonical committed zero-volume = U+30BC U+30ED U+30DC U+30EA U+30E5 U+30FC U+30E0.
My VERIFY-script check literal was recalled as ...U+30D0 U+30EB U+30FC... (ba-ru-u) ->
false MISSING on a clean commit. Dump the committed token before writing verify expects
(same rule as the rare-kanji expect rule: verify literals are recall sites too).
The entry itself was clean because the line was a verbatim grab.

## Verdicts
26 topics >=2 sources; 18 with >=3 all directly paged or indirectly covered; zero new
pages, zero new YAML (steady state). wechat=15 today (vs 0 on 12-06) - no log action;
the numbered counter tracks the 36kr+zhihu pair only, which stayed 0/0.
