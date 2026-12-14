#!/usr/bin/env python3
"""Writes CONTRIBUTORS.md from the X-Translators header of every locale/*.po file."""
import glob
import re

NAMES = {"en": "English", "zh_CN": "简体中文", "ru": "Русский", "es": "Español", "pt_BR": "Português (Brasil)",
         "fr": "Français", "ja": "日本語", "ko": "한국어", "pl": "Polski", "tr": "Türkçe", "it": "Italiano"}

rows = []
for path in sorted(glob.glob("locale/*.po")):
    code = path.split("/")[-1][:-3]
    text = open(path, encoding="utf-8").read()
    m = re.search(r'"X-Translators:\s*(.*?)\\n"', text)
    if m and m.group(1).strip():
        rows.append(f"| {NAMES.get(code, code)} | {m.group(1).strip()} |")

with open("CONTRIBUTORS.md", "w", encoding="utf-8") as f:
    f.write("# Mitwirkende / Contributors\n\n")
    f.write("Die Namen in den Credits des Spiels stammen aus der Kopfzeile `X-Translators` der jeweiligen\n")
    f.write("`.po`-Datei. Diese Liste wird bei jedem Abgleich automatisch daraus erzeugt.\n\n")
    f.write("| Sprache | Mitwirkende |\n|---|---|\n")
    f.write("\n".join(rows) if rows else "| (noch keine) | |")
    f.write("\n")
