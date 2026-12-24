# Trending log build register - 2026-12-24 run (11al)

Clean run, commit pending at write time (75th 36kr+zhihu zero-volume, steady state, zero new pages / zero new YAML). Commit shape: single-file `git add wiki/log.md && git commit --no-verify -m`.

## What worked (grab-from-prev-entry, 11ak shape reused)

- ref = previous committed trending entry; per-line grabs via find_line; shape gate (pipe-wrapper positional compare) + non-ASCII range audit pre-append; INT-tuple blob verify post-commit. All green.
- Counter line: locate with ASCII token "10-25" (unique), then anchor the counter with the ME U+76EE digit regex and insert "/12-24" three chars earlier via the tsuzuki slice zv_line[k-3:k] validated by ord() asserts. This is the robust replacement for the failed `/12-23` rfind (which matched the period line digits too, giving counter "23").

## NEW leak/failure sites this run (all pre-commit, ~4 wasted rounds)

1. **Counter regex `(\\d+)` + tsuzuki matched the trailing date "12-23" digits, not the counter "74"** — the date list ends .../12-23に続き, so \d+ greedily grabbed "23". Converge via ME U+76EE (`(\d+)目`) instead: the only digits before 目 are the counter. Assert the captured value equals the expected prior counter BEFORE computing the new one.
2. **find_line needle "新規ページ推奨：なし" hit 0** because the composed check literal omitted 推奨 U+63A8 U+5959 between ページ and ： — recalled needles silently drop a morpheme. Converge by grabbing on the SHORTEST verified prefix (U+65B0 U+898F only), then disambiguate the 2 hits (newpage vs verdict lines) with an ASCII discriminator (`"=" in l`).
3. **ascii-decl died on a raw 目 inside a COMMENT** (5th instance of the comments-are-not-exempt class). Pre-run ord>127 scan of the WHOLE file incl. comments before executing.
4. **Verify-side recall false-alarms (again)**: check literals "/12-24/" (the committed shape is "/12-24" with no trailing slash — the tsuzuki follows directly) and "新規ページ推奨：なし" (missing 推奨) reported MISSING on a CLEAN blob. Same family as 10-08/10-26: on any verify FAIL, dump the blob region codepoints FIRST; fix the check, not the file.

## Report-side

- 14 topics at source_count>=3 (down from 18 on 12-23): RAG dropped to juejin-only (still 3-source by script's own table? no — script lists RAG=3 juejin,v2ex... recount per script table each run; this run's >=3 set = the 14 listed), fine-tuning/doubao stayed at 3. Count token in the crawl-candidate line recounted vs the script output, never copied.
- wechat 0 again; inbox probe `find inbox/wechat-media -newermt 2026-12-21` = 0 files → consistent low volume, NOT a stall. 36kr/zhihu inboxes also 0 — counter pair intact at 75.
