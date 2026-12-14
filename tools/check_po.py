#!/usr/bin/env python3
"""Checks translation files: placeholders, leading/trailing spaces, line breaks, file syntax.

Usage: python3 tools/check_po.py [locale/xx.po ...]   (default: all locale/*.po)
Exit code 1 if a problem is found. Used by the GitHub Action on every pull request.
"""
import glob
import re
import sys

PLACEHOLDER = re.compile(r"\{(\d+)(?:[:,][^}]*)?\}")
# Full-width punctuation may replace a leading/trailing space in CJK texts.
CJK_EDGE = "，。：；、（）・「」"


def unquote(s):
    """Turns the quoted parts of a PO line into text (handles \\n, \\t, \\", \\\\)."""
    out, i = [], 0
    s = s[1:-1]
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(n, n))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def entries(path):
    """Yields (line, msgctxt, msgid, [msgstr...]) for every non-obsolete entry."""
    cur, field, start = {}, None, 0
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    for no, raw in enumerate(lines + [""], 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            if "msgid" in cur:
                yield start, cur.get("msgctxt"), cur["msgid"], [v for k, v in sorted(cur.items()) if k.startswith("msgstr")]
            if not line:
                cur, field = {}, None
            continue
        m = re.match(r'^(msgctxt|msgid_plural|msgid|msgstr(?:\[\d+\])?)\s+(".*")$', line)
        if m:
            if m.group(1) == "msgctxt" and "msgid" in cur:
                yield start, cur.get("msgctxt"), cur["msgid"], [v for k, v in sorted(cur.items()) if k.startswith("msgstr")]
                cur = {}
            field = m.group(1)
            if field in ("msgctxt", "msgid") and not cur:
                start = no
            cur[field] = unquote(m.group(2))
        elif line.startswith('"') and field:
            cur[field] += unquote(line)
        else:
            raise SyntaxError(f"{path}:{no}: unerwartete Zeile / unexpected line: {raw}")


def check(path):
    problems = 0
    for no, ctx, mid, strs in entries(path):
        if not mid:
            continue  # header
        want = set(PLACEHOLDER.findall(mid))
        for s in strs:
            if not s:
                continue  # untranslated is fine
            def bad(msg):
                nonlocal problems
                problems += 1
                print(f"{path}:{no}: {msg}\n    de: {mid!r}\n    xx: {s!r}")
            if set(PLACEHOLDER.findall(s)) != want:
                bad("Platzhalter passen nicht / placeholders differ")
            if mid.startswith(" ") != s.startswith(" ") and not s[:1] in CJK_EDGE:
                bad("Leerzeichen am Anfang / leading space")
            if mid.endswith(" ") != s.endswith(" ") and not s[-1:] in CJK_EDGE:
                bad("Leerzeichen am Ende / trailing space")
            if mid.count("\n") != s.count("\n"):
                bad("Anzahl Zeilenumbrüche / number of line breaks")
    return problems


def main():
    files = sys.argv[1:] or sorted(glob.glob("locale/*.po"))
    total = 0
    for f in files:
        try:
            total += check(f)
        except SyntaxError as e:
            print(e)
            total += 1
    print(f"{len(files)} Dateien geprüft, {total} Probleme." if total else f"{len(files)} Dateien geprüft, alles in Ordnung.")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
