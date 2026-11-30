# Strict-JSON / crawl-triage run learnings - 2026-11-30

Run: crawl-triage, cron job 6c9d8a21f0b4, output 2026-11-30_09-14-28.md,
checkpoint run_id 20261130T090501Z. Pre-run ok:false = parse-only;
## Response JSON intact = case-(a). 60 candidates -> 8 unique
(53x aafeba3f + 7 old v2ex). LLM decisions: take 2 / ref 3 / skip rest.
Honored the LLM decisions verbatim (this job type is ingest-authorized).
Takes: entities/alibaba.md (Lingjun M890 Day0 Xing4.1-Preview) and
concepts/llm-security.md (7-class website AI agent attacks, preview-only).
Commits: 3488a7a (pages+inbox) then index+log. Clean, pushed.

## Leak-birth sites this run (log.md append)

1. PHANTOM TOKEN in build: used 0x5B9F 0x8D28 ("unmei") intending
   "unique" -- count 0 corpus-wide. Committed form is U+30E6 U+30CB
   U+30FC U+30AF (unique, x6). The post-append good-tuple assert caught
   it BEFORE commit. RULE: every CJK token must pass a pre-build
   s.count(tok) probe over committed log.md; 0 -> replace with a
   committed synonym, never ship.
2. DEAD-TOKEN GUARD re-fire: a candidate katakana constant defined for
   the build but not referenced by any line made the region assert fire
   "missing good tuple" on a clean file. Same 11-13 class, third
   confirmation. Drop unused constants.
3. COMPOSITION-SEAM nonsense bullet: "decisions take 2 / reference 3 /
   SKIP today: take." -- each token individually valid+committed,
   sentence unreadable. Machine gates (good-tuple/CN-denylist) all
   passed; only the flowing-prose read caught it. Fix via truncate-at-
   heading + rebuild (11f(a)), never line-patch. Budget: 1 fix round.
4. ASCII-DECL GATE fired on a COMMENT line carrying a CJK example
   string. Pre-run ord>127 scan caught it (the standing gate,
   re-confirmed -- always run it over the WHOLE script incl. comments).
5. SELF-INFLICTED PATCH CORRUPTION of the /tmp fix script: a patch
   whose old_string ended at a newline joined the next assert onto the
   previous line (fuzzy matcher, same trailing-newline merge family as
   the 09-12 pitfall) -- and the repair round re-broke it once.
   Recovery: write the fix script FRESH under a new filename via
   write_file, not patch-on-patch. Companion to the 11-26 proven rule
   (patch on builder files is unreliable).

## Positive confirmations

- run_id re-read from the injected checkpoint at report time (090501Z).
- LLM-provided reasons were already dedup-aware (aafeba3f 53x, v2ex 7);
  no re-investigation burned.
- Narrow two-commit shape (pages+inbox, then index+log) clean, 0
  deletions vs prev, blob verified with chr()-tuple INT literals.
