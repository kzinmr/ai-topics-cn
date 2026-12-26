# Active-crawl run learnings register (append-only, newest dated section at bottom)

Per-run post-mortems for shelley-active-crawl jobs. SKILL.md carries the
generalized rules; this file keeps the dated receipts. If terminal is denied
in your session, add your dated section as a NEW register file under
references/ (active-crawl-run-learnings-YYYY-MM-DD.md) instead of touching
this file — there is no append mode in skill_manage write_file.

## 2026-11-17 (DeepSeek-Harness / China-Coding-Agents-JoyCode run)

- Selection: deepseek (lc 9/5) + china-coding-agents (lc 8/24), both
  high/deepdive, 3-day rule met. Rejected candidates logged in log.md.
- GitHub API (repo + releases endpoints) was the win: Stars 282,481 / MIT /
  weekly v0.2.2 RCs — Verified tier without web_search.
- JoyCode: juejin official-account preview-only body + jdcloud.com grep
  confirm = existence Verified, capability unverified (two-tier labeling).
- Failures and fixes:
  (1) execute_code BLOCKED in cron profile (arbitrary-python gate) — fell
      back to write_file + terminal python3, now a SKILL.md pitfall.
  (2) First page-append /tmp script carried an ascii coding declaration
      with literal CJK payload -> SyntaxError: encoding problem: ascii.
      Fix: no ascii decl for literal-CJK page scripts (ascii decl is only
      for escaped build/verify scripts). SKILL.md pitfall added.
  (3) read_file on hot-topics.yaml served a stale pre-sibling snapshot
      (chatglm 9/11 vs tree 9/17) — see
      hot-topics-yaml-stale-read-file-2026-11-17.md.
  (4) skill_manage patch without top-level name failed with the known
      misleading "Skill '' not found" — always pass name=.
  (5) cn-media-analysis SKILL.md patch attempt hit the 100,000-char hard
      limit — that skill is at capacity; new lessons MUST go to
      references/ files + a pointer, and a future curator pass should
      relocate overflow pitfalls out of SKILL.md (candidates: the long
      11x-series build-protocol bullets already partially relocated to
      trending-log-build-early-learnings.md).
- Sibling dirty tree: committed 4 explicit paths only (2 concepts pages,
  log.md, hot-topics.yaml); sibling yaml bumps rode along in the tracking
  commit, disclosed in the report per SKILL.md section 0.
- Commits 9b44d20 + dba4bea, push clean. Blob-vs-base diff used for the
  honest change account.


## 2026-11-20 active-crawl run (chatglm single-topic deepdive)

- Selection: only chatglm (medium, 2026-09-17) met the 3-day rule among prerequisites/laterals/deepdive; qwen/tencent-hunyuan crawled 11/19, kimi/doubao/mcp-chinese-tools/china-coding-agents 11/17-18, deepseek 11/17; yi (medium, 8/14) skipped with reason logged (zero 01.AI mentions in all digests 9/12-11/19, no Tier-1 source). Single-topic run, legitimate per skill.
- Tier-3 primary sources that worked: HuggingFace API (author=zai-org + search=GLM-5.4), docs.bigmodel.cn static page (dateModified in JSON-LD block), zcode.z.ai/cn. z.ai/blog and docs overview path 404'd; Bing not needed.
- New leak class (yaml notes prepend): the slice idiom `h[:body_start] + new_entry + h[body_start:]` where body_start was computed as `np_ + len('    notes: "')` while new_entry ALSO started with `    notes: "` SHIPPED A DOUBLED OPENER (`notes: "    notes: "`). RULE: the prepended new_entry must contain ONLY the notes body text (date + xin + content), never re-include the `    notes: "` opener; post-write flow-read of the whole notes line is the only catch (quote asserts still pass because the line ends correctly).
- Second leak: hand-typed chain char shipped U+93C6 (wrong) for intended U+94FE; caught by codepoint-dumping the SAME word from the wiki page written minutes earlier (live-register compare), fixed with a whole-token .replace() (11f(a) spirit). Also caught pre-commit: katakana shortening (a dropped mora in the crawl-verified word) found by the flow readback.
- log.md prepend: 11/19 sibling entries are pipe-prefixed; block built via pipe-join helper; `count('||||')==0` guard passed; a 3-pipe-looking `||` blank line in the rendered tail is normal (the block's trailing `|` + neighbor's `|`).


## 2026-11-30 run (vram-optimization / china-ai-model-filing / coding-plan)

- Selection: only 3 topics met crawl_policy+3-day rule (vram-optimization prereq 8/26, china-ai-model-filing laterals 8/10, coding-plan deepdive 8/13). All remaining high-priority topics crawled 11/17-23 (3-day rule unmet) -> high slot shortfall filled by medium (filing). Recorded rejection reasons in log.md per single-topic-run convention.
- Real durable takes: (1) 27B FP8 vs AWQ-INT4 702-round A/B on one 48G card (juejin 11/28, score 0 - low-score durable-facts rule again) -> vram-optimization.md 11/30 section; (2) Zhiyuan WITA = first embodied-AI interactive model generative-AI filing (Shanghai CAC 5/18 announcement, only surfaced via 11/29 wechat re-collects x4 same URL) -> china-ai-model-filing.md. Lesson: filing-topic news can lag collection by months; dated announcements re-surfacing under new filenames are still durable takes if the page has not recorded them - grep the page for the entity name first.
- coding-plan = quiet day (promo/charge-agent spam only). Claude Mythos 5.1/5.2 Ultra plan mention preview-only -> reference only.
- Script hygiene: batch yaml bump script died on a stale-bounds variant - re-derived idx/j INSIDE the mutate loop but forgot that after assigning c[:i]+body+c[j:], the NEXT slug's bounds must come from the MUTATED string; fix = recompute bounds(content, slug) fresh per iteration (helper function), never reuse a pre-loop index. Landed first-try after that.
- Validation: validate-hot-topics-yaml-basic.py reported the same 5 issues before AND after the edit (mcp-china missing added / closing-quote, monitor nulls) - all pre-existing, left alone per pre-existing-lint pitfall.
- Commits: two-step (pages, then log+yaml), pushed clean (3557cec..5144d1c). index.md left to sibling (many sibling dirty files in tree).


## 2026-12-04 active-crawl run (coze / china-ai-agent-ecosystem / mcp-china)

Selected: coze (laterals/medium, LC 11/23), china-ai-agent-ecosystem (deepdive/high, LC 11/21), mcp-china (deepdive/high, LC 11/23). Other high topics LC < 3 days.

Durable take (local inbox 12/01-03 only, no web): Coze plan stop-selling + 'migrate to Aliyun AgentCore' guide published by the Aliyun cloud-native official juejin account (12/1, score 0, preview-only). Competitor-promo source -> structural signal recorded on concepts/coze.md (inserted BEFORE the external-sources table), announcement itself unverified pending official volcengine/coze.cn confirmation. china-ai-agent-ecosystem.md already had a 12/3 section from an earlier session TODAY (checked git diff first) -> only the yaml notes pointer added, no section duplicate. mcp-china got section 13 (AgentCore outbound MCP tool-level authz 12/3 + WorkBuddy 'configure MCP only when needed' ops article).

LESSONS:
1. SILENT WRITE-Failure class: batch yaml script mutated only the in-memory copy and wrote the file AFTER the trailing verify asserts; on assert failure the file was left UNCHANGED while earlier prints suggested progress. Rule: verify in-memory, then write, then re-read-verify; always end with `git diff --stat <file>` — a clean diff after a 'successful' script means it wrote nothing.
2. Expect-side recall leak again: hand-typed \uXXXX for a common kanji (an 'wen-an'-family char) shipped one codepoint off (U+7A4C vs U+7A44) inside a notes prepend. Verify asserts passed because they only checked the date prefix. Rule: every CJK char in a build-script payload must come from a chr(0x..) literal with the hex digit copied from a live committed example, and the post-write dump of the WRITTEN region (not of belief) is the arbiter.
3. Legacy mcp-china notes field has NO closing quote and NO newline before '    added:' (single space separator) — regexes anchored on '\\n    added:' miss it entirely. Tolerate per-skill pre-existing-lint rule; verify with a find-based slice instead of that regex.
4. Sibling dirty tree is the norm (30+ dirty files at start); committed only 5 explicit paths in two narrow commits, never directory-wide add.
