# Strict-JSON crawl-triage run learnings — 2026-12-23

Run: run_id 20261223T090441Z, 60 candidates (53x aafeba3f wechat flood + 7 v2ex stale + 0 fresh in checkpoint), 36kr=0, zhihu=0, wechat new=0. Case-(b) shape: checkpoint intact but stale; manual fresh-day scan performed. Output: 12 decisions, take 0, committed learnings at git 3b47751.

## Fingerprint 1 — "fresh-day" inbox files need CROSS-DATE hash dedup before take

When the checkpoint is stale and you enumerate `inbox/{juejin,v2ex}/2026-12-23-*` for fresh-day signal, a today-named filename does NOT mean new content. Same-content 8-char hashes routinely exist under earlier dates:

- `e00447e8` (DeepSeek 4.1 Flash 「浪费时间」): also 12-20, 12-21, 12-22.
- `6a849e49` (Claude Skills vs MCP): also 12-22.
- `0d2ca342`: 7 copies back to 09-09.

Recipe before take/skip on any fresh-day file:
```
terminal: find inbox -name "*-<8charhash>.md"   # ALL dates, not just today
terminal: cd ~/ai-topics-cn && git ls-files | grep <8charhash>   # was a copy ever committed?
```
- Prior copies EXIST and their durable facts are already in a wiki page (verify via grep of the target page) -> saturation-recollection SKIP, tag 「saturation-recollection of <earliest date> take」.
- Prior copies exist but were NEVER committed and carry durable facts -> legitimate take (this run: b356d664 OpenAI forum report took, 0fbcdb80 took).
Judging take/skip on raw today-named files without this cross-date pass re-processes ~half duplicates.

## Fingerprint 2 — per-source reason splicing inherits the wrong counter

Building per-source skip-reason fragments by `.replace()`/splicing one source's committed reason template into another source's line silently carries the first source's ITEM COUNT: the wechat reason shipped 「七項」 (the v2ex count) — codepoint-tuple checks green (the tuple was for 七項 itself), caught only by the flowing-prose readback.

Rule: every counter-bearing reason gets its OWN whole-sentence `put()` key per source (wechat_reason, v2ex_reason, ...) built from U() chains — never splice or reuse one source's reason string for another, even when the wording is otherwise identical. Same family as the (11k2) seam-particle class: composition sites, not tuples, are where the leak is born.

## Fingerprint 3 — wechat aafeba3f consolidation for the JSON report

53 checkpoint copies of the single 2017-12 aafeba3f article collapse to ONE decision entry in the strict-JSON output (title verbatim from json.loads, path = one representative, candidate_wiki_path = the committed archive page `archive/integrated/2026-04-26-机器之心-AI00-十一月榜单-...-aafeba3f.md` — verify existence via git ls-files before emitting). The summary counts it as the saturation-recollision cluster, not 53 items.

## Fingerprint 4 — clean-run shape recap (no new leaks beyond the two above)

- ASCII-only /tmp build script, CJK via chr(0x) INT tuples only; ascii-decl gate fired on a CJK comment (4th+ instance) — ord>127 whole-file scan incl. comments BEFORE first run.
- Astral emoji whitelist 0x1F300-0x1FAFF in the emit-side range audit (Codex 😎 title) — keep it.
- Titles/paths: grab via json.loads from the injected checkpoint JSON, never re-type.
- Verdict lexicon words presence-gated against committed wiki/log.md (count>0) before first build.
