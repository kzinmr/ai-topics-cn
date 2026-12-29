#!/usr/bin/env python3
# -*- coding: ascii -*-
"""Lexicon probe for CJK log/[SKIP] appends.

Usage: python3 lexicon_probe.py <committed-file> < tokens.json
  tokens.json = JSON array of strings; each string is a candidate CJK token
  written with SINGLE-backslash escape sequences (json.load decodes them).
  NOTE (fixed 2026-12-29): this docstring previously contained a literal
  backslash-u escape text which crashed the script at parse time under the
  coding: ascii declaration (SyntaxError: unicodeescape). Never write raw
  backslash-u sequences in an ascii-declared file, docstrings included.

For each token prints: codepoint tuple + committed occurrence count.
RULE (wiki-entity-upgrade 2026-12-27 addenda): majority committed shape wins;
count==0 tokens go to romaji/ASCII, not to a hand-built chr() tuple.
Run BEFORE writing any /tmp append builder so every token is a copy event.
"""
import io
import json
import sys


def cp_table(word):
    return " ".join("U+%04X" % ord(c) for c in word)


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("usage: lexicon_probe.py <committed-file> < tokens.json\n")
        return 2
    path = sys.argv[1]
    s = io.open(path, encoding="utf-8").read()
    tokens = json.load(sys.stdin)
    if not isinstance(tokens, list):
        sys.stderr.write("tokens.json must be a JSON array of strings\n")
        return 2
    for tok in tokens:
        c = s.count(tok)
        flag = "OK" if c > 0 else "ABSENT->ROMAJI"
        sys.stdout.write("%-16s %3d  %s  |  %s\n"
                         % (flag, c, cp_table(tok),
                            tok.encode("unicode_escape").decode("ascii")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
