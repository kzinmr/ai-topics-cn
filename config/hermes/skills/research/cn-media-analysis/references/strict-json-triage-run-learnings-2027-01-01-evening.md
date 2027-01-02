# Strict-JSON crawl-triage run learnings — 2027-01-01 evening (run_id 20270101T210136Z)

Skip-only isomorphic run, 18 decisions (6 v2ex skip + 12 wechat skip covering 2 dedupe groups),
zero takes, zero repo writes. Manual strict-JSON build path from the injected checkpoint.

## Confirmations (no re-investigation needed next time)
- aafeba3f flood persists: 60 candidates -> 8 unique groups, 53x aafeba3f (settled baseline).
- triage_latest.json STALE again (still 2026-12-31, decisions=[]) while latest.json carries
  same-day run 20270101T210136Z — same-day staleness is now normal; trust latest.json run_id.
- 36kr=0 zhihu=0 persists. Fresh-day signal (2027-01-01 inbox: Grok 5, Baidu agent platform
  shutdown, AgiBot Pudong cluster) was ALREADY committed at triage time by aa785be + 592597c
  (morning same-run-id crawl-triage) — dedup baseline = `git log` BEFORE any take judgment.
  The injected checkpoint held the stale 04-19..07-17 set even though source_stats showed
  2027-01-01 newest files; judge the candidates array verbatim, not the stats block.
- Lexicon presence counts in wiki/log.md (reusable): 据え置き x99, 重複 x102, 再収集 x60,
  洪水 x5, 残存 x5, 旧スレッド x7, 暫無内容 x1, 朝の x25.

## New leak/burn classes this run
1. PRESENCE FAIL on contiguous compounds: joined string 残存+の fails log.count() even though
   both atoms are attested — the bigram never occurs contiguously. Rule: put() expect strings
   must be VERIFIED contiguous in log.md; when a phrase fails, compose at build time from
   independently-attested atoms, never assert the compound.
2. Date fragments: build the month glyph with its own atom (0x6708, attested inside the
   committed November word) for reasons like "04月〜07月"; ASCII digits + tilde U+301C pass
   the range gate. Do not compose 年月日 CJK dates in summary_ja.
3. RANGE_OUT on title passthrough is ACCEPTABLE: emoji U+1F60E inside the verbatim v2ex title
   (Codex reset thread) fired the range audit. Titles are copied verbatim via json.loads (12-01
   rule: titles are recall sites, never re-type). A RANGE_OUT hit whose offending codepoint
   traces ONLY to title fields is a pass — scope the audit to summary_ja/reason_ja and assert
   those clean separately.
4. DECISIONS CAP is a hard contract rule (max 20): budget group lists at build time; do not
   emit 38+ when the flood group has many representatives.
5. Silent patch no-match on multi-line list literals: a python replace() fix on a 5-line list
   silently missed (wrong middle segment) while the first replace landed, leaving 38 decisions
   and no error. After any regex/replace edit of the build script, grep -n -A6 the list name to
   confirm the new shape landed BEFORE trusting N_DECISIONS.
6. v2ex item 9e72cfb0 sits in BOTH the v2ex and the wechat-shaped id pool of the stale
   checkpoint (source=v2ex but historically listed under the wechat skip group). Assign each
   item_id to exactly one group; membership by checkpoint source field, not memory.

## Builder shape that converged
- /tmp ASCII script, io.open utf-8, no coding decl (register file), U() =
  "".join(chr(x) for x in cps).
- put(key, val, expect) asserts log.count(val) >= 1 for every CJK atom.
- Summary = 4 whole-sentence atoms from U() chains; reasons = ASCII hash + atoms.
- Pre-run ord>127 scan (comments included); post-build own-field range audit
  {3000-30FF, 300C-301F, 4E00-9FFF, FF00-FFEF} per summary/reason; titles exempt with an
  explicit "emoji only in title" assertion.
- Output via terminal redirect (python3 /tmp/x.py > /tmp/out.json 2>/tmp/err.txt), then
  json.load round-trip + len(decisions)<=20 assert before pasting as the response.
