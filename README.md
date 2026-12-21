# Worldfounders – Übersetzungen / Translations

Hier entstehen die Übersetzungen für **Worldfounders**, ein Aufbau- und Strategiespiel von
Robkas Playable Studio. Jede und jeder kann mithelfen. Wer mitmacht, wird im Spiel unter
„Über das Spiel“ namentlich genannt.

*English below.*

## Stand

<!-- Pflege: bei jedem Abgleich mit einer neuen Spielversion die folgende Zeile anpassen
     (Liste „Neue Version“ in docs/architektur.md, Abschnitt 9, im Spiel-Repo). -->
**Abgeglichen mit Spielversion 0.10.0** (Prototyp 10 „Verstehen und Durchblick“). Die neuen Texte aus 0.6.1 bis 0.10.0 sind ins Englische übersetzt, in den Community-Sprachen noch offen (rund 1.020 je Sprache). Neue Texte einer Spielversion kommen als
eigener Commit „Abgleich mit Spielversion …“ hierher.

| Sprache | Datei | Status |
|---|---|---|
| Deutsch | (Quelltext im Spiel) | Original |
| English | `locale/en.po` | vom Studio gepflegt |
| 简体中文 | `locale/zh_CN.po` | Community-Übersetzung, maschinell vorübersetzt |
| Русский | `locale/ru.po` | Community-Übersetzung, maschinell vorübersetzt |
| Español | `locale/es.po` | Community-Übersetzung, maschinell vorübersetzt |
| Português (Brasil) | `locale/pt_BR.po` | Community-Übersetzung, maschinell vorübersetzt |
| Français | `locale/fr.po` | Community-Übersetzung, maschinell vorübersetzt |
| 日本語 | `locale/ja.po` | Community-Übersetzung, maschinell vorübersetzt |
| 한국어 | `locale/ko.po` | Community-Übersetzung, maschinell vorübersetzt |
| Polski | `locale/pl.po` | Community-Übersetzung, maschinell vorübersetzt |
| Türkçe | `locale/tr.po` | Community-Übersetzung, maschinell vorübersetzt |
| Italiano | `locale/it.po` | Community-Übersetzung, maschinell vorübersetzt |

Alle Texte sind vorhanden, aber die Vorübersetzung ist maschinell und braucht Menschen, die
die Sprache wirklich sprechen. Einträge mit dem Kommentar `# maschinell vorübersetzt` hat noch
niemand geprüft.

## So hilfst du mit

1. Repository forken (oder direkt im Browser auf GitHub eine `.po`-Datei bearbeiten).
2. Übersetzung verbessern. Ein Eintrag sieht so aus:
   ```po
   #. EN: Trade agreement
   msgid "Handelsabkommen"
   msgstr "Accord commercial"
   ```
   `msgid` ist der deutsche Originaltext, nicht ändern. `#. EN:` ist die englische Hilfe.
   Nur `msgstr` übersetzen.
3. Wenn du einen Eintrag geprüft hast, die Zeile `# maschinell vorübersetzt` darüber löschen.
4. Deinen Namen (oder Nickname) in der Kopfzeile der Datei bei `X-Translators` eintragen,
   durch Komma getrennt. So erscheinst du in den Credits.
5. Pull Request öffnen. Eine automatische Prüfung meldet kaputte Platzhalter.

Werkzeuge wie [Poedit](https://poedit.net) (kostenlos) zeigen die Dateien übersichtlich an.

## Regeln

- **Platzhalter** wie `{0}`, `{1:0.#}` oder `{2:N0}` genau so übernehmen. Die Reihenfolge im
  Satz darf sich ändern, die Zahl in der Klammer nicht.
- **Leerzeichen** am Anfang oder Ende eines Textes beibehalten (die Texte werden zusammengesetzt).
- **Eigennamen werden nie übersetzt**: Namen von Staaten, Siedlungen, Provinzen, Staatenbünden
  und Personen aus dem Spiel, das Studio „Robkas Playable Studio“, „Hier Juckelts“, Godot.
  Sie bleiben in lateinischer Schrift, auch auf Chinesisch, Japanisch, Koreanisch und Russisch.
- **Keine realen Länder, Institutionen oder Himmelskörper** einbauen. Die Spielwelt ist fiktiv.
- **„T“** ist das Währungszeichen für Taler und bleibt „T“.
- Den Stil des Spiels treffen: sachlich, freundlich, kurz. Zeit: ca. 1650–1900 am Anfang.
- Fachbegriffe einheitlich halten, siehe [GLOSSAR.md](GLOSSAR.md).

## Rechtliches

Mit einem Beitrag erklärst du dich mit den [Beitragsbedingungen](BEITRAGSBEDINGUNGEN.md)
einverstanden: Du überlässt Robkas Playable Studio deine Übersetzung zur Nutzung im Spiel und
wirst dafür in den Credits genannt.

---

## English

This repository holds the translations of **Worldfounders**. Everyone is welcome to help, and
every contributor is credited by name in the game under “About”.

- `msgid` is the German original (do not change it), `#. EN:` is an English hint,
  translate only `msgstr`.
- Remove the `# maschinell vorübersetzt` (“machine pre-translated”) line once you have
  reviewed an entry.
- Add your name or nickname to `X-Translators` in the file header to appear in the credits.
- Keep placeholders such as `{0}` or `{1:0.#}` exactly, keep leading/trailing spaces.
- Proper names (states, settlements, provinces, leagues, people, the studio) are never
  translated and stay in Latin script. No real-world countries or institutions.
- Use the terms in [GLOSSAR.md](GLOSSAR.md) consistently.
- By contributing you accept the [contribution terms](BEITRAGSBEDINGUNGEN.md).

The texts match game version **0.10.0** (prototype 10 “Understanding and overview”). About 1,020 new texts per community language are still untranslated.

Open a pull request; an automatic check reports broken placeholders.
