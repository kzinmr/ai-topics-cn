# 2026-12-12 crawl-triage manual run (run_id 20261212T090448Z) - case (b)

## Context
- Pre-run script ok:true, candidate_count 60, triage LLM stage failed (case b) -> manual triage.
- Checkpoint dedupe: 60 candidates -> 8 unique (53x aafeba3f 2017-article flood, permanent norm).
- Fresh-day inbox (manual, OUTSIDE checkpoint candidates): juejin 32 files, v2ex 27 files under inbox/{juejin,v2ex}/2026-12-12-*.
- 36kr=0, zhihu=0, wechat=0 this crawl wave.

## Decisions (12)
- take 2:
  - v2ex 18a73005 "Xianyu official ban on overseas AI service sales" -> concepts/anthropic-ip-ban. New durable enforcement event, single source, unverified. Score 29.
  - v2ex 1614fff7 "GPT-6.3 Astra release, full upgrade" -> entities/openai. Day-1 spec thread (3x quota vs 6.2, +25% speed, cheaper than Claude Fable 5.2); companion juejin 8659a9f6 cites Terminal-Bench 4.1 67.3 vs 65.8. Single source, unverified.
- reference 2:
  - juejin 8659a9f6 same-release Codex field test (score 0, preview-only body).
  - juejin cf501947 Copilot Fusion #1 claim (preview-only, score 0) -> comparisons/coding-harness-benchmark.
- skip 8: aafeba3f rep + 7 stale/no-body v2ex placeholders (zanmu, promo-flavored).

## Build lessons
- Same-day rerun guard first: git log shows no 2026-12-12 crawl-triage commit yet (only trending/newsletter).
- NEW LEAK CLASS: fresh-day files are NOT in the checkpoint candidates array, so grab()/json.loads cannot pull their paths/titles - they must be copied verbatim from a terminal `ls` of inbox/<src>/<today>-* and existence-asserted via os.path.exists before shipping.
- NEW LEAK CLASS: hand-typed count literals in summary_ja drift from disk truth (shipped juejin 29, actual 32). Always re-derive counts with glob over inbox/{src}/<today>-*.md in the verify script and assert substring presence in summary_ja BEFORE delivering.
- verify pipeline that worked: json.loads -> field presence -> path prefix -> os.path.exists on fresh-* items + item_id membership for checkpoint items -> action ordering take<ref<skip -> summary substring asserts against a glob-recomputed count.
- execute_code blocked (cron); all scripts via write_file ASCII /tmp + terminal python3. J()/U() chr()-tuple helper kept CJK out of literals; deny-gate banned U+30C8 U+30EA U+30A2 U+30FC U+30B8 (long-vowel triage form) passed.
- Sibling-modified warnings on /tmp scripts: re-verified file content with scan before trusting; no damage.
- No wiki/log.md append, no repo commit: this job type is triage-EXECUTION with strict-JSON contract; decisions file lives at /opt/data/.hermes/cron/data/crawl_and_triage/triage_out.json (not in git).
