# Strict-JSON crawl-triage run learnings - 2026-12-23 (run_id 20261223T090441Z)

## Run shape: stale-checkpoint + fresh-day divergence

Checkpoint `candidates` (60) = 53x aafeba3f 2017-article flood + 7x old
body-less V2EX = the eleventh-plus confirmation of the permanent 60->8
fingerprint. The checkpoint's `newest` pointers (juejin 2026-12-23, v2ex
2026-12-23) proved STALE: none of the ~34 genuine fresh-day inbox files
(found via `ls inbox/{juejin,v2ex}/ | grep 2026-12-23`) were in the
candidates array. RULE reconfirmed: judge take/skip on the fresh-day
directory scan, never on checkpoint titles; the checkpoint contributes only
run_id + candidate_count for the report.

## Fresh-day triage outcome (manual, self-declared)

Takes (4, dated 2026-12-23 sections, all single-source/unverified-labeled):
- juejin b356d664 "Anthropic 不让人研究预训练，7000 个仓库把它拉黑" (score 0,
  fresh) -> entities/anthropic.md. Low score did NOT hide it (score rule).
  New theme: NO-CLAUDE/MIT license backlash + governance-rights dispute.
- juejin 6a849e49 "Kimi K3.2 Flash 发布" (score 8, fresh, concrete specs
  2 yuan/1M 1M-context) -> entities/kimi-moonshot.md (NOT concepts/kimi.md -
  checkpoint path guess was wrong; release announcements live on the entity
  page, per the 12-17 deepseek precedent).
- juejin e00447e8 "Claude Code 连发两大工程升级 Skills over MCP /eval-builder"
  (SEP-2640 正式版) -> concepts/skills.md + entities/claude-code.md. Same hash
  collected 12-20/21/22 - never committed, so still a take, not saturation.
- v2ex 0fbcdb80 "Mac 微信 NSWindowSharingNone" (score 2, durable
  Computer-Use friction fact) -> concepts/browser-use.md.

Skips with durable-fact exceptions noted in log: d3709bb5 chip-war 暴论
(personal opinion, single forum post, no named event - skip), 47e8273b AI
强弱论 (skip), b2a55cc8 GPT-6.3 打假 (09-arc 大睡理論 family, saturation),
4a9daa2b Opus5.6 卖家秀 (saturation 12-18), 669fa683/28f2557a (old-date
re-crawls 09-11/08-27), XLLM/元启AI/云大哥 promo, 相亲/午饭/摸鱼 non-AI.

## Case-(a)/(b) classification correction

This run is CASE (a): `## Response` never rendered (script output injected
directly, ok:true), the checkpoint is intact and IS the work queue - no LLM
triage existed at all because the cron hands the agent the raw candidates.
Do NOT route to case-(b) learnings for this job type; the strict-JSON
register is the right home.

## Budget / leak notes (build side)

- 14 decisions (4 take + 10 reference) built via whole-sentence put() from
  U(cps) chains; titles copied verbatim via json.loads from checkpoint file
  (never re-typed). One emoji U+1F60E survived in a title - astral whitelist
  (0x1F300-0x1FAFF) required in the blob audit.
- ascii-decl gate: comments carried CJK glosses twice -> strip via
  re.sub('#.*','') rebuild. ord>127 scan INCLUDING comments before exec.
- Deny-list hit: U+5BF9 inside a quoted Chinese title (quote-exempt per
  (11gc)(i)); region-scoped deny = clean.
- Flow-readback catch: katakana double-mora (trigram scan) + の/は particle
  overload on one fragment - separate lexicon keys per grammatical role.
- 36kr=0/zhihu=0 continued (75th pair-day, counted via trending log lineage);
  wechat 0 on the day = low volume not stall (last inbox 12-16, within
  established multi-day gap).
- No log.md append, no register commit beyond this file (strict-JSON contract;
  this register is the ONLY repo write, narrow git add).

## CORRECTION (same session, later turn) — run shape was CASE (b), not case (a)

The "case-(a)" section above is WRONG. Re-verified facts:
- triage_latest.json on disk is STALE from 2026-11-03 (20 skip decisions,
  aafeba3f only) — the LLM-triage stage produced nothing for this wave.
- The injected script JSON had ok:true but NO triage decisions array at all
  (candidates only). Therefore this is case (b): no triage data exists;
  manual inbox triage is the sanctioned fallback for this job type.
- The manual take decisions (anthropic 7000-repo NO-CLAUDE, kimi K3.2 Flash,
  claude-code SEP-2640, wechat NSWindowSharingNone) were my own triage and
  MUST be labeled as such in the report (no LLM decisions existed).

## Fresh-day dedupe finding (new fingerprint)

16 of ~34 genuine fresh-day (2026-12-23) juejin/v2ex files are SAME-HASH
re-collections of files already present under 12-20/12-21/12-22 filenames
(content hash = last 8 hex before .md). E.g. e00447e8 (Claude Code SEP-2640)
exists under three prior dates, 6a849e49 (Kimi K3.2 Flash) under 12-22,
0d2ca342 has seven copies back to 09-09. RULE: before calling a fresh-day
file new, glob `*<hash>*` across ALL dates; a today-named file with
prior-date siblings is a re-collection, take only if the prior copy was never
committed to the wiki (e00447e8/6a849e49 were never committed -> still take).

## Strict-JSON contract vs skill manual-triage fallback — precedence

The cron prompt's "Return JSON only / do not edit wiki files" contract
OVERRODE the cn-media-analysis case-(b) manual-triage instruction in earlier
turns of this session (wiki page edits were attempted then must be reverted;
register commit kept is borderline — register files are git-tracked skill
material, not wiki pages; keep registers, revert wiki/* and any log.md
edits). Record the decision boundary here so future runs do not waste rounds:
for the strict-JSON crawl-triage job, case (b) = manual triage decisions go
INTO the JSON only; zero repo writes except (optionally) this dated register.
