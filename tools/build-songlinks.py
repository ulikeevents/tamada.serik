#!/usr/bin/env python3
"""
Erzeugt aus songlinks.json die Weiterleitungsseiten unter lied/<kurzname>/.

    python3 tools/build-songlinks.py          # erzeugen
    python3 tools/build-songlinks.py --check  # nur prüfen, nichts schreiben

Die Adressen stehen in gedruckten Songbüchern. Ein QR-Code lässt sich nicht
zurückrufen, deshalb bricht das Skript ab, sobald eine bereits erzeugte
Adresse aus songlinks.json verschwunden ist. Entfernen geht nur bewusst
über --erlaube-loeschen.
"""

import argparse
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

WURZEL = Path(__file__).resolve().parent.parent
DATEN = WURZEL / "songlinks.json"
ZIELORDNER = WURZEL / "lied"

KURZNAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fehler(text):
    print("FEHLER: " + text, file=sys.stderr)
    sys.exit(1)


def pruefe_url(url, kurzname):
    """Nur echte Web-Adressen. Sonst landet am Ende etwas in location.replace,
    das dort nichts zu suchen hat (javascript:, data: ...)."""
    teile = urlparse(url)
    if teile.scheme not in ("http", "https"):
        fehler(f"/lied/{kurzname}/ — Ziel muss mit http:// oder https:// beginnen: {url!r}")
    if not teile.netloc:
        fehler(f"/lied/{kurzname}/ — Ziel hat keinen Host: {url!r}")


def seite(kurzname, titel, url):
    """Weiterleitungsseite. Ohne JavaScript greift das meta-refresh,
    ohne beides bleibt der sichtbare Link."""
    t = html.escape(titel or kurzname)
    u_html = html.escape(url, quote=True)
    u_js = json.dumps(url)          # sicher escapet für den Skriptkontext
    sichtbar = html.escape(url if len(url) <= 60 else url[:57] + "…")

    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{t} — Tamada Serik</title>
<meta http-equiv="refresh" content="0; url={u_html}">
<script>location.replace({u_js});</script>
<style>
:root{{color-scheme:dark}}
body{{margin:0;min-height:100vh;display:grid;place-items:center;
  background:#0a0a0a;color:#fff;text-align:center;padding:24px;
  font-family:"Barlow","Helvetica Neue",Arial,sans-serif;line-height:1.6}}
.k{{font-size:.7rem;letter-spacing:.28em;text-transform:uppercase;
  color:#e10600;font-weight:700;margin:0 0 14px}}
h1{{font-family:"Anton","Arial Narrow",Impact,sans-serif;font-weight:400;
  font-size:clamp(2rem,7vw,3.2rem);text-transform:uppercase;line-height:.9;
  margin:0 0 18px;transform:skewX(-9deg)}}
p{{margin:0 0 22px;color:#a5a5aa}}
a.btn{{display:inline-block;background:#e10600;color:#fff;text-decoration:none;
  font-family:"Anton","Arial Narrow",Impact,sans-serif;font-size:1.1rem;
  letter-spacing:.06em;text-transform:uppercase;padding:.85em 1.8em;
  border-radius:4px;transform:skewX(-9deg)}}
a.btn:hover{{background:#ff1a10}}
a.roh{{display:block;margin-top:20px;color:#6f6f77;font-size:.8rem;
  word-break:break-all}}
</style>
</head>
<body>
<main>
  <p class="k">Tamada Serik</p>
  <h1>{t}</h1>
  <p>Wir leiten dich weiter zum Video.</p>
  <a class="btn" href="{u_html}">Video öffnen</a>
  <a class="roh" href="{u_html}">{sichtbar}</a>
</main>
</body>
</html>
"""


def seite_ohne_ziel(kurzname, titel):
    """Ein Eintrag ohne url. Die Adresse existiert schon, das Ziel fehlt noch —
    dann lieber eine ehrliche Seite als eine Weiterleitung ins Leere."""
    t = html.escape(titel or kurzname)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>{t} — Tamada Serik</title>
<style>
:root{{color-scheme:dark}}
body{{margin:0;min-height:100vh;display:grid;place-items:center;
  background:#0a0a0a;color:#fff;text-align:center;padding:24px;
  font-family:"Barlow","Helvetica Neue",Arial,sans-serif;line-height:1.6}}
.k{{font-size:.7rem;letter-spacing:.28em;text-transform:uppercase;
  color:#e10600;font-weight:700;margin:0 0 14px}}
h1{{font-family:"Anton","Arial Narrow",Impact,sans-serif;font-weight:400;
  font-size:clamp(2rem,7vw,3.2rem);text-transform:uppercase;line-height:.9;
  margin:0 0 18px;transform:skewX(-9deg)}}
p{{margin:0;color:#a5a5aa}}
a{{color:#e10600}}
</style>
</head>
<body>
<main>
  <p class="k">Tamada Serik</p>
  <h1>{t}</h1>
  <p>Das Video zu diesem Lied ist gleich hier.<br>Schau in ein paar Tagen nochmal vorbei.</p>
  <p style="margin-top:22px"><a href="../../">Zur Startseite</a></p>
</main>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="nur prüfen, ob die erzeugten Seiten aktuell sind")
    ap.add_argument("--erlaube-loeschen", action="store_true",
                    help="erlaubt das Entfernen bereits erzeugter Adressen")
    args = ap.parse_args()

    if not DATEN.exists():
        fehler(f"{DATEN.name} nicht gefunden")
    daten = json.loads(DATEN.read_text(encoding="utf-8"))
    lieder = daten.get("lieder")
    if not isinstance(lieder, dict):
        fehler("songlinks.json braucht ein Objekt unter 'lieder'")

    for kurzname, eintrag in lieder.items():
        if not KURZNAME.match(kurzname):
            fehler(f"Kurzname {kurzname!r} — erlaubt sind nur a–z, 0–9 und "
                   "Bindestriche dazwischen")
        if not isinstance(eintrag, dict):
            fehler(f"Eintrag {kurzname!r} muss ein Objekt sein")
        url = (eintrag.get("url") or "").strip()
        if url:
            pruefe_url(url, kurzname)

    # Schutz: was schon erzeugt wurde, ist womöglich gedruckt.
    vorhanden = {p.name for p in ZIELORDNER.iterdir()
                 if p.is_dir()} if ZIELORDNER.exists() else set()
    verwaist = sorted(vorhanden - set(lieder))
    if verwaist and not args.erlaube_loeschen:
        fehler(
            "Diese Adressen gibt es unter lied/, stehen aber nicht mehr in "
            "songlinks.json:\n  " + "\n  ".join("/lied/%s/" % v for v in verwaist) +
            "\n\nGedruckte QR-Codes zeigen womöglich darauf. Trag sie wieder ein,\n"
            "oder erzwinge das Entfernen bewusst mit --erlaube-loeschen."
        )

    ZIELORDNER.mkdir(exist_ok=True)
    veraltet, neu, unveraendert = [], [], 0

    for kurzname, eintrag in sorted(lieder.items()):
        url = (eintrag.get("url") or "").strip()
        titel = eintrag.get("titel", "")
        inhalt = seite(kurzname, titel, url) if url else seite_ohne_ziel(kurzname, titel)

        datei = ZIELORDNER / kurzname / "index.html"
        alt = datei.read_text(encoding="utf-8") if datei.exists() else None

        if alt == inhalt:
            unveraendert += 1
            continue
        if args.check:
            veraltet.append(kurzname)
            continue

        datei.parent.mkdir(parents=True, exist_ok=True)
        datei.write_text(inhalt, encoding="utf-8")
        (neu if alt is None else veraltet).append(kurzname)

    if args.check:
        if veraltet:
            fehler("Diese Seiten sind nicht auf dem Stand von songlinks.json:\n  "
                   + "\n  ".join(veraltet)
                   + "\n\nLauf:  python3 tools/build-songlinks.py")
        print(f"Alle {unveraendert} Seiten sind aktuell.")
        return

    ohne_ziel = [k for k, e in lieder.items() if not (e.get("url") or "").strip()]
    print(f"{len(lieder)} Adressen — {len(neu)} neu, {len(veraltet)} geändert, "
          f"{unveraendert} unverändert")
    for k in neu:
        print(f"  neu       /lied/{k}/")
    for k in veraltet:
        print(f"  geändert  /lied/{k}/")
    if ohne_ziel:
        print("\nNoch ohne Ziel (zeigen einen Hinweis statt weiterzuleiten):")
        for k in ohne_ziel:
            print(f"  /lied/{k}/")


if __name__ == "__main__":
    main()
