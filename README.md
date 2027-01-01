# tamada.serik

Homepage für **TAMADA SERIK** — Tamada, Sänger, Entertainer.
Statische Seite (HTML/CSS/JS, kein Build-Schritt), bereit für GitHub Pages.

---

## Schnellstart

Seite lokal ansehen:

```bash
python3 -m http.server 8000
# → http://localhost:8000
```

Alles, was du regelmäßig änderst, steht an **einer** Stelle:
**`assets/js/config.js`**

Leere Felder werden automatisch als Platzhalter dargestellt — die Seite bleibt also
immer funktionsfähig, auch wenn noch nichts eingetragen ist.

---

## Was wo eingetragen wird

### 1. Spotify
Aus `https://open.spotify.com/playlist/**21z1aHXXPzCI5xrRwXcPJc**?si=…`
brauchst du nur den fetten Teil. Ist bereits eingetragen.

### 2. YouTube
Pro Video die ID aus der URL (`watch?v=**ID**` oder `youtu.be/**ID**`).
Vorschaubilder holt die Seite automatisch von YouTube.

### 3. Instagram / TikTok
Einfach den Link zum Reel bzw. Video eintragen. Die Seite baut daraus den Player.
**Empfehlung:** zusätzlich ein eigenes Coverbild unter `thumb` angeben (z. B.
`assets/img/reel-1.jpg`) — Instagram und TikTok liefern keine frei nutzbaren
Vorschaubilder aus.

### 4. Shop: Buch + Videogruß
Beide Produkte stehen mit Titel, Preis, Bild und Link in `config.js`.
Der Button führt in den Shopify-Checkout.

**Warum kein Warenkorb auf der Seite?** Der Shopify-**Starter**-Plan gibt die
Storefront API nicht frei (der Headless-Kanal meldet „nicht kompatibel"). Dafür
wäre mindestens der Basic-Plan nötig — rund 30 € statt 5 € im Monat. Bei zwei
Produkten lohnt das nicht: Der Unterschied für den Käufer ist ein Klick.

**Umstieg später**, ab Basic: Headless-Kanal installieren, Storefront zu erstellen,
dann in `config.js` nur `domain`, `storefrontAccessToken` und pro Produkt die `id`
eintragen. Der Code schaltet dann von selbst auf den Buy Button mit Warenkorb um —
am Rest ändert sich nichts.

Produktbilder liegen unter `assets/img/shop/` im Repo statt bei Shopify. Das ist
schneller und vermeidet einen Fremdabruf bei jedem Seitenaufruf. Ändert sich ein
Produktfoto im Shop, muss es hier ersetzt werden.

### 5. Spreadshirt (Merch)
Spreadshirt bietet keinen Warenkorb zum Einbetten wie Shopify. Deshalb: schicke
Produktkacheln auf der Seite, Klick öffnet den Spreadshirt-Shop.
Nötig sind nur `shopUrl` und pro Artikel Titel, Preis, Bild und Link.

### 6. Bilder
Alle Flächen mit gestricheltem roten Rand sind Platzhalter. Ersetzen:
Bild nach `assets/img/` legen und im HTML bzw. in `config.js` referenzieren.

Empfohlene Formate:
| Stelle | Verhältnis | Vorschlag |
|---|---|---|
| Hero (Vollbild) | 16:9 oder größer | 2400 × 1350 |
| Porträt „Person“ | 4:5 | 1200 × 1500 |
| Reel-Cover | 9:16 | 810 × 1440 |
| Buch / Videogruß | 4:3 | 1200 × 900 |
| Hochzeit (Hintergrund) | 16:9 | 2400 × 1350 |

---

## Datenschutz

Externe Player (Spotify, YouTube, Instagram, TikTok) laden **erst nach Klick**.
Das ist Absicht — so fließen keine Daten, bevor der Besucher zustimmt.
Die Zustimmung merkt sich der Browser lokal.

`impressum.html` und `datenschutz.html` sind **Entwürfe mit Platzhaltern**.
Beide müssen vor dem Livegang mit echten Daten gefüllt und geprüft werden.

Optional für maximale Sauberkeit: Google Fonts lokal einbinden statt von Google laden
(Schriften herunterladen, nach `assets/fonts/` legen, `@font-face` in `style.css`).

---

## QR-Codes fürs Songbook

Adressen nach dem Muster `/lied/<kurzname>/` leiten sofort zu einem Video
weiter. Sie sind für die QR-Codes im gedruckten Songbook gedacht, stehen
nirgends verlinkt und tragen `noindex`.

### Neues Lied eintragen — im Browser, ohne Programme

Das geht komplett auf github.com, ohne irgendetwas zu installieren.

1. **[songlinks.json öffnen](https://github.com/ulikeevents/tamada.serik/edit/main/songlinks.json)**
   (oder im Repo auf die Datei klicken und auf den Stift oben rechts)

2. Bei `"lieder"` eine Zeile ergänzen. **Komma hinter der vorherigen Zeile
   nicht vergessen:**

   ```json
   "lieder": {
     "silvester-k7m": { "titel": "Silvester", "url": "https://…" },
     "pflege-49e":    { "titel": "In der Pflege", "url": "https://…" },
     "neuer-name-x4k": { "titel": "Mein neues Lied", "url": "https://youtube.com/shorts/ABC" }
   }
   ```

3. Unten **„Commit changes"** klicken.

Fertig. GitHub erzeugt die Seite selbst und veröffentlicht sie — nach etwa
einer Minute ist `tamadaserik.com/lied/neuer-name-x4k/` erreichbar.

**Den Kurznamen frei wählen**, nur Kleinbuchstaben, Ziffern und Bindestriche.
Das angehängte Kürzel (`-x4k`) hält Adressen auseinander und macht sie schwer
zu erraten — einfach drei zufällige Zeichen.

**Ein Lied ohne `url`** ist erlaubt: `{ "titel": "Kommt bald", "url": "" }`.
Die Adresse existiert dann schon und zeigt einen freundlichen Hinweis. So lässt
sich ein QR-Code drucken, bevor das Video online ist.

**Ziel später ändern:** einfach die `url` überschreiben. Der Kurzname bleibt,
gedruckte Codes funktionieren weiter.

#### Wenn etwas schiefgeht

Ein Tippfehler im JSON oder ein gelöschter Eintrag lässt die Veröffentlichung
fehlschlagen — **die Website bleibt dann unverändert online**, es geht nichts
kaputt. Nachsehen kannst du unter
**[Actions](https://github.com/ulikeevents/tamada.serik/actions)**: ein rotes
Kreuz heißt, die Änderung kam nicht durch. Die Fehlermeldung sagt, woran es lag.

Häufigste Ursachen: fehlendes oder zu viel gesetztes Komma, oder eine Adresse
aus `songlinks.json` entfernt (das verhindert das Skript absichtlich).

### Am eigenen Rechner

Wer Python hat, kann es auch lokal erzeugen:

```bash
python3 tools/build-songlinks.py          # Seiten erzeugen
python3 tools/build-songlinks.py --check  # nur prüfen
```

Ein Eintrag ohne `url` erzeugt die Adresse trotzdem — sie zeigt dann einen
freundlichen Hinweis statt weiterzuleiten. So kann ein QR-Code schon gedruckt
werden, bevor das Video online ist.

> **Gedruckte Adressen werden nie umbenannt oder gelöscht.** Nur das Ziel
> ändert sich. Das Skript bricht ab, wenn eine bereits erzeugte Adresse aus
> `songlinks.json` verschwindet. Siehe `CLAUDE.md`.

Unbekannte Adressen landen auf `404.html`, die einen Hinweis zeigt, wenn der
Pfad nach einem QR-Code aussieht.

---

## Veröffentlichen

Die Seite liegt auf **https://tamadaserik.com** und wird von GitHub Pages
ausgeliefert. Jeder Push auf `main` geht über
`.github/workflows/pages.yml` automatisch live — rund eine Minute später.

### Wie die Domain angebunden ist

| Wo | Eintrag | Wert |
|---|---|---|
| STRATO DNS | A (Apex) | `185.199.108.153` |
| STRATO DNS | CNAME `www` | `ulikeevents.github.io` |
| Repo | `CNAME` | `tamadaserik.com` |
| GitHub | Settings → Pages → Custom domain | `tamadaserik.com` |
| GitHub | Enforce HTTPS | aktiv |

Das Zertifikat stellt GitHub selbst aus und erneuert es automatisch. Bei
STRATO wird **kein** SSL gebucht — STRATO-Zertifikate funktionieren laut
deren eigener Hilfe nicht, sobald ein eigener A-Record gesetzt ist.

Beim A-Record bietet STRATO nur ein IP-Feld an, deshalb steht dort nur eine
der vier GitHub-Adressen. Das reicht: Die Codes im Songbook zeigen auf die
Domain, nicht auf die IP — ein Wechsel wäre ein Feld in der STRATO-Oberfläche.

`ulikeevents.github.io/tamada.serik/` leitet auf die eigene Domain weiter,
alte Links bleiben also gültig.

### Finger weg von diesen DNS-Einträgen

Auf derselben Domain laufen Dienste, die nichts mit dieser Seite zu tun haben:

- `track.tamadaserik.com` → CNAME auf `fanlink.tv` (Musik-Smartlinks)
- **MX** → `smtpin.rzone.de` (E-Mail)
- **TXT** → `facebook-domain-verification=…`

---

## Aufbau

```
index.html            Startseite (alle Sektionen)
impressum.html        Pflichtangaben (Entwurf)
datenschutz.html      Datenschutzerklärung (Entwurf)
assets/css/style.css  Gestaltung
assets/js/config.js   ← hier trägst du alles ein
assets/js/site.js     Logik (Player, Shop, Formular)
assets/img/           Bilder
```

## Gestaltung

| | |
|---|---|
| Schwarz | `#0a0a0a` |
| Rot | `#e10600` (Hover `#ff1a10`) |
| Überschriften | Anton, gescherter Pinselstrich-Look |
| Fließtext | Barlow |

Der Pinselstrich hinter den Überschriften ist ein SVG-Filter (`#roughen` in `index.html`) —
kein Bild. Er passt sich jeder Textlänge automatisch an. Mit `baseFrequency` und `scale`
lässt sich die Rauheit einstellen.
