# Projektregeln — tamada.serik

Statische Website, kein Build-Schritt. Veröffentlicht über GitHub Pages aus
`main`. Eigene Domain: **`tamadaserik.com`** (Apex, in `CNAME` hinterlegt),
registriert bei STRATO. `www.tamadaserik.com` leitet GitHub selbst auf den
Apex um. Die alte Adresse `ulikeevents.github.io/tamada.serik/` leitet
ebenfalls auf die eigene Domain weiter.

Der Apex ist bewusst die Hauptadresse: Die QR-Adressen im gedruckten
Songbook werden dadurch so kurz wie möglich — `tamadaserik.com/lied/…`
statt mit `www.` davor.

---

## Unverrückbar: gedruckte Adressen

Die Adressen unter `/lied/…` stehen als QR-Codes in **gedruckten Songbüchern**.
Papier lässt sich nicht zurückrufen.

**Ein Kurzname, der einmal erzeugt wurde, wird nie umbenannt und nie entfernt.**

- Das **Ziel** (`url` in `songlinks.json`) darf jederzeit geändert werden.
  Zeigt ein Video woandershin, wird die URL ersetzt — der Kurzname bleibt.
- Wird ein Lied zurückgezogen, bleibt die Adresse bestehen und bekommt ein
  neues Ziel oder einen leeren `url`-Wert (dann erscheint ein Hinweis).
- Das gilt auch, wenn der Kurzname hässlich, doppelt oder erkennbar ein
  Tippfehler ist. Ein neuer Kurzname kommt dazu, der alte bleibt.

`tools/build-songlinks.py` bricht ab, sobald ein erzeugter Ordner unter `lied/`
nicht mehr in `songlinks.json` steht. Dieser Abbruch wird nicht mit
`--erlaube-loeschen` übergangen, ohne dass Serik es ausdrücklich für genau
diese Adresse gesagt hat.

---

## Pfad-Unabhängigkeit

Die Seite läuft unter der eigenen Domain an der Wurzel, über
`ulikeevents.github.io/tamada.serik/` aber weiterhin in einem Unterordner.
Beides muss funktionieren. Deshalb:

- **Keine absoluten Pfade** (`/assets/…`) in `href`, `src` oder CSS.
  Relativ verlinken, oder den Pfad im Skript aus dem Repo-Namen ableiten.
- `404.html` wird von GitHub Pages bei beliebiger Verschachtelung
  ausgeliefert. Ihr Startseiten-Link wird per JavaScript gesetzt; der
  Repo-Name `tamada.serik` steht dort als Konstante.
- Vor dem Veröffentlichen beide Fälle prüfen: Unterordner und Wurzel.

Auf der Domain laufen Dienste, die nichts mit dieser Seite zu tun haben und
bei DNS-Arbeiten unangetastet bleiben: `track.tamadaserik.com` (CNAME auf
`fanlink.tv`, Musik-Smartlinks), der MX-Record für E-Mail und der
TXT-Record der Facebook-Verifizierung.

---

## Suchmaschinen

- Jede Seite unter `/lied/…` trägt `noindex, nofollow, noarchive`.
- Die Lied-Adressen werden **nirgends verlinkt** — nicht in der Navigation,
  nicht im Footer, nicht in einer Sitemap. Sie existieren nur auf Papier.
- Sollte je eine `sitemap.xml` entstehen, bleibt `/lied/` draußen.
- Bewusst **keine** `Disallow`-Regel für `/lied/` in einer `robots.txt`:
  Ein gesperrter Pfad wird nicht gelesen, dann sieht die Suchmaschine das
  `noindex` nicht und darf die Adresse trotzdem listen. Das Meta-Tag wirkt
  nur, wenn die Seite abgerufen werden darf.

---

## Ablauf bei einem neuen Lied

Serik pflegt das selbst über die GitHub-Weboberfläche: nur `songlinks.json`
bearbeiten und committen. Der Workflow erzeugt die Seiten unter `lied/` und
schreibt sie ins Repository zurück. Diesen Weg nicht abschaffen.

Lokal: `python3 tools/build-songlinks.py`, erzeugte Seiten mitcommitten.

Der Kurzname ist frei wählbar, solange er nur `a–z`, `0–9` und Bindestriche
enthält. Das angehängte Kürzel (`silvester-k7m`) hält Adressen auseinander
und macht sie schwer zu erraten.

Die Seiten werden **committet**, nicht erst beim Veröffentlichen erzeugt: Eine
gedruckte Adresse darf nicht davon abhängen, dass ein Build-Schritt läuft.
`python3 tools/build-songlinks.py --check` meldet, wenn Erzeugtes und
`songlinks.json` auseinanderlaufen.

---

## Inhalte der Startseite

Alles Inhaltliche steht in `assets/js/config.js` — Videos, Shop, Kontakt,
Social. Leere Felder erscheinen als sichtbare Platzhalter, die Seite bricht
dadurch nie.

## Externe Player

Spotify, YouTube, Instagram und TikTok laden **erst nach einem Klick**. Das
bleibt so: Es verhindert, dass beim bloßen Seitenaufruf Daten an diese
Anbieter fließen. Die Einwilligung merkt sich der Browser lokal.

## Rechtstexte

`impressum.html` und `datenschutz.html` enthalten noch Platzhalter in eckigen
Klammern — offen sind der bürgerliche Name und die Prüfung der c/o-Anschrift.
Diese Platzhalter nicht mit erfundenen Angaben füllen.
