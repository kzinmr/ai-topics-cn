# Strict-JSON crawl-triage run learnings — 2026-12-26 (run_id 20261226T090542Z)

Skip-only manual triage, CLEAN (0 fix rounds, all live()-gates green). This is the
NEWEST strict-JSON register — read this first, then `...-2026-12-25.md`.

## Run fingerprint (12th+ confirmation of the permanent norm)
- Checkpoint 60 candidates -> 8 unique via `(source, 8-char hash)` dedupe: 53x aafeba3f
  (2017-12-06 机器之心「AI00」 article) + 7 stale v2ex placeholders (04-19 to 07-28 dates,
  several with 暂无内容 bodies).
- 36kr=0, zhihu=0, wechat-media=0 in the fresh crawl wave; newsletter collect "No new emails".
- All 8 unique = skip. No wiki edits, no commits (strict-JSON contract).

## NEW learnings this run

### 1. Summary date fields: use ASCII literals, not hand-built NEN/GETSU chains
The first build shipped 「2026年12月26」 (year/month/day via U(0x5E74)/U(0x6708) recall).
Recomposed as plain ASCII "2026-12-26" + NO — smaller leak surface AND matches committed
trending/log shapes. Rule: dates in summary_ja = ASCII digits + hyphens; only the particle
の is composed. Similarly "04月〜07月" built as "04"+月+U+301C+"07"+月 (tilde via chr() tuple,
never a raw 〜 in the script).

### 2. CJK-English seam reads awkward — prefer pure ASCII noun phrase
Draft S4 shipped 「朝のtriageでjournalのjournal coverageに据え置き」 (triple-の chain,
「journal」 echo). Final committed shape: 「朝のtriageでmorning triageに据え置き」 — the
subject slot gets an ASCII phrase, the 据え置き copula-attachment stays 「に据え置き」.
Flow-readback-only defect class (tuple-blind), caught before emit.

### 3. Builder does NOT write the JSON file — redirect stdout
The winning builder prints the JSON to stdout and does NOT open an output path. First verify
attempt did `json.load(open('/tmp/sj_20261226.json'))` -> FileNotFoundError because a prior
run had only printed (stderr tail went to /tmp/sj_err.txt, stdout discarded). Correct shape:
  python3 /tmp/sj_build_<date>.py > /tmp/sj_<date>.json 2>/tmp/sj_err.txt
then the whole-blob audit reads /tmp/sj_<date>.json. If unsure whether a builder writes or
prints, check stdout redirection BEFORE the verify step.

### 4. Whole-blob deny audit that worked (pre-emit gate)
python3 -c over json.dumps(d, ensure_ascii=False): deny set = {U+5BF9 对, U+9F48 齈, U+7EE7 継}
(CN/variant wrong forms) — print hex of any hit char; empty list = green. Note 暂 U+6682 is
LEGITIMATE inside the quoted 「暂无内容」 fragment (it appears in the reason via the committed
「暫無内容」 shape — actually the reason carries JP-form 暫無内容, and the CN 暂 must NOT
appear; keep 暂 OUT of the reason strings, deny it too if unsure). This run: DENY_HITS: [].

### 5. Reason lexicon (live()-gated against wiki/log.md, all count>0 green)
- v2ex skip: 旧スレッド (V2EX 本文未取得 / 暫無内容) 据え置き
- wechat aafeba3f skip: aafeba3f洪水2017年articleの残存のno-op
- 据え置き = U+636E U+3048 U+7F6E U+304D (据 is 0x636E, NOT 0x6368 — the 12-25 register's
  fix confirmed again here before the build).
All titles/paths copied verbatim via json.loads of the injected candidates — zero re-typed
CJK outside the U() lexicon.

## Verdict
No new leak classes shipped. The live()-gate + ASCII-literal-date + stdout-redirect shape is
the current winning recipe for skip-only strict-JSON runs.


## 2026-12-26 evening crawl-triage (run 20261226T210230Z) -- case-a recover + fresh-day manual take3

Context: 21:12 evening crawl-triage cron. Pre-run script ok:false "failed to parse JSON
response" but '## Response' held the intact strict-JSON decisions array (8 skip decisions,
checkpoint run_id 20261226T090542Z) = case-(a) parse-only, recovered directly. Same-day
morning entry above covers the 09:05 wave; this section is the evening-run addendum.

### Fingerprints
1. CASE-A RECOVER, NOT CASE-B: the tail '## Response' had a full ```json fenced decisions
   array. The one-check triage (Response section first) resolved it in one read. The
   internal note after the fence confirmed 60 -> 8 unique (53x aafeba3f, permanent).
2. FRESH-DAY MANUAL TAKE3 (this job type authorizes manual triage): the checkpoint was
   100pct stale, but inbox/juejin/2026-12-26-* held 56 fresh files, 3 durable takes:
   Qwen4-35B-A3B open-source-day teardown (Margrop, frontmatter 12-23, 35B nominal /
   56.8B effective / 20.5B Engram offload -> entities/qwen.md dated sub-section);
   GLM-5.4 weights release + VRAM bill (afumu 12-24 -> entities/glm-zhipu.md new section,
   reinforces the 11-27 comparison-observation section); MCP tool-router 6-of-N recall
   96pct (12-25 -> concepts/mcp.md new section). All preview-only, single-source.
   Commits: pages 0e556c7, inbox-collect 7f81a99, log+index 12a0321 (+ sha-fix 7839717).
3. VERIFY-LITERAL LEAK, CHECK SIDE ONLY (11e(i)/12-26 family, 2 instances in ONE probe):
   the post-commit tuple probe re-typed the good tuples and shipped 'tani-so-to' (U+30C8
   for U+30B9 su) and dropped 'no-mi' from the preview tuple -- both FAILED on a CLEAN
   commit. Dumping live codepoints over the region (re.finditer on the stable prefix
   U+5358 U+4E00 / U+30D7 U+30EC) proved the commit was correct both times. Rule
   re-confirmed: build check literals ONLY as chr(0x) INT tuples copied from the build
   script's own verified table, never re-typed from recall; on any verify FAIL, suspect
   the check side first.
4. FORCE-PUSH APPROVAL BLOCK IN CRON: amend-after-push -> 'git push --force-with-lease'
   tripped pending_approval (git force push pattern). Recovery without force: reset
   --soft HEAD~1, stash, plain pull, stash-pop (conflict on the one edited line resolved
   via patch, stash drop), new forward commit, plain push. Clean 3-commit history,
   no rewrite. Prefer this over amend when the commit is already pushed -- or just write
   the real SHA into the log line by committing pages/inbox first, then log+index LAST
   with the earlier SHAs known (this run's log line originally said 'this commit'
   because the SHA cannot be known before the commit containing it; amend was the
   wrong instinct, the forward-fix commit 7839717 was fine).
5. Index-anchor gotcha reprise: find() anchor '### \u3000...' failed because the
   committed neighbor heading uses FULLWIDTH IDEOGRAPHIC SPACE after ### in some entries
   and plain space in others -- anchor on the shortest stable prefix (through the date
   string) and assert i>=0 not i>0 (anchor can sit at offset 0 in a rewritten file...
   actually here it was a trailing-ASCII-paren vs fullwidth-paren mismatch; lesson:
   anchor BEFORE any paren).
