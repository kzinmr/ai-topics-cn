# Trending log build learnings - 2026-12-06

Run: 2026-12-06 trending-topics daily report, commit d1d4c34 "trending-topics: 2026-12-06 daily report (57th 36kr/zhihu/wechat zero, steady state)". Clean committed entry (blob codepoint verify OK), but THREE defects shipped in the first append, two caught by the flow readback, one NOT - and one truncation accident.

## 1. PERIOD-LINE END DATE MUST ROLL TOO (missed - caught post-append by readback)

The 12-05 committed period line is `|12-03~12-05` (head-grab + ~~ + end-date shape, per 11f/11y register). My build did a single `.replace("12-03","12-04")` which correctly moved the START but left the END at 12-05, shipping `|12-04~12-05` - a 1-day window in a --days 3 report. RULE: on the period line, do TWO fixed-string swaps (start prevprev->prev, end prev->today) or head-grab + template, and assert BOTH dates in the result (`"12-04~12-06" in line` and end-token count). The flow readback caught it because 12-04~12-05 visibly contradicts the header date - keep reading the period line against the entry heading.

## 2. COUNTER+LIST COMPOSITION: tail-slice boundary must be the CLOSING PAREN, not the sentence tail

First build sliced the zero line at `ME` (U+76EE) into head/tail, bumped the counter in head (worked, no 57mm doubling because I split at maxsplit-1 correctly), then appended `/12-05` by stripping the last TWO chars `。)`. But tail still carried `（監視アイテム，据え置き）。` so stripping `。) ` left `（監視アイテム，据え置き` and re-adding `。）` after `/12-05` shipped `...据え置き/12-05）。` - the new date landed INSIDE the parenthetical. RULE: insert the new list date by `line.replace(OLDTAIL+PAREN_CLOSE, OLDTAIL+"/"+newdate+PAREN_CLOSE)` on the FULL line, or slice at the LAST `）` (rfind) not at the sentence end. Assert after: `count("/12-05")==1` AND `line.endswith("）。")` AND `"/12-05）" not in line`... rather `"/12-05" in tail-of-list` via `line.index("/12-05") < line.index("に続き")`.
Both defect 1 and 2 were caught by the mandatory pre-commit flowing-prose readback (pitfall 11f); zero shipped to the commit.

## 3. TRUNCATE-AT-HEADING RECOVERY MUST PRESERVE THE PREVIOUS ENTRY'S TERMINATOR

After the two defects I truncated `cur[:cur.find(HEAD)]` to rebuild. First truncation stripped the trailing `|\n` that terminates the PREVIOUS (12-05) entry, silently gluing my new `|## ...` heading onto the previous entry's last line region. Second attempt asserted `head_part.split("\n")[-1] == "|"` before rewriting - add that assert to any truncate-at-heading recovery (11f(a) recovery recipe extension): the recovery is only safe if the surviving tail line is the pipe-blank wrapper.

## 4. Grab-shape reminders reconfirmed

- Period line has NO `|- ` bullet (`|12-03~12-05`) - grab_line assert must test `startswith("|")` not `startswith("|- ")`; the 期間： token does not exist on the period line (the line IS the bare date range). Anchor the period grab on the literal `12-03` (prevprev date), not on a CJK heading.
- `grep -c "2026-12-06] trending-topics"` returning 1 after a truncate-and-no-reappend is EXPECTED (heading survived truncation? no - it counted the pre-truncate state; always grep AFTER the write, not before).

## 5. Blob verify hygiene (reconfirmed, per 12-05 reg #5)

Check literals built via chr(0x..) int tuples ONLY; my first verify script shipped a bogus "collect-not-used-ok" check word (収集) that is legitimately ABSENT from trending entries - verify-check words must be words the entry is supposed to contain (内訳, counter phrase, period end, new list date) + known-bad denylist scoped to the appended region (U+9F48, U+6536, U+7EE7). No pipes into interpreters; git show redirect to /tmp then io.open.
