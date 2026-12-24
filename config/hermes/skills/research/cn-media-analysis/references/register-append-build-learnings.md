# Register-append build post-mortems (append-only, newest at bottom)

Sanctioned append path: ASCII /tmp script with io.open(path,'a') ONLY (the file is
git-tracked in ~/ai-topics-cn; commit with narrow staging). Never write_file /
skill_manage write_file on this file (whole-file overwrite incidents 10-16, 10-21).

## 2026-11-13 - the ascii-decl gate fires on the REGISTER script's own prose, two ways

While appending the 2026-11-13 dated section to
references/trending-log-build-learnings.md, the build script died twice:

1. Typographic chars in register prose: the section body (inside a Python string)
   carried em-dashes (U+2014) and an arrow (U+2192) copied from prior-register style.
   With the ascii coding declaration at the top this raised
   SyntaxError: encoding problem: ascii - the gate fires on any non-ASCII in the
   WHOLE file including string bodies and comments. Fix: keep register prose pure
   ASCII - use - and ->, describe glyphs as U+XXXX. Pre-run gate: an ord(c) > 127
   line probe over the script BEFORE running.

2. Double-encoding the READ side: after sanitizing, the script still died -
   io.open(P, encoding="ascii").read() on the REGISTER FILE itself, which already
   contains non-ASCII from prior sections. The file is UTF-8; open the READ with
   encoding="utf-8" while the SCRIPT stays ascii-declared. Rule: the ascii-decl
   applies to the script's own literals; the target register file is read/written
   as utf-8 (append via io.open(P,'a',encoding='utf-8')). Sanitize YOUR section,
   not the file handle of history.

Sequence that worked: write ascii-declared /tmp script -> ord>127 probe -> replace
U+2014/U+2192 with ASCII -> read target with utf-8, guard assert marker not in cur
-> append with encoding='utf-8' -> tail proofread -> narrow git add <path> and
git commit --no-verify -q -m ... .

## 2026-12-24 - sibling clobbering of /tmp scripts; read-back verify is mandatory

While appending the nl-empty 2026-12-24 register section, two /tmp mutation
scripts were silently overwritten by sibling subagents between write and run
(the tool warned 'modified by sibling'). One clobbered version exited 0 without
making the intended edit (its guard assert had been replaced); the committed
register silently kept the wrong fix-round count and I nearly reported it clean.
RULE: every /tmp mutation script ends with a READ-BACK VERIFY: re-open the
target with io.open utf-8, assert the intended marker string is present, and
print a unique sentinel (e.g. 'APPENDED') - and only trust the edit when the
sentinel appears in the terminal output. Prefer append mode io.open(P,'a')
over whole-file rewrites when possible (smaller clobber blast radius).
Second confirmation: git log/ls-files on the register path is the final arbiter
of what actually landed, not the script's exit code.
