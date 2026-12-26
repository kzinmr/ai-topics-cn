# Strict-JSON triage run learnings — 2026-11-21

Run: crawl-triage, run_id 20261121T090216Z, 2026-11-21 09:02 UTC.
Shape: skip-only isomorphic run. 60 candidates -> hash-dedupe 60->8
(53x aafeba3f 2017-12 saturation recollection + 7x 暂无内容 V2EX),
zero takes, zero repo writes. 36kr/zhihu zero-volume: 42nd consecutive
(unbroken since 2026-10-25). Same-day active-crawl commits (e5305ee,
2018d28) + trending report (b02e970) already covered the durable
topics.

## Three new leak-birth sites (all caught pre-delivery, 4 fix rounds)

### (i) The surrogate pre-grep is itself a surrogate
The documented guard `re.search(r"\\ud[89a-f]", json.dumps(out))`
(11g(i)/11i recipe) dies its own assert when the checkpoint echo
carries a legit astral emoji. `json.dumps` with the ensure_ascii=True
default emits the emoji as the LITERAL text `\ud83d\ude0e` — which the
pattern matches — so the guard fires forever on a CLEAN file.
CORRECT SHAPE (per-char scan, never a pattern):
    for ch in json.dumps(out):
        assert not (0xD800 <= ord(ch) <= 0xDFFF)
A real lone surrogate only exists in-memory; the dumps form is plain
ASCII text and cannot contain one — this check is a belt for hand-built
strings, and the pattern form is the bug.

### (ii) Hand-typed katakana/shinjitai inside U() chains are recall events
U() chains (single-codepoint helpers) fix the put()-expect hop, but each
U(0xXXXX,...) group is still typed from memory. This run shipped:
  - U(0x91CD,0x590D) = 重复 (CN double forms) for intended 重複
  - U(0x8138,0x76EE) = 脸目 for intended 節目
  - a 4-round katakana cascade for intended シャープ:
    しぱース -> シャワース -> (fix re-type) -> still ー/su swap
Range/deny/put gates are ALL blind to valid-kanji/valid-katakana wrong
words. Rules (extends 11q/11r):
  1. Prefer a 2-kanji committed-form synonym over a katakana
     transliteration for any non-trivial word (this run's fix:
     同一ファイル名で再収集 — pure committed-register 2-kanji words —
     beating any シャープ-style coinage).
  2. If a katakana word mis-renders on the FIRST flow readback, SWAP THE
     WORD entirely. Do NOT re-type the same word's morae a second time —
     the re-type is where the new leak is born (3x confirmed this run).

### (iii) Astral whitelist must be in the range audit BEFORE the first run
The 😎 (U+1F60E) in the 482452ae V2EX title died the range gate on round
1. Build the whitelist at the top of the script, not as an afterthought
patch:
    RANGES = ((0x3000,0x30FF),(0x4E00,0x9FFF),(0xFF00,0xFFEF),
              (0x1F300,0x1FAFF),(0x2000,0x206F))
(11-04 already established the astral whitelist; it keeps getting
dropped from the inline recipe — write it first, patch zero times.)

## One-round win to keep
Verbatim title/path echo via json.load of the checkpoint file +
chr()-tuple U() chains for ALL hand-authored prose = zero title-echo
leaks this run (the 11-20 grab-verbatim rule held cleanly; the only
leaks were in hand-composed reason/summary sentences).
