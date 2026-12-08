# Website-Neubau: Priska Jessberger – Bewegung in Harmonie

Eine statische Website aus HTML, CSS und etwas JavaScript. Sie braucht kein CMS und keine Datenbank, setzt keine Cookies und bindet kein Tracking ein. Sie lädt schnell und kann bei jedem Webhoster liegen.

## Seiten
| Datei | Bereich |
|---|---|
| `index.html` | Startseite (Leitmotiv „Wie möchtest du dich mit 100 fühlen?“) |
| `ueber-mich.html` | Über mich |
| `personal-training.html` | Personal Training / 1:1 Begleitung |
| `health-club.html` | Health Club (× Healing Humans Academy) |
| `onlinekurse.html` | Onlinekurse |
| `kundenstimmen.html` | Kundenstimmen |
| Shop | externer Link zu Ablefy (in Navigation, Angebotskarten, Onlinekurse und Footer) |
| `impressum.html`, `datenschutz.html` | nur im Footer, **noch mit Platzhaltern** |
| `en/…` | englische Fassung aller Seiten (`index`, `about`, `personal-training`, `health-club`, `online-courses`, `testimonials`, `legal-notice`, `privacy`) |

Im Footer sitzt ein Schieber DE | EN. Er führt jeweils auf dieselbe Seite in der anderen Sprache.

## Inhalte ändern
1. Texte stehen in `_build/pages/*.html` (Deutsch) und `_build/pages/en/*.html` (Englisch), jeweils nur der Seiteninhalt. Eine Änderung bitte immer in beiden Sprachen machen.
2. Navigation, Footer, Seitentitel, Shop-Link, E-Mail und Telefon stehen oben in `_build/build.py` (Texte für beide Sprachen).
3. Danach im Projektordner `python3 _build/build.py` ausführen. Das Skript erzeugt alle Seiten, `sitemap.xml` und `robots.txt` neu.

Farben und Schriften stehen in `assets/css/styles.css` unter `:root`. Die Schriften Fraunces und Figtree liegen lokal im Ordner, sodass keine Verbindung zu Google Fonts entsteht.

## Vor dem Livegang zu klären
- [x] Impressum und Datenschutzerklärung von der alten Website übernommen (wörtlich, Stand 12/2026)
- [x] Kontaktdaten vereinheitlicht: Roethestraße 13, 79312 Emmendingen, +49 1515 4143690 (Schreibweise „Roethestraße“ bzw. „Röthestraße“ bitte prüfen)
- [x] Datenschutzerklärung auf die neue Website angepasst: keine Cookies, kein Tracking, lokale Schriften, ablefy, TDDDG
- [ ] **Datenschutz, Platzhalter füllen:** Name und Anschrift des Hosters, Löschfrist der Logfiles und die Aussage zum Auftragsverarbeitungsvertrag (steht in eckigen Klammern)
- [ ] **Datenschutz rechtlich prüfen lassen** (Generator wie eRecht24 oder Fachperson)
- [x] Impressum bereinigt: Absatz zur eingestellten EU-Streitbeilegungsplattform und der überholte Hinweis zum LG-Hamburg-Urteil von 1998 entfernt
- [ ] **Shop-Link** prüfen: `https://myablefy.com/s/priska-jessberger` (dorthin leitet der alte elopage-Link weiter)
- [ ] **Healing Humans Academy**: Logo und Link einbauen, wenn gewünscht (bisher nur als Text mit „HH“-Zeichen)
- [ ] **Neue Fotos**: Die Bilder stammen von der alten Website (400 × 600 px). Neue, größere Fotos aus Training und Health Club würden deutlich mehr wirken.
- [ ] **Logo als Vektordatei** (SVG) nachliefern. Bisher wird das Ring-Zeichen als PNG genutzt.
- [ ] **Kontakt**: Erstgespräch-Buttons öffnen eine E-Mail. Für ein Formular oder Terminbuchungs-Tool wäre ein Zusatzdienst nötig.
- [ ] **Kundenstimmen** sind wörtlich übernommen. Weitere Stimmen nur nach Freigabe ergänzen.
- [ ] **Station „Tanz- und Bewegungspädagogin“** in der Zeitachse auf „Über mich“ stammt von der alten Website, nicht aus dem Briefing: kurz bestätigen.
- [x] 12 Google-Rezensionen auf „Kundenstimmen“ ergänzt (wörtlich, Namen als „Vorname N.“, Stand 12/2026, alle 5 Sterne). Englisch mit eigener Übersetzung.
- [ ] **Google-Profil:** Dort steht noch die Telefonnummer 01512 5035825. Bitte im Google-Unternehmensprofil auf +49 1515 4143690 ändern.
- [ ] **Englische Fassung gegenlesen lassen**, am besten von einer Person mit Englisch als Muttersprache
- [ ] **Kundenstimmen auf Englisch:** Die Zitate stehen dort im deutschen Original, darunter eine englische Übersetzung. Bitte bei Anna, Jana und Natalie kurz freigeben lassen.
- [ ] **Onlinekurse auf Englisch:** Dort steht „The courses are in German.“ Bitte bestätigen. Offen ist auch, ob Erstgespräch und Training auf Englisch angeboten werden.
- [ ] **Datenschutz-Platzhalter** auch in `en/privacy.html` füllen. Bei den englischen Rechtstexten steht ein Hinweis, dass nur die deutsche Fassung verbindlich ist.
- [ ] **Domain/Hosting** festlegen. In `build.py` ist `https://www.priska-jessberger.com` eingetragen.

## Lokal ansehen
```bash
python3 -m http.server 8420
```
Danach http://localhost:8420 öffnen.
