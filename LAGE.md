# 🧭 Lage – maehrsteuern auf Instagram

_Automatisch erzeugt von `automatik/lage.py` – nicht von Hand bearbeiten (Notizen: `automatik/lage_notizen.md`). Stand: letzte Änderung Mo 14.12. 16:45 Uhr._

## ⏱️ 30-Sekunden-Briefing

- **Heute online:** 🟡 12:15 📱 Story `o37-story-solaranlage` (pausiert) · ✅ 12:15 📱 Story `40-story-janein` (online) · 🟡 17:45 🎬 Reel `o37-reel-solaranlage` (pausiert) · 🔴 17:45 🎬 Reel `40-reel-formeln` (überfällig)
- **Braucht dich:** 12 offen, davon **12 rot** 🔴
- **Letzte 7 Tage:** Reichweite **996** (07.12.–13.12., +2 % zur Vorwoche) · Follower **-1** (jetzt 1409) ⚠️ · 30 Tage: +173 Follows / −36 entfolgt
- **Freie Slots nächste 7 Tage:** keine

**Als Nächstes online:** 🎬 Reel `40-reel-formeln` am **Mo 14.12. 17:45 Uhr** – 🟢 freigegeben (geht automatisch online) – 🔴 **überfällig**

## 📝 Gerade in Arbeit

- **18.11. (Loris: „setz alles um … Storys wieder auf Autopilot“):** (1) **Kommentar-Stichwörter wie ABZUG** für alle kommenden Beiträge 18.11.–14.12. (Bildunterschrift „💬 Kommentiere „WORT“ – ich schick dir die Kurzfassung zum Speichern per DM.“; Wörter z. B. ERECHNUNG, PRUEFLISTE, BELEGE, ANRUF, KLEIN, FAHRTENBUCH, IAB, AFA, EINSPRUCH …; TOOL bleibt bei 38, i12, 40, 33). DM-Texte in `automatik/interaktion.json` (= Kurzfassung aus der gegengelesenen Bildunterschrift + Quelle). `kommentare.py` löst die Auto-DM nur noch bei kurzen Kommentaren (≤ 4 Wörter) aus, damit normale Sätze mit „Belege“/„Verlust“ nicht triggern. (2) **Storys wieder täglich 12:15:** Ja/Nein-Teaser mit 👏/😮 zum Feed-Beitrag des Tages (`*-story-janein`, Job `vorlagen/system/jobs/storys_janein_2026-11-18.json`) bis 14.12. (3) Bericht-Fix: 16.11. 17:13 war **i05** (von Hand, ABZUG → 22 Kommentare), nicht o09; i05 im Plan als veröffentlicht nachgetragen.
- **Umplanung 14.11. (Loris: „Go … alles umsetzen“):** Content-Offensive **o08–o40 pausiert** (Reels + Storys), weil o02–o07 mit KI-Gesicht im Hook 61–78 % übersprungen wurden (Insider-Reels mit echtem Gesicht: 54–57 %). Wieder aktivieren, sobald Loris die echten Hooks eingesprochen hat (`posts/hooks_aufnahme_2026-11-08.md`, Zweig claude/fervent-newton-ijmv6t). **Ab So 15.11. täglich 17:45 die fertige Warteschlange:** i09 (15.11.), i05 (16.11.), i07 (17.11.), danach in bisheriger Reihenfolge 10-e-rechnung … 41-karussell-mythen bis 14.12. (i10 20.11., i11 21.11., i12 08.12.). Mittags-Storys entfallen damit vorerst. Anzeige auf i03 macht Loris selbst in der App (Datum/Budget hier eintragen).
- **Storys auf Ein-Tipp-Antwort (Loris 09.11., volle Freigabe):** Teaser-Storys o03–o40 neu gerendert (Job `vorlagen/system/jobs/storys_ja_nein_2026-11-10.json`): jede Frage ist jetzt Ja/Nein und wird mit den Schnell-Reaktionen 👏 / 😮 (o13: 😂) beantwortet – ein Tipp statt Tippen. Grund: 0 Antworten auf die bisherigen Emoji-Codes (💸, 🙋 …), die man erst eintippen musste. Umfrage-Sticker gehen per API nicht.
- **Reichweite 08.11. (9.257, +110 Follower) war organisch** (Loris 10.11.) – keine Anzeige an dem Tag. Die 100-€-Anzeige lief nur am 07.11. (8.241 Reichweite, +90 Follower). Bei den Beitrags-Aufrufen der Schnittstelle ist das kaum zu sehen (+1.483), die Konto-Reichweite zählt auch Profil, Storys und Explore.
- **Anzeige 07.11. (Loris, 08.11.):** kleine Anzeige, **100 €**. Tag 07.11.: Reichweite 8.241 (Vortag 359), **+90 Follower** → ≈ 1,11 € je neuem Follower (grob; Mein Weg 01./02.11.: ≈ 0,67 €).
- **Content-Offensive 07.11. (Sitzung mit Loris, volle Freigabe):** Aufnahme 07.11. (27 min, Drive „Maehrsteuern audios“, letzter Take je Text) → **40 Reels** `posts/o01…o40` (Skripte `posts/sprechtexte_offensive_2026-11-07.md` + 6 freie). Neue Engine `vorlagen/system/premium/offensive.html` + `offensive_bauen.py` (Spec je Reel, Pop-ups wortgenau, Einflug-Übergänge, animierter CTA: Speichern/Senden/Kommentar/Folgen, `--nur-ton` für Musikwechsel).
  - **Reihenfolge = Zielgruppen-Match** (am 08.11. durch den Wochentags-Plan unten ersetzt; Schätzung: Alltag 25 %, Ich-/Ex-Finanzamt 30 %, Geld/Angst 20 %, Teilen/Kommentar 15 %, Timing 10 %, plus Korrektur nach fertigem Video). Täglich 17:45 ab **So 08.11.** (X01 80 %) bis **Do 17.12.** (H4 44 %); J04 (Frist 15.12.) auf 08.12. vorgezogen. Alle bisherigen freigegebenen Feed-Beiträge 1:1 ab 18.12. dahinter. Regel „Karussell Mi + So“ für diese Zeit ausgesetzt (Loris: höchster Match zuerst).
  - **v2 (07.11. 23 Uhr, Loris):** nur letzter Take (Whisper ohne VAD fand Neuansätze in G05, I15, I19, I20, J01, X03 → rausgeschnitten), **keine Wind-Grafik** (Motion = Einfliegen/Aufploppen), **Hook = echtes Video** von Loris (grüne Jacke, Büro-Hintergrund per Runway Aleph) 1,2–2,6 s, Mund nicht nachsynchronisiert (Lip-Sync-Test auf echtem Video überzeugte nicht, Loris: Variante B). **Alle 40: nach dem Posten KI-Label setzen** (Hintergrund KI-bearbeitet). Runway: Lip-Sync per Video-Edit ≈ 48 Credits/s, Guthaben 773.
  - **v3 (08.11. nachts, Loris: Variante A + „optimieren“):** Hook-Gesicht jetzt **KI-lippensynchron** auf Loris' Originalton (Runway seedance-2.5, Standbild aus dem Büro-Video, 8 Sammel-Clips à ≤ 15 s, verbesserter Prompt ab Batch 3). Batch 1 (X01, J01, M6, G01, G03, M4) wurde zweimal erzeugt, keiner der beiden Clips war gut lippensynchron → erste Version bleibt. Runway-Guthaben danach ~3 Credits. **KI-Label bei allen 40 Pflicht** (KI-generiertes Gesicht).
  - **Wochentags-Plan (08.11., Loris):** Reihenfolge = Match + Tages-Passung (So Familie/Story, Mo Job, Di Post vom Finanzamt, Mi Praxis, Do Top-Reel auf den Peak, Fr Mythos/Humor, Sa Zuhause/Verkaufen; Bonus max. +8, Schätzung). Ordner neu nummeriert: o01 = So 08.11. M6 „Mein Weg“ … o40 = Do 17.12. H4. J04 (Frist) bleibt 08.12.
  - **Content-Reichweite:** Feed (1/Tag) voll bis **16.01.2027**, Reels allein täglich bis 06.01.2027. **Storys (08.11., Freigabe Loris):** 40 Teaser-Storys `o##-story-*` täglich 12:15 vom 08.11. bis 17.12. (Frage + Emoji-Antwort zum Reel des Tages, Job `vorlagen/system/jobs/offensive_storys.json`). Reel + Story täglich bis 17.12., danach nur Feed bis 16.01.2027.
  - **Nicht gebaut:** „Das Erste, was ich im Finanzamt gelernt hab … finden nicht alles“ (Markenrisiko) und „3 Sachen, die Mütter nie absetzen“ (Verpflegung nicht absetzbar → neu aufnehmen). M3 von Loris bestätigt (08.11.).
- **Neue Asset-Quelle 30.10. (Loris):** Runway-Connector in Claude wieder angemeldet (Konto **Pro**, ~2.306 Credits) – KI-Bilder mit **Nano Banana Pro** (~20 Credits/Bild) sind jetzt eine mögliche Quelle neben selbst produzierten Assets und Claudes Animationen. Regeln: `README.md` → „Asset-Quellen“, `strategie/09_reel_regeln.md` → „KI-Bilder“.
- **Motion-Wissen 26.10.:** `strategie/20_wissen_motion.md` – 14 Effekte mit Einsatzregel, Baukasten `vorlagen/system/premium/motion.js`; Karussell-Vorlage kann jetzt „Der alte Weg“, „Vorher · Nachher“, Mono-Box (Formel/Musterformulierung) und Speichern-Hinweis auf Folie 1. Idee: Serie „Steuer-Spickzettel“.
- **Takt ab 26.10. (Loris 25.10. nach Auswertung):** 1 Feed-Beitrag/Tag um 17:45 – Reel täglich, Karussell statt Reel Mi + So. Grund: an Tagen mit 2–3 Beiträgen Ø ~180 statt ~440 Aufrufe (`19_wissen` Abschnitt 7). Plan steht bis 16.11. (Reels) bzw. 02.12. (Karussells); ab 17.11. braucht es neue Reels (Aufnahmen!).
- **Stand 25.10. (Sitzung mit Loris):**
  - **Premium-Look** (Loris' Design-Screenshots @herr_tech, eigene Markenfarben): Baukasten `vorlagen/system/premium/` (HTML-Animation → `rendern.mjs` → `reel_bauen.py` mit Stimme + `sfx.py` Sounddesign). Erstes Reel: 34 Einspruch v3 (Hook Kalender 05→09 „4 Tage länger“, Szenenwechsel alle 2,5–4 s, CTA „Kommentiere TOOL“). Wartet auf go (Vorschlag So 17:45). Danach alle Reels/Karussells in diesem Look.
  - **17 Reels mit Stimme** neu gebaut (24.10.), alle pausiert. Gläsern-Reel postet Loris So 11:45 selbst.
  - **Sound-Bibliothek:** 111 Musikstücke (12 alt + 39 Runway `musik/runway/` + 60 CC0 `musik/cc0/`), 103 Töne (3 alt + 60 Runway `musik/atmo/runway/` + 40 CC0 `musik/atmo/cc0/`). Quellen/Kataloge: `musik/QUELLEN_*.md`, `musik/katalog_*.json`. CC0-Musik 237–242 auf Vocals anhören; CC0-Töne eher Retro → Runway-Töne bevorzugen. Runway-Stand ~399 Credits.
- **Stand 24.10. vormittags (Sitzung mit Loris, go 1–3):**
  - **Neues Wissen verbindlich:** `strategie/19_wissen_2026-10-24.md` – „Boring Content“: eine Idee pro Beitrag, einfache Wörter, festes Format, Pointe in 2 s, **4-Sekunden-Test vor jeder Freigabe**.
  - **Online:** Reel 36 Bewirtung umgebaut („0 %“ ab Frame 1, Caption kurz) und Sa 24.10. ~11:02 per Sofort-Lauf gepostet (Branch `ccr-8ce2ce66-8i2ful`). Tipp-Story 12:15 wird per Sofort-Lauf nachgeschoben. Paragraf-Formel → Mo 26.10.
  - **Umbau aller pausierten Feed-Beiträge** (32) nach Wissen 24.10. läuft; bleibt `pausiert`, bis Loris die Vorschau freigibt. Danach Branch nach `claude/instagram` übernehmen (Autopilot plant nur von dort).
- **Stand 21.10. abends (Sitzung mit Loris):**
  - **Online heute:** Reel 42 AfA (manuell ~16:35, Stimme) und Reel 58 Vorsteuer (Autopilot 18:10, Stimme, Link im Plan). Nach 1 h AfA: 80 Aufrufe, Ø 16 s, 30 % geteilt, 18 % bis zum Ende → `strategie/06_auswertung.md`.
  - **Alle anderen Beiträge ab 21.10. sind `pausiert`** (Loris 21.10.; alter Status in `status_vorher`). Grund: Umbau aller Reels auf Loris' Stimme + neues Wissen. Wieder freigeben nur nach Loris' Ansage.
  - **Neues Wissen verbindlich:** `strategie/18_wissen_2026-10-21.md` – großartige Hooks (5-Fragen-Check), Hook ab Frame 1 (Meta Hook Rate = 3 s), Titelbild aus dem Hook, Karussells 1080×1440 (11 kommende neu gerendert), Ablauf nach dem Posten, Meta-Kennzahlen nur als Trend.
  - **Reels jetzt Fachbeiträge 25–30 s** mit Stimme (`09_reel_regeln`). Aufnahme 21.10.: `aufnahmen/2026-10-21/` – 20 Stimmen geschnitten (`geschnitten/stimme_NN.wav`, nur in echten Pausen). Gebaut: 42, 58 (`vorlagen/system/schnitt/p42_…`, `p58_reel_stimme_bauen.py` als Vorlage).
  - **Offen:** übrige 18 Reels nach Muster 58 bauen (Hook ab Frame 1 + Zoom, Titelbild aus Hook) → Loris sichtet → freigeben. 47 Betriebsaufspaltung: Loris nimmt neu auf (Günther-Einstieg raus). 55: Schlussfrage zusätzlich einblenden. 17-reel-kommentare: Thema offen. Titelfolien der Karussells noch mit alten Hooks.
  - **Wissen 22.10. (Abschnitt 6):** Story = eigene Umfrage statt Repost; 48-h-Pause nach Ausreißer (≥ 5× Aufrufe); Hashtags auf ≤ 3; Loris zur Postzeit online. „Von Hand statt planen“ unbelegt → optional A/B-Test.
  - **Autopilot:** Erster Kommentar wird jetzt automatisch gesetzt (`erster_kommentar.txt`, `posten.py`). GitHub-Takt startet Läufe teils ~5–10 Min. später → Puffer einplanen. GWG 11:45 ging nicht raus (Ursache unbekannt, Actions-Protokoll prüfen).
- **Instagram-Regeln Okt. 2026 (20.10., Google-KI-Antwort, ungeprüft):** Zusammenfassung in `strategie/11_wissen_instagram.md` (Saves/Shares, Originalität, 3–5 Hashtags + **Alt-Text**, 3:4-Format). Widerspruch zu „erste Stunde zählt“ → im Testmonat prüfen, Postzeiten nicht ändern. Format 1440 jetzt von zwei Quellen genannt, Randwerte uneinheitlich → `17_karussell_design.md` Abschnitt 2.
- **Karussell-Design (20.10.):** Neue Regeln aus Loris' Screenshots (@fizzaandalgorithm) in `strategie/17_karussell_design.md` – Z-Muster, Kontrast mit Messwerten unserer Marke (Nebentext `#8FA398` nur 4,7 am hellen Verlaufsende), 10-Folien-Raster, Prüfliste und Baustein; Content-Fabrik liest sie über `11_wissen_instagram.md` und `automatik/routinen/content_fabrik.md`. **Offen (Loris):** Format 1080×1440 (3:4) statt 1080×1350 – Angabe der Quelle nicht gegengeprüft, Vorlage bleibt vorerst 1350. Routine-Prompt in den Routine-Einstellungen ggf. um `17_karussell_design.md` in der Leseliste ergänzen.
- **Nachtlauf 14.10. (Loris: „Optimierungen suchen, einbauen, freigeben“)** – Bericht `strategie/16_optimierung_2026-10-14.md`. Kurz: Plan 14.10.–01.11. fast lückenlos (~40 neue Beiträge/Storys aus der gegengelesenen Bibliothek, ohne Stimme, freigegeben, 2× unabhängig geprüft), anstehende Beiträge überarbeitet (Suchbegriff in Zeile 1, „Kommentiere TOOL“, Auswahlfrage, 4 Hashtags), Fachfehler korrigiert (Rückstellung Folie 5, E-Rechnung-Text, Zinsschranke-EBITDA), Ortsangabe im Ampel-Reel überdeckt. Autopilot ohne Doppel-Post-Risiko, Takt-Wächter, Statistik ohne Doppelläufe, Zeitzonen-Fix vor 25.10., Lage mit 30-Sekunden-Briefing. Notlösung 18–22 liegt als `ersatz_video` bereit, Umstellung Do 15.10. 12:05 (geplanter Check). **Braucht Loris:** KI-Label Ampel (Sa) + Mein Weg (Fr) in der App, Bio/Pins/Highlights (`02_bio_highlights.md`), Routine-Prompts übernehmen, ManyChat (TOOL-Kommentare!).
- Neustart läuft: Start-Storys + Vorfreude (30.09.) und Neuvorstellung (Do 01.10. 18:30, von Hand) sind online. Nach 2 h: 26 erreicht, 6× geteilt, 0 neue Follower. Angepinnt ✓ (03.10.). Offen von Hand: Highlight „Start 👋“.
- Wochenrhythmus ab Okt. steht im Prompt der Content-Fabrik (Mo + Do 08:47, max. 4 Beiträge pro Lauf): Di/Do Karussell + Teaser, Mi Begleit-Reel, Fr Wissens-Reel oder Stimm-Reel, So Reel + Teaser, täglich 12:15 Story.
- Content-Fabrik nutzt ab Mo 05.10. die Lernpunkte aus `strategie/wettbewerb.md` (über Abschnitt in `08_hooks.md`): pro Lauf ≥ 1 Hook „konkreter Fall“ oder „Prüfer/Finanzamt“, Lernpunkt im Freigabe-Issue vermerkt. Routine-Prompt selbst unverändert (nur aus ihrer eigenen Sitzung änderbar).
- **So 04.10. umgebaut:** Statt Ampel-Reel geht 19:30 das Community-Reel „5 Sachen, die ich aus Excel rausgeschmissen hab“ online (Loris' Sprachnachricht, 41 s, keine Werbung, CTA: Zahl 1–5 in die Kommentare) + neue Teaser-Story 19:35. Ampel-Reel und alter Teaser stehen auf `pause` – kann später wieder eingeplant werden. Die Kommentar-Antworten (welche Nummer?) sind die Themen für die nächsten Reels.
- **Doppel-Post 04.10. behoben:** Das 5-Dinge-Reel ging zweimal raus (DeFLK53ALSs = im Plan, DeFLSBNFUXy = Duplikat, von Loris am 04.10. gelöscht ✓). Ursache: Ein Lauf startet mit dem Stand vom Startzeitpunkt und hat den Plan nur nach dem Warten neu geladen. `posten.py` holt jetzt direkt vor jedem Posten den neuesten Plan; klappt das nicht, wird nicht gepostet (nächster Lauf holt nach).
- **Di 06.10. 19:30 Reel „Nummer 1: Der Monatsbericht“ (Version 3)** freigegeben (go von Loris im Chat, 06.10.): dritte Aufnahme, Atmer raus, Pausen mit Raumton, 30 s. Karussell Excel-Fehler Mi 07.10., LinkedIn #18 Do 08.10., Split-Reel So 11.10.
- **Testmonat ab Mo 12.10. (bis So 08.11.): 2 Feed-Beiträge pro Tag, **ab 14.10. 11:45 + 17:45, Storys 12:15/17:50** (kurz vor der Follower-Welle 18–21 Uhr laut Insights; vorher 12:15/19:30), täglich ≥ 1 Reel** – Raster und Konflikte in `strategie/15_plan_2_pro_tag.md`. Reels **12–15 s** (13–16 am 11.10. gekürzt, Langfassung reel_lang.mp4). Autopilot postet Reels (bestätigt: KSt-Reel Sa 19:30). Sprechtexte 18–22 (≤ 15 s) warten auf Aufnahme bis Mi 14.10. (Slots Mo 19. – Do 22.10. + Mo 26.10. 17:45); **ohne Aufnahme bis Do 15.10. 12:00 → Reels ohne Stimme** (go 13.10.). **13.10. (go):** Ampel-Reel Sa 17.10. 11:45 (Slot-Test Stimme mittags, Teaser 12:15), Steuersatz-Reel auf Mo 26.10. (KW 44); So 18.10. + Sa 17.10. abends frei für die Fabrik. Mein Weg Fr 16.10.: KI-Label nach dem Posten in der App setzen. Offene Vorschläge zu freigegebenen Beiträgen: `strategie/13_backlog.md` (Umsetzung 11.10.).
- **Stumme Reels behoben (06.10.):** `montage.py` erzeugte bei bestimmten Tonspuren (Atmo/Musik ohne Stimme) eine Tonspur mit kaputten Zeitstempeln → im MP4 stumm. Betroffen: Split-Reel und KSt-Staffel-Reel – beide neu gerendert (−18,5 / −19,7 LUFS). Fix: `asetpts=N/SR/TB` nach `amix` + jede Spur auf volle Länge. Ab jetzt nach jedem Render Lautheit prüfen (sollte ca. −18 LUFS sein, −70 = stumm).
- **Edits-Test (06.10.):** Split-Reel Do 08.10. 19:30 baut Loris selbst in Edits und plant es dort (Status `manuell`, Paket in `posts/02_2026-10-06_excel_fehler/edits_paket/`, Anleitung als Google Doc im Drive). Grund: laut Mosseri (Aug. 2025) kleiner Reichweiten-Bonus für Edits-Reels, nur bei echtem Schnitt in Edits, „nicht für immer“ – aktueller Stand unbelegt, daher Test über 2–3 Reels gegen Autopilot-Reels. Woche dafür verschoben: latente Steuern Fr 09.10., KSt-Reel + „Heute 19:30“-Story Sa 10.10., Rückblick-Story So 11.10.
- Bis 10.10. alles freigegeben: 5-Dinge-Reel (So 04.10.), Excel-Fehler (Di 06.10.), Split-Reel als Begleit-Reel (Mi 07.10., vorgezogen), latente Steuern (Do 08.10.), Wissens-Reel KSt-Staffel (Fr 09.10.). So 11.10. ist frei → Fabrik am Mo 05.10.
- Latente Steuern: Prüfzettel Punkte 1–5 am 05.10. mit Quellen geprüft ✓ – Box Folie 6 präzisiert (kleine KapGes: von § 274 befreit, passive Latenzen ggf. als Rückstellung), fachlich nichts mehr offen (`pruefzettel.md` im Post-Ordner; „Abschluss 2026“ am 05.10. überall auf „spätestens jetzt“ geändert – Folien 1+7, Bildunterschrift, Teaser, LinkedIn-Text + PDF). Änderungen bis Mi 07.10. abends.
- Reel „Mein Weg“: Loris hat Variante B am 08.10. eingesprochen → fertig, Fr 16.10. 17:45 (Autopilot). **15.10.: Karte „Das bin ich heute“ neu** als gerahmter Headshot wie Karte 2 (Loris’ aktuelles Foto, Markenhintergrund, KI-hochskaliert + Augen angeglichen), Hook „Mein Weg. / Rückwärts.“ über den Rahmen gesetzt, Szene 1 ohne Zoom, `reel.mp4` neu gerendert (12,8 s, −18,1 LUFS), KI-Hinweis in der Bildunterschrift ergänzt. **KI-Label beim Posten einschalten** (Karte 2 + 3 KI), Hinweis steht in der Bildunterschrift. Variante-A-Dateien als `*_variante_a.*` im Ordner.
- DM-Strecke läuft über **ManyChat** (Kommentar/Story-Antwort/DM mit Tool/TOOL/tool/tol → DM mit Demo-Link, Follow-up nach 23 h). Stichwörter nur in `automatik/interaktion.json` pflegen – Abweichungen meldet LAGE.md. Die eigenen Skripte schicken nie DMs.
- Interaktion läuft (Radar 50 Konten, Kommentar-Hilfe, LinkedIn-Pakete). **Sprint 1 (03.10.):** Wächter-Issue, Stichwort-Abgleich, Radar-Pflege montags, Erste-Stunde-Checkliste. **Kalender-Sync live (03.10.):** Termine gehen direkt in den Google-Kalender „maehrsteuern Autopilot“ (nur Postzeiten „beschäftigt“ für Reclaim, To-dos/LinkedIn „frei“; Farben + Pop-ups je Art). In Reclaim verbunden ✓, Freigabe nur Dienstkonto (nicht öffentlich, nicht im Hauptkalender) ✓ (Chrome 05.10.). `kalender.ics` entfällt. **Wochenbericht** ab So 04.10. ca. 18:00 als Issue – Demos/ManyChat per Kommentar nachtragen. Demo-Zahlen (entschieden 03.10.): Reclaim-Pflichtfeld „Woher kennst du mich?“ → Apps-Script „maehrsteuern Demo-Kopie“ kopiert Buchungen stündlich ohne Namen nach „maehrsteuern Autopilot“ → Wochenbericht zählt sie; UTM/Webhooks scheiden aus (Starter), `dm_tracking.csv` nicht mehr im Bericht. **Chrome 05.10.:** Pflichtfeld (Dropdown, Pflicht) ✓, Reclaim-Vorlagen weg ✓ (zweiter Link „Demo + Intro Call“ für @maehrtax bleibt, wird nicht gezählt), Apps-Script = GitHub-Stand, 1 Trigger stündlich :40, 0 % Fehler ✓. **Offen:** Testbuchung (loris_jm@gmx.de, Herkunft Instagram → Kopie prüfen → absagen) + Beschreibungsausschnitt an Claude; Puffer: global 10 Min. nach jedem Meeting (gilt auch für @maehrtax, entschieden 05.10.) – setzt Chrome zusammen mit der Testbuchung. ManyChat-Zahlen bleiben von Hand (API nur Pro) – siehe `strategie/13_backlog.md`.
- **Automatik gehärtet (03.10., mit #23 in `claude/instagram`):** kein Doppel-Post bei Push-Konflikt, „stop“ greift auch während des Wartens, kein Schlüssel in Fehlermeldungen, keine verlorenen „go“-Antworten, Schlüssel-Verlängerung mit Reserve-Takt – Details `strategie/13_backlog.md`.
- Externer Takt fürs Posten fiel am 15.10. ab ca. 05:00 aus (Repo-Umzug zu `MBS-maehrsteuern`, alter Schlüssel ohne Zugriff, cron-job.org hat den Job deaktiviert). Neuer Schlüssel `cron-posten` (Org `MBS-maehrsteuern`) nötig, Ablaufdatum beim Anlegen hier eintragen.
- Tax-Calc-Repo: PR #2 (Delta-Plakette beim Tippen) und PR #3 (Reel-Datensatz `?demo=reel`) warten auf Review.
- **Chrome-Claude-Module** (`strategie/14_chrome_module.md`): Erinnerungen im Kalender „maehrsteuern Autopilot“ – So 04.10. 11:00 einmalig A·2·3, jeden So 18:45 Modul 1 (ManyChat → Wochenbericht), 1. Mo im Monat 18:00 Module 4+6, LinkedIn-Upload (Modul 5) automatisch je Karussell am Werktag danach 08:00.
- **Wochenbericht KW 40 ist da ([#29](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/issues/29), So 18:01, Reserve-Lauf 21:26 hat dasselbe Issue nur aktualisiert):** Zahlen geprüft (575 Aufrufe = Zuwachs der 2 neuen Beiträge, Radar 2 Kommentare aus #22, Kalender verbunden – 0 Demos). **Offen: ManyChat-Zeile fehlt** (Chrome Modul 1 lief nicht) → im Issue `manychat x/y` + Zeile `Gesamtstand ManyChat: gesendet X / Klicks Y` kommentieren. Behoben (05.10.): Sonntags-Reels (19:30, nach dem Bericht) zählen jetzt im Bericht der Folgewoche als neu – „neu“ = gepostet So–Sa.
- **Benachrichtigungen repariert (25.10.):** Radar-, Kommentar-, Freigabe-, LinkedIn-, Wächter- und Wochenbericht-Issues erwähnten `@MBS-maehrsteuern` (Organisation → niemand wird benachrichtigt). Jetzt `@maehrsteuern` (änderbar per Env `GH_MELDEN`). Greift ab dem nächsten Lauf; in GitHub unter Settings → Notifications muss „Participating, @mentions“ an sein.
- **Radar-Nachträge (03.10.):** Meta-Drosselung (429/Code 4, 17, 32, 613) → Backoff 30/90/270 s, bei anhaltender Drosselung wird abgebrochen. Gedrosselte oder kurz gestörte Konten landen nicht mehr als 🧹 „nicht abrufbar“ in der Pflege; aufgeräumt werden nur dauerhaft kaputte Konten oder Konten ohne Beitrag seit 30 Tagen (montags, nur abgehakt). Art neuer Konten wird auch aus Wörtern wie „Steuerberaterin“, „Prüfung“, „Akademie“ erkannt; fehlende oder unbekannte Art erscheint als Hinweis im Radar-Issue.
- **Fristen** (`automatik/erinnerungen.json` → „Braucht dich“ + Kalender): LinkedIn #18 Mi 07.10. 08:00 (Termin kommt schon automatisch) · Reel-Vergleich „5 Dinge“/Split → Anzeigen-Start ca. Mo 12.10. (Chrome Modul 2 am 04.10. nur vorbereiten) · **ManyChat-Trial endet Fr 16.10.** → Entscheidung Loris (Erinnerung Mi 14.10.).
- **Meta-App „maehrsteuern Autopilot“** bleibt im Entwicklungsmodus. Die laufenden IG-Schlüssel und die Statistik sind davon nicht betroffen (eigenes Konto mit App-Rolle). Nur die Hashtag-Suche braucht die Freigabe → Checkliste [#26](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/issues/26).
- **Reclaim-Hinweis:** Claudes Reclaim-Zugang (Connector) zeigt auf **Konto B (Outlook, Lite)**, nicht auf das Demo-Konto. Für die Automatik nicht nutzen; Demo-Buchungen kommen nur über das Apps-Script „maehrsteuern Demo-Kopie“.
- **Bibliothek aus dem Brand Kit (Claude Design) gebaut (02.10.):** 365 fertige Bilder in `assets/bibliothek/` (Übersicht `README.md` dort), Texte als Job-Dateien in `vorlagen/system/jobs/bibliothek/`. Neue Vorlagen `zahl.html` + `banner.html`, Highlight-Symbole, Vergleichstabelle/Checkliste im Karussell. Nichts davon ist eingeplant. **Gegengelesen (05.10.):** 10 Fehler korrigiert, 25 Zweifelsfälle mit Loris entschieden und umgesetzt → `assets/bibliothek/PRUEFBERICHT.md`. Offen nur: Zinsschranke-Caption mit Hinweis auf Untergang des Zinsvortrags. **Erste Bibliothek-Beiträge eingeplant (05.10., als Entwurf → Freigabe-Issue):** Rückstellung in 6 Schritten Do 15.10. (Quiz SolZ Mi 14.10., Auflösung Do 15.10. 12:15, Teaser 19:35) · E-Rechnung-Fahrplan Do 22.10. (Umfrage Mi 21.10., Teaser 19:35). Content-Fabrik: diese Slots sind belegt. **Runde 4 ergänzt (05.10.):** +217 Bilder (jetzt 582) – GmbH/Gesellschafter, Bilanz, USt, Lohn, ErbSt/GrESt, Paragraf als Formel, Steuerkalender, GoBD, Mythos/Glossar Teil 2, Einzelposts, Storys, Reel-Titel, Einblendungen, Highlights, Ampeln (`r4_*.json`), nichts eingeplant. 6 Korrekturen vor dem Rendern, 4 Zweifelsfälle + Platzhalter „312 Testfälle“ / § 8c-Quoten 48/62 % offen → Prüfbericht Abschnitt „Runde 4“. **Runde 7 (07.10.):** 14 MBS-Reel-Bilder (10 Titel `reels/mbs_*`, 4 Einblendungen `bausteine/mbs_*`, Abspann „Demo buchen“), `einblendung.html` kann jetzt `chip`/`kicker` im Abspann. **Runden 5+6 (07.10.):** +400 Bilder (jetzt 996) – Kleinunternehmer, Firmenwagen, Gebäude-AfA, USt-Sätze, Minijob/Reisekosten 2026, Grundwerte 2026, Kapitalerträge, Vermietung, AO-Fristen, OSS u. a. 10 Korrekturen, 32 Umbenennungen gegen Überschreiben, Zweifelsfälle → Prüfbericht „Runden 5 und 6“.
- **Lage als Seite (04.10.):** `LAGE.html` mit Kacheln, Kalender, Diagrammen und filterbarem Protokoll, wird mit LAGE.md neu geschrieben und über GitHub Pages veröffentlicht (https://maehrsteuern.github.io/Instagram-maehrsteuern/). Pages eingeschaltet ✓ (04.10.), Seite läuft und aktualisiert sich bei jeder neuen Lage automatisch.
- **Nach jedem Post, innerhalb von 30 Min. (von Hand in der App, Quelle `strategie/18_wissen_2026-10-21.md` Abschnitt 4):** den automatischen ersten Kommentar **anheften** · eigenen Beitrag **liken und speichern** · in der **Story teilen** · **Kommentare unter dem vorigen Beitrag liken** · **jeden Kommentar beantworten**. Den Kommentar setzt `posten.py` selbst, wenn `posts/<ordner>/erster_kommentar.txt` existiert (Feed-Beiträge, nicht Storys; ID als `erster_kommentar_id` im Plan; Fehler = nur Warnung).
- 26.10. abends: Ton aller Stimm-Reels neu (beide Handy-Mikros per Frequenzweiche statt Stereo→Mono – war dumpf; Loris: „perfekt“).
  Wissen 21 (Trichter oben/mitte/unten, Ziel Follower 15/7/8): Reihenfolge ab 27.10. gemischt, Feld `trichter` im Plan.
  Offen: Story-Sprechtexte (Mitte) für Aufnahme 07.11.; GitHub-Zeitplan unzuverlässig → 17:20-Check per Erinnerung.
- 27.10.: Mein Weg #01 (Foto-Montage Diplomierung, 18:00) eskaliert: 1.182 Aufrufe in ~7 h, 91 % Nicht-Follower (Wissen 21 §8).
  Plan: Mi 28.10. Insider #14 Ferrari (statt K41 → 06.12.), Do 29.10. Mein Weg #02 (statt i09 → 05.12.), i05 → 04.12.
  Insider #13 Betriebsprüfung gebaut, noch nicht eingeplant. Offen: Bio-Umbau (Loris), S4 neu einsprechen.
- 28.10. abends: Memes komplett gestrichen (Loris: „blöd“) – keine Meme-Formate mehr vorschlagen. meme2 lief bereits als Story (verschwindet nach 24 h).
- **29.10.:** Bio **Variante A** gewählt (Loris setzt in der App, `strategie/02_bio_highlights.md`), M1 anpinnen. Karussell K01 „30 KI-Befehle für Steuer-Profis“ gebaut (freigegeben Mi 04.11. 17:45, übrige Karussells je einen Platz später, Mythen → 09.12.), Kommentar-Wort PROMPT → PDF `posts/k01_2026-11-04_ki_befehle/ki_befehle_30.pdf` (ManyChat-Regel legt Loris an).
- **29.10.: Kein ManyChat (Loris).** `kommentare.py` beantwortet Stichwort-Kommentare selbst: PROMPT → DM mit PDF-Link, TOOL → DM mit Demo-Link (Private Reply, 1× je Kommentar, ≤ 7 Tage) + kurze öffentliche Antwort. Texte in `automatik/interaktion.json` → `stichwort_antworten`. Geht die DM nicht (fehlende Berechtigung `instagram_business_manage_messages` oder „Zugriff auf Nachrichten“ aus), meldet das Issue „💬 Kommentare“ den Text zum Selbst-Senden.
- **30.10.: Musik aller 27 geplanten Reels einmalig neu abgemischt** (Loris: Ferrari-Musik „angsteinflößend“). Nur noch Tracks aus der Liste in `musik/README.md` („Musik-Regel ab 30.10.“), düstere gesperrt. Feld `musik` je Eintrag in plan.json. Ferrari (online) bleibt wie es ist.
- **28.11.: Autopilot stand seit 25.11. ~05:00 still.** Ursache: GitHub sperrt alle Actions-Läufe („account is locked due to a billing issue“), nicht der Code. Alle Läufe (Posten, Lage, Kommentare, Statistik) brachen sofort ab. Verpasst: 53-Karussell (25.11.), 50-Reel (26.11.), 38-Reel (27.11.) + Storys. **Zeitplan um 4 Tage verschoben:** alle freigegebenen Einträge ab 25.11. → ab So 29.11. (letzter jetzt 18.12.). **Loris muss die Zahlung in GitHub (Organisation MBS-maehrsteuern → Settings → Billing) klären**, sonst läuft weiter nichts. Lehre: Ersatzlauf-Check prüft künftig das Ergebnis (`conclusion`), nicht nur „fertig“.
- **Anzeige 27./28.11. (Screenshot Loris 28.11.):** Reel „Mein Weg #01“ (Diplomierung) beworben, Ziel Profilaufrufe, Laufzeit 2 Tage. 167,03 € ausgegeben → 11.637 Aufrufe, Reichweite 10.802, 565 Profilaufrufe (0,30 €), **144 neue Follower ≈ 1,16 € je Follower** (07.11.: ≈ 1,11 €; Mein Weg organisch ≈ 0,67 €). 3-s-Aufrufe 48 %. Status „wird nicht ausgeliefert“. ⚠️ Budget in der App steht auf **12.614,00 €** – vermutlich Tippfehler, Loris prüft.
- **29.11.: Handwerker-Reel (o21) von Loris archiviert** – Seufzer + Versprecher hörbar. Ursache: Claude hat am 28.11. ein altes Reel (gebaut 07.11.) freigegeben, ohne den Pflicht-Ton-Check laufen zu lassen; Whisper hatte Seufzer + Neuansatz in ein 3-s-Wort „offene“ gepackt. **Neu, technisch erzwungen:** `posten.py` postet ein Reel nur noch, wenn `ton_check.json` im Ordner liegt, `ok: true` ist und zum exakten Video passt (SHA-256). Werkzeug `vorlagen/system/schnitt/ton_check.py` (Geräusche ohne Wort, Pausen > 0,5 s, Doppelungen/Neuansätze, überlange Wörter, knappes Ende; `--speichern`, `--stimme`, `--abgenommen "Grund"`). Folge: alle 13 freigegebenen Reels ab 30.11. werden übersprungen, bis sie geprüft/bereinigt sind.
- **14.12.: 200 Karussells nach viralem Plan (Loris: „bis ich wieder Zeit für Reels und Abnahme habe“).** Themenplan `strategie/24_karussell_plan_200.md/.json` (15.12.2026–04.07.2027, Wochentags-Raster, Trichter 99/47/54, Triple Hook auf Folie 1). Täglich 17:45 Karussell + 12:15 Ja/Nein-Story. **In Batches à 30** (Werte 2027 je Batch gegen kern/rechtsstand prüfen). **Batch 1 = Nr. 1–30** (15.12.–15.01.) gebaut, gerendert, fachlich geprüft (Korrekturen: #7 Belegvorhaltepflicht statt § 150 Abs. 7 AO, #19 ELStAM ohne Religion, #28 Einzelunternehmer getrennt beurteilt), freigegeben. Neue Kommentar-Stichwörter mit DM: BESCHEID, LOHN, FAMILIE, FRIST, BELEG, VERKAUF, ELSTER, VERMIETUNG, START. Reels 32/33 + Storys pausiert (Ton-Abnahme offen). **Wochenüberblick montags 8:34** (geplante Aufgabe), Loris kann per Nummer stoppen. Nächster Batch (31–60) spätestens ab 05.01. bauen.

## 👉 Braucht dich

- 🔴 **Verpasst** `50-reel-gebaeude-afa` (Mo 30.11. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `38-reel-pruefpfad` (Di 01.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `53-reel-iab` (Mi 02.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `34-reel-einspruch` (Fr 04.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `34-story-tipp` (Fr 04.12. 17:50): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `54-reel-reverse-charge` (Sa 05.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `43-reel-par35` (Mo 07.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `55-reel-thesaurierung` (Di 08.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `39-reel-holding` (Mi 09.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `57-reel-verlust-8c` (Fr 11.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Verpasst** `i12-reel-insider-mbs-excel` (Sa 12.12. 17:45): war freigegeben, ist aber nicht online gegangen – Zeit neu setzen oder von Hand posten
- 🔴 **Überfällig** `40-reel-formeln` (Mo 14.12. 17:45): freigegeben, seit 191 Min. über der Zeit und nicht online – Posten-Lauf/Wächter in Actions prüfen

## ⏭️ Nächste 7 Tage

| Wann | Was | Status | Hinweis |
|---|---|---|---|
| Mo 14.12. 17:45 | 🎬 Reel `o37-reel-solaranlage` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 07.11.: Content-Offensive (Aufnahme 07.11., letzter Take), Reel-ID G11, Zielgruppen-Match 55 % (Schätzung). Engine premium/offensive.html, Einflug-/Pop-up-Übergänge, Pop-ups wortgenau, animierter CTA. Freigabe Loris 07.11. („volle Freigabe für den Bau“, Reihenfolge nach Match ab morgen). · 07.11. 23:15: v2 – nur letzter Take (Neuansätze per Whisper-Prüfung entfernt), keine Wind-Grafik, Hook = echtes Video (grüne Jacke, Büro), Pop-ups. KI-LABEL: Hintergrund KI-bearbeitet → nach dem Posten in der App KI-Info einschalten. · 08.11. Wochentag: Mo 14.12. – Match 55 % + Tages-Passung +0 = 55. Hook-Gesicht: KI-Lippensynchron (Runway, aus Standbild des Büro-Videos, Stimme = Loris' Originalton). KI-LABEL Pflicht: in der App „KI-Info“ einschalten. |
| Mo 14.12. 17:45 | 🎬 Reel `40-reel-formeln` | 🟢 freigegeben (geht automatisch online) | 14.11.: Loris „Go … alles umsetzen“ – vorgezogen 2027-01-12 → 2026-12-10 (Insider/Fertiges statt Offensive). · 07.11.: umgeplant 2026-12-03 → 2027-01-12 (Content-Offensive zuerst, Loris: höchster Zielgruppen-Match zuerst). · 06.11.: umgeplant 2026-11-07 → 2026-12-03 (Loris „Go“: Insider-Themen zuerst, Zielgruppe jetzt 54 % Frauen, 35–54 J.; GmbH/Excel nach hinten). · 30.10.: Musik neu (136_modern_jazz_leicht, hell/rhythmisch – Loris: keine düstere Musik), einmalig neu abgemischt. · 26.10. abends: Reihenfolge Insider-Serie zuerst (Loris). · 25.10. nachm.: Takt 1 Beitrag/Tag 17:45, Reels täglich, Karussell Mi+So (Loris nach Auswertung), jetzt 2026-11-03. · 25.10. nachm.: 1 Reel + 1 Karussell pro Tag bis 08.11. (Loris), jetzt 2026-10-28 11:45. · 25.10. ~12:30: Reihenfolge nach Wochentag/Stimmung neu (Loris), jetzt 2026-10-27 11:45. · 25.10.: volle Freigabe Loris (Premium-Look mit Stimme), Raster 2026-10-28 11:45. · 24.10.: mit Loris' Stimme (Aufnahme 21.10.) neu gebaut nach Wissen 24.10. (Hook ab Frame 1, Bau schnitt/p40_reel_stimme_bauen.py, Vorschau vorschau_stimme.png). Wartet auf go. · 14.10. Nachtlauf: aus Bibliothek (R2 gegengelesen, $C$12-Satz korrigiert), Reel ohne Stimme 13,7 s, −18,0 LUFS, Atmo Tippen + Fehlerton im Hook, Musik 12 Pop Electronic. Fall „=WENNFEHLER(…; 0): Fehler weg, Steuer auch“ + 2 Lösungen (XVERWEIS statt Festwert, Namen statt $C$12) = 3 Punkte; MAX/ABRUNDEN bewusst weggelassen (stehen schon im Paragraf-Formel-Reel 24.10.). Karten aus karussell/excel_formeln Folien 6, 2, 5 (schnitt/p36_40_karten_bauen.py), Titelbild + Abspann TOOL neu (jobs/p40_reel_formeln.json), Schnitt schnitt/p40_reel_formeln.json. Raster Mi A verlangt Stimme → Abweichung (ohne Aufnahme). · 26.10. abends: Trichter-Mix (Wissen 21, Ziel Follower) → 2026-11-07. |
| Di 15.12. 12:15 | 📱 Story `o38-story-bitcoin` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 08.11.: Teaser-Story zum Reel o38-reel-bitcoin (17:45 gleicher Tag), Frage + Emoji-Antwort statt Repost (Wissen 22.10.). Freigabe Loris 08.11. („Bau sie. Volle Freigabe.“). |
| Di 15.12. 12:15 | 📱 Story `32-story-janein` | pausiert | 14.12.: pausiert bis zur Ton-Abnahme durch Loris; Slot geht an Karussell-Batch 1. 18.11.: Loris „Storys … wieder auf Autopilot“ – Ja/Nein-Teaser mit Ein-Tipp-Reaktion (👏/😮) zum Feed-Beitrag des Tages (Job vorlagen/system/jobs/storys_janein_2026-11-18.json). |
| Di 15.12. 12:15 | 📱 Story `k2-001-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Di 15.12. 17:45 | 🎬 Reel `o38-reel-bitcoin` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 07.11.: Content-Offensive (Aufnahme 07.11., letzter Take), Reel-ID G13, Zielgruppen-Match 51 % (Schätzung). Engine premium/offensive.html, Einflug-/Pop-up-Übergänge, Pop-ups wortgenau, animierter CTA. Freigabe Loris 07.11. („volle Freigabe für den Bau“, Reihenfolge nach Match ab morgen). · 07.11. 23:15: v2 – nur letzter Take (Neuansätze per Whisper-Prüfung entfernt), keine Wind-Grafik, Hook = echtes Video (grüne Jacke, Büro), Pop-ups. KI-LABEL: Hintergrund KI-bearbeitet → nach dem Posten in der App KI-Info einschalten. · 08.11. Wochentag: Di 15.12. – Match 51 % + Tages-Passung +0 = 51. Hook-Gesicht: KI-Lippensynchron (Runway, aus Standbild des Büro-Videos, Stimme = Loris' Originalton). KI-LABEL Pflicht: in der App „KI-Info“ einschalten. |
| Di 15.12. 17:45 | 🎬 Reel `32-reel-mindeststeuer` | pausiert | 14.12.: pausiert bis zur Ton-Abnahme durch Loris; Slot geht an Karussell-Batch 1. 14.11.: Loris „Go … alles umsetzen“ – vorgezogen 2027-01-13 → 2026-12-11 (Insider/Fertiges statt Offensive). · 07.11.: umgeplant 2026-12-04 → 2027-01-13 (Content-Offensive zuerst, Loris: höchster Zielgruppen-Match zuerst). · 06.11.: umgeplant 2026-11-30 → 2026-12-04 (Loris „Go“: Insider-Themen zuerst, Zielgruppe jetzt 54 % Frauen, 35–54 J.; GmbH/Excel nach hinten). · 30.10.: Musik neu (122_lofi_hiphop, hell/rhythmisch – Loris: keine düstere Musik), einmalig neu abgemischt. · 26.10. abends: Reihenfolge Insider-Serie zuerst (Loris). · 25.10. nachm.: Takt 1 Beitrag/Tag 17:45, Reels täglich, Karussell Mi+So (Loris nach Auswertung), jetzt 2026-11-14. · 25.10. nachm.: 1 Reel + 1 Karussell pro Tag bis 08.11. (Loris), jetzt 2026-11-08 17:45. · 25.10. ~12:30: Reihenfolge nach Wochentag/Stimmung neu (Loris), jetzt 2026-11-02 11:45. · 25.10.: volle Freigabe Loris (Premium-Look mit Stimme), Raster 2026-11-02 11:45. · 24.10.: mit Loris' Stimme (Aufnahme 21.10.) neu gebaut nach Wissen 24.10. (Hook ab Frame 1, Bau schnitt/p32_reel_stimme_bauen.py, Vorschau vorschau_stimme.png), alte Fassung reel_ohne_stimme.mp4. Wartet auf go. · 14.10. Nachtlauf: aus Bibliothek (R3 gegengelesen), Reel ohne Stimme 14,6 s (Titelbild reel_mindeststeuer + 3 Karten nach karussell/mindeststeuer + Abspann TOOL), Musik 12_pop_electronic. Schnitt: vorlagen/system/schnitt/p32_reel_mindeststeuer.json |
| Di 15.12. 17:45 | 🖼️ Karussell `k2-001-karussell-vorlaeufig_vermerk` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 165 Abs. 1, 2 AO (Vorläufigkeit, Änderung von Amts wegen), § 164 AO (Vorbehalt), § 355 Abs. 1 AO (Einspruchsfrist 1 Monat, Rechtsstand ao.einspruch.frist_monate). Keine konkreten Vermerk-Themen genannt, weil BMF-Liste nicht geprüft. |
| Mi 16.12. 12:15 | 📱 Story `o39-story-finanzamt-software` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 08.11.: Teaser-Story zum Reel o39-reel-finanzamt-software (17:45 gleicher Tag), Frage + Emoji-Antwort statt Repost (Wissen 22.10.). Freigabe Loris 08.11. („Bau sie. Volle Freigabe.“). |
| Mi 16.12. 12:15 | 📱 Story `33-story-janein` | pausiert | 14.12.: pausiert bis zur Ton-Abnahme durch Loris; Slot geht an Karussell-Batch 1. 18.11.: Loris „Storys … wieder auf Autopilot“ – Ja/Nein-Teaser mit Ein-Tipp-Reaktion (👏/😮) zum Feed-Beitrag des Tages (Job vorlagen/system/jobs/storys_janein_2026-11-18.json). |
| Mi 16.12. 12:15 | 📱 Story `k2-002-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mi 16.12. 17:45 | 🎬 Reel `o39-reel-finanzamt-software` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 07.11.: Content-Offensive (Aufnahme 07.11., letzter Take), Reel-ID M5, Zielgruppen-Match 45 % (Schätzung). Engine premium/offensive.html, Einflug-/Pop-up-Übergänge, Pop-ups wortgenau, animierter CTA. Freigabe Loris 07.11. („volle Freigabe für den Bau“, Reihenfolge nach Match ab morgen). · 07.11. 23:15: v2 – nur letzter Take (Neuansätze per Whisper-Prüfung entfernt), keine Wind-Grafik, Hook = echtes Video (grüne Jacke, Büro), Pop-ups. KI-LABEL: Hintergrund KI-bearbeitet → nach dem Posten in der App KI-Info einschalten. · 08.11. Wochentag: Mi 16.12. – Match 45 % + Tages-Passung +3 = 48. Hook-Gesicht: KI-Lippensynchron (Runway, aus Standbild des Büro-Videos, Stimme = Loris' Originalton). KI-LABEL Pflicht: in der App „KI-Info“ einschalten. |
| Mi 16.12. 17:45 | 🎬 Reel `33-reel-paragraf-formel` | pausiert | 14.12.: pausiert bis zur Ton-Abnahme durch Loris; Slot geht an Karussell-Batch 1. 14.11.: Loris „Go … alles umsetzen“ – vorgezogen 2027-01-14 → 2026-12-12 (Insider/Fertiges statt Offensive). · 07.11.: umgeplant 2026-12-05 → 2027-01-14 (Content-Offensive zuerst, Loris: höchster Zielgruppen-Match zuerst). · 06.11.: umgeplant 2026-12-03 → 2026-12-05 (Loris „Go“: Insider-Themen zuerst, Zielgruppe jetzt 54 % Frauen, 35–54 J.; GmbH/Excel nach hinten). · 30.10.: Musik neu (115_marimba_corporate, hell/rhythmisch – Loris: keine düstere Musik), einmalig neu abgemischt. · 26.10. abends: Reihenfolge Insider-Serie zuerst (Loris). · 25.10. nachm.: Takt 1 Beitrag/Tag 17:45, Reels täglich, Karussell Mi+So (Loris nach Auswertung), jetzt 2026-11-16. · 25.10. nachm.: 1 Reel + 1 Karussell pro Tag bis 08.11. (Loris), jetzt 2026-11-07 17:45. · 25.10. ~12:30: Reihenfolge nach Wochentag/Stimmung neu (Loris), jetzt 2026-11-02 17:45. · 25.10.: volle Freigabe Loris (Premium-Look mit Stimme), Raster 2026-11-01 11:45. · 24.10.: mit Loris' Stimme (Aufnahme 21.10.) neu gebaut nach Wissen 24.10. (Hook ab Frame 1, Bau schnitt/p33_reel_stimme_bauen.py, Vorschau vorschau_stimme.png), alte Fassung reel_ohne_stimme.mp4. Wartet auf go. · 24.10.: auf Mo 26.10. getauscht mit Bewirtung (go Loris), Umbau nach Wissen 24.10. offen. · 14.10. Nachtlauf: aus Bibliothek (R4 gegengelesen), Reel ohne Stimme 14,4 s (3 Normen als Formel: § 8 Nr. 1 GewStG, § 4 Abs. 5 S. 1 Nr. 1 EStG, § 8b Abs. 5 KStG; Abspann abspann_paragraf; Titelbild neu mit „Drei Normen“ statt „Fünf“). Raster Sa mittags = Stimme → Abweichung (keine Aufnahme). Schnitt: vorlagen/system/schnitt/p33_reel_paragraf_formel.json · 26.10. abends: Trichter-Mix (Wissen 21, Ziel Follower) → 2026-12-03. |
| Mi 16.12. 17:45 | 🖼️ Karussell `k2-002-karussell-weihnachtsfeier_freibetrag` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 19 Abs. 1 S. 1 Nr. 1a EStG: 110 € je Teilnehmer, max. 2 Veranstaltungen (Gesicherte Werte, Brief); Gesamtkosten inkl. USt geteilt durch Teilnehmer (R 19.5 LStR, nicht im Rechtsstand); Pauschalierung § 40 Abs. 2 S. 1 Nr. 2 EStG ohne Satz genannt. Rechnung 6.000/40=150, 150-110=40. |
| Do 17.12. 12:15 | 📱 Story `o40-story-nie-wieder-excel` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 08.11.: Teaser-Story zum Reel o40-reel-nie-wieder-excel (17:45 gleicher Tag), Frage + Emoji-Antwort statt Repost (Wissen 22.10.). Freigabe Loris 08.11. („Bau sie. Volle Freigabe.“). |
| Do 17.12. 12:15 | 📱 Story `59-story-janein` | 🟢 freigegeben (geht automatisch online) | 18.11.: Loris „Storys … wieder auf Autopilot“ – Ja/Nein-Teaser mit Ein-Tipp-Reaktion (👏/😮) zum Feed-Beitrag des Tages (Job vorlagen/system/jobs/storys_janein_2026-11-18.json). |
| Do 17.12. 17:45 | 🎬 Reel `o40-reel-nie-wieder-excel` | pausiert | 14.11.: Loris „Go … alles umsetzen“ – Offensive pausiert (o02–o07: 61–78 % übersprungen mit KI-Gesicht), bis echte Gesichts-Hooks da sind. · 07.11.: Content-Offensive (Aufnahme 07.11., letzter Take), Reel-ID H4, Zielgruppen-Match 44 % (Schätzung). Engine premium/offensive.html, Einflug-/Pop-up-Übergänge, Pop-ups wortgenau, animierter CTA. Freigabe Loris 07.11. („volle Freigabe für den Bau“, Reihenfolge nach Match ab morgen). · 07.11. 23:15: v2 – nur letzter Take (Neuansätze per Whisper-Prüfung entfernt), keine Wind-Grafik, Hook = echtes Video (grüne Jacke, Büro), Pop-ups. KI-LABEL: Hintergrund KI-bearbeitet → nach dem Posten in der App KI-Info einschalten. · 08.11. Wochentag: Do 17.12. – Match 44 % + Tages-Passung +0 = 44. Hook-Gesicht: KI-Lippensynchron (Runway, aus Standbild des Büro-Videos, Stimme = Loris' Originalton). KI-LABEL Pflicht: in der App „KI-Info“ einschalten. |
| Do 17.12. 17:45 | 🖼️ Karussell `59-karussell-pensionen` | 🟢 freigegeben (geht automatisch online) | 14.11.: Loris „Go … alles umsetzen“ – vorgezogen 2027-01-15 → 2026-12-13 (Insider/Fertiges statt Offensive). · 07.11.: umgeplant 2026-12-06 → 2027-01-15 (Content-Offensive zuerst, Loris: höchster Zielgruppen-Match zuerst). · 29.10.: verschoben 2026-12-02 → 2026-12-06 (K01 KI-Befehle am 04.11., Loris go). · 26.10. abends: Reihenfolge Insider-Serie zuerst (Loris). · 25.10. nachm.: Takt 1 Beitrag/Tag 17:45, Reels täglich, Karussell Mi+So (Loris nach Auswertung), jetzt 2026-12-02. · 25.10.: Termin 2026-11-05 11:45 reserviert, Premium-Look fertig, freigegeben (go Loris). · 14.10. Nachtlauf (d3): aus Bibliothek (R4 gegengelesen, keine offenen Punkte), karussell/pension Folien 1–5 unverändert; Folie 6 neu: „Speichern für die Gutachten-Saison“ + „Wer in deinem Team braucht das?“ + TOOL (jobs/p59_pensionen.json). Letzter Testmonat-Tag: Bildunterschrift mit Community-Auswahl „Welches Thema als Nächstes: A) Teilwertabschreibung oder B) Rechnungsabgrenzung?“. Fachlich: § 6a Abs. 1, Abs. 3 Satz 3 EStG (6 %), § 253 Abs. 2 und 6 HGB (10-Jahres-Durchschnitt, Ausschüttungssperre), § 274 HGB (Wahlrecht Aktivüberhang). Alt-Texte in alt_texte.json. |
| Fr 18.12. 12:15 | 📱 Story `41-story-janein` | 🟢 freigegeben (geht automatisch online) | 18.11.: Loris „Storys … wieder auf Autopilot“ – Ja/Nein-Teaser mit Ein-Tipp-Reaktion (👏/😮) zum Feed-Beitrag des Tages (Job vorlagen/system/jobs/storys_janein_2026-11-18.json). |
| Fr 18.12. 17:45 | 🖼️ Karussell `41-karussell-mythen` | 🟢 freigegeben (geht automatisch online) | 14.11.: Loris „Go … alles umsetzen“ – vorgezogen 2027-01-16 → 2026-12-14 (Insider/Fertiges statt Offensive). · 07.11.: umgeplant 2026-12-09 → 2027-01-16 (Content-Offensive zuerst, Loris: höchster Zielgruppen-Match zuerst). · 29.10.: verschoben 2026-12-06 → 2026-12-09 (K01 KI-Befehle am 04.11., Loris go). · 26.10. 15:30: Reihenfolge nach Viral-Potenzial (Loris: „das virale als erstes“) → 2026-10-28. · 26.10. abends: Reihenfolge Insider-Serie zuerst (Loris). · 25.10. nachm.: Takt 1 Beitrag/Tag 17:45, Reels täglich, Karussell Mi+So (Loris nach Auswertung), jetzt 2026-11-08. · 25.10.: Termin 2026-10-29 11:45 reserviert, Premium-Look fertig, freigegeben (go Loris). · 14.10. Nachtlauf: aus Bibliothek (R3 gegengelesen), karussell/mythen Folien 1–7 (nicht mythen_3), Folie 8 neu: Speichern + Weiterleiten + TOOL statt offener Kommentarfrage (jobs/p41_mythen.json). Ablaufhemmung § 147 Abs. 3 Satz 5 AO in der Bildunterschrift. alt_texte.json. · 28.10.→06.12. (Platz an Insider #14 Ferrari). |
| Sa 19.12. 12:15 | 📱 Story `k2-003-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Sa 19.12. 17:45 | 🖼️ Karussell `k2-003-karussell-putzhilfe_minijob` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 35a Abs. 1 EStG: 20 %, max. 510 € (Gesicherte Werte). Rechnung 2.000*20 %=400; 510/0,2=2.550. Bescheinigung der Minijob-Zentrale: Fachwissen, nicht im Rechtsstand. |
| So 20.12. 12:15 | 📱 Story `k2-004-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| So 20.12. 17:45 | 🖼️ Karussell `k2-004-karussell-ferienjob_kind` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 40a Abs. 1 S. 2 und Abs. 4 Nr. 1 EStG (18 Tage, 150 €/Tag, 19 €/h: Rechtsstand lst.pauschal.kurzfristig_grenzen); § 32 Abs. 4 EStG Erstausbildung ohne Einkommensgrenze (Altersgrenze bewusst nicht genannt); Zahl der Lohnsteuer-Freigrenze nicht genannt. Folie 1: beide Seiten 'gut'. |
| Mo 21.12. 12:15 | 📱 Story `k2-005-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mo 21.12. 17:45 | 🖼️ Karussell `k2-005-karussell-gesundheit_600` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 3 Nr. 34 EStG: 600 € je Kalenderjahr (Gesicherte Werte); Zusätzlichkeit § 8 Abs. 4 EStG (Fachwissen); Zertifizierung für externe Kurse (§ 20/20b SGB V) vereinfacht. Hinweis: gilt auch 2027 mit 600 €, im Plan aber 'noch 2026' wegen Jahresende. |

## 🗓️ Danach

| Wann | Was | Status | Hinweis |
|---|---|---|---|
| Di 22.12. 12:15 | 📱 Story `k2-006-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Di 22.12. 17:45 | 🖼️ Karussell `k2-006-karussell-bescheid_elster_postfach` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 122a Abs. 4 AO 4. Tag und § 355 Abs. 1 AO 1 Monat (Rechtsstand ao.bekanntgabe.elektronisch_tage, ao.einspruch.frist_monate); § 108 Abs. 3 AO Wochenende. Demo: 10.12.2026 Do + 4 = 14.12. Mo; +1 Monat = 14.01.2027 Do. Hinweis Rechtsstand: § 122a n. F. (Opt-out) ab 2027, Vier-Tage-Fiktion unverändert. |
| Mi 23.12. 12:15 | 📱 Story `k2-007-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mi 23.12. 17:45 | 🖼️ Karussell `k2-007-karussell-steuer_ordner_2026` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: Belegvorhaltepflicht ab VZ 2017, § 150 Abs. 7 AO (Absatz-Nummer aus Themenplan übernommen, nicht im Rechtsstand: bitte prüfen); keine Aufbewahrungsfristen genannt; 7 Fächer sind eigene Gliederung, § 35a Rechnung+Überweisung (Abs. 5 S. 3). |
| Do 24.12. 12:15 | 📱 Story `k2-008-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Do 24.12. 17:45 | 🖼️ Karussell `k2-008-karussell-kundengeschenke_50` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 4 Abs. 5 S. 1 Nr. 1 EStG 50 € Freigrenze (Rechtsstand abzug.geschenk.grenze); § 37b Abs. 1 EStG 30 %, 10.000 € (Rechtsstand lst.pauschal.sachzuwendung*). UNSICHER: Pauschalsteuer ändert NICHTS am Abzugsverbot (BMF-Schreiben zu § 37b, nicht gelesen); Satz 'Schenker übernimmt Steuer des Empfängers' nach Fachwissen. |
| Fr 25.12. 12:15 | 📱 Story `k2-009-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Fr 25.12. 17:45 | 🖼️ Karussell `k2-009-karussell-mythos_weihnachtsgeld` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 39b Abs. 3 EStG (sonstige Bezüge: Differenz Jahresarbeitslohn mit/ohne Bezug), § 32a EStG Progression, Veranlagung § 25 EStG. Keine Steuerwerte; Demo-Summe 36.000+2.000=38.000. Formulierung 'Erklärung gleicht aus' wie im Plan, gilt nur bei Veranlagung (nicht bei jedem Arbeitnehmer Pflicht). |
| Sa 26.12. 12:15 | 📱 Story `k2-010-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Sa 26.12. 17:45 | 🖼️ Karussell `k2-010-karussell-gold_haltefrist` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 23 Abs. 1 S. 1 Nr. 2 EStG 1 Jahr, § 23 Abs. 1 S. 3 EStG Besitzzeit Schenker (Gesicherte Werte); Erblasser nach S. 3 (Fachwissen); Freigrenze und Verlustverrechnung nur qualitativ. Demo: Kauf 10.05.2024, Frist bis 10.05.2025, verkaufbar ab 11.05.2025 (Fristberechnung §§ 187/188 BGB analog, bitte prüfen). |
| So 27.12. 12:15 | 📱 Story `k2-011-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| So 27.12. 17:45 | 🖼️ Karussell `k2-011-karussell-sparbuch_kind` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 20 Abs. 9 S. 1 EStG Sparer-Pauschbetrag 1.000 € (Rechtsstand est.sparer_pauschbetrag), § 32d EStG (Abgeltungsteuer, kein Prozentsatz genannt, da nicht im Rechtsstand), § 32d Abs. 6 Günstigerprüfung. Rechenbeispiel 1.200 − 1.000 = 200 € steuerpflichtig (Demo-Zahlen). |
| Mo 28.12. 12:15 | 📱 Story `k2-012-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mo 28.12. 17:45 | 🖼️ Karussell `k2-012-karussell-lohnabrechnung_5zeilen` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 39 EStG (Lohnsteuerabzugsmerkmale/ELStAM, Änderung durch Finanzamt), § 41c EStG (Änderung des Lohnsteuerabzugs durch den Arbeitgeber), § 8 Abs. 2 S. 11 EStG Sachbezug-Freigrenze 50 €/Monat (Rechtsstand lst.sachbezug.freigrenze_monat). Formulierung zur Rückwirkung bewusst allgemein (nach Lohnsteuerbescheinigung nur Steuererklärung). |
| Di 29.12. 12:15 | 📱 Story `k2-013-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Di 29.12. 17:45 | 🖼️ Karussell `k2-013-karussell-verspaetungszuschlag` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 152 Abs. 5 AO (0,25 % der festgesetzten Steuer, mind. 25 € je angefangenen Monat – gesicherter Wert), § 329 AO Zwangsgeld, § 162 AO Schätzung, § 109 AO Fristverlängerung, § 347 AO Einspruch. Beispiele: 2.000 € → 5 € < 25 € → 3 × 25 = 75 €; 20.000 € → 50 € → 3 × 50 = 150 € (Demo-Zahlen). Höhe des Zwangsgelds bewusst nicht genannt. |
| Mi 30.12. 12:15 | 📱 Story `k2-014-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mi 30.12. 17:45 | 🖼️ Karussell `k2-014-karussell-silvester_check` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 11 Abs. 2 EStG (Abflussprinzip: Zahlungstag zählt), § 10b EStG Spenden, § 9 EStG Werbungskosten, § 35a EStG Zahlung per Überweisung. Keine Beträge genannt. Ausnahme regelmäßig wiederkehrende Ausgaben (§ 11 Abs. 2 S. 2) bewusst weggelassen. |
| Do 31.12. 12:15 | 📱 Story `k2-015-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Do 31.12. 17:45 | 🖼️ Karussell `k2-015-karussell-heiraten_31_12` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 26 Abs. 1 EStG (Zusammenveranlagung, wenn die Ehe im VZ besteht), § 26a Einzelveranlagung als Wahlrecht, § 32a Abs. 5 EStG Splittingverfahren (halbieren, Steuer berechnen, verdoppeln). Keine Euro-Beträge für die Steuer (Demo nur Rechenweg). |
| Fr 01.01. 12:15 | 📱 Story `k2-016-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Fr 01.01. 17:45 | 🖼️ Karussell `k2-016-karussell-aenderungen_2027` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: Mindestlohn 2027 14,60 € (§ 1 MiLoV5, gesicherter Wert); Minijob-Grenze 14,60 × 130 / 3 = 1.898 / 3 = 632,67 € → aufgerundet 633 €/Monat; Jahr 633 × 12 = 7.596 €. Grundfreibetrag/Kindergeld 2027 nur 'wird noch veröffentlicht'. Vorjahr zur Gegenprobe: 13,90 × 130 / 3 = 602,33 → 603 € (Rechtsstand 2026). |
| Sa 02.01. 12:15 | 📱 Story `k2-017-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Sa 02.01. 17:45 | 🖼️ Karussell `k2-017-karussell-winterdienst_35a` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 35a Abs. 2 EStG haushaltsnahe Dienstleistungen 20 %, höchstens 4.000 € Ermäßigung (gesicherter Wert); § 35a Abs. 5 EStG Rechnung + unbare Zahlung. Beispiel 300 € × 20 % = 60 € (Demo-Zahlen). Winterdienst auf öffentlichem Gehweg: Verwaltungsauffassung (BMF-Schreiben zu § 35a), keine Rz. genannt. |
| So 03.01. 12:15 | 📱 Story `k2-018-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| So 03.01. 17:45 | 🖼️ Karussell `k2-018-karussell-trennungsjahr` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 26 Abs. 1 EStG (nicht dauernd getrennt leben; im Jahr der Trennung Zusammenveranlagung möglich, wenn im VZ zeitweise zusammengelebt), § 26a Einzelveranlagung, § 38b EStG Steuerklasse I bzw. II. BITTE FACHLICH GEGENLESEN (Trennungsjahr, H 26 EStH). |
| Mo 04.01. 12:15 | 📱 Story `k2-019-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mo 04.01. 17:45 | 🖼️ Karussell `k2-019-karussell-neuer_job_elstam` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 39e Abs. 4 EStG (Steuer-ID, Geburtsdatum, Haupt-/Nebenarbeitsverhältnis), § 39c EStG (Klasse VI ohne Angaben), § 38b EStG (Nebenjob = Klasse VI). Korrektur gegenüber Themenplan: Religion wird NICHT abgefragt, sie steht in den ELStAM. |
| Di 05.01. 12:15 | 📱 Story `k2-020-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Di 05.01. 17:45 | 🖼️ Karussell `k2-020-karussell-gewst_zwei_briefe` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 14 GewStG Messbetrag, § 16 GewStG Hebesatz, § 11 GewStG Freibetrag 24.500 € und Messzahl 3,5 % (Rechtsstand gewst.freibetrag.personen / gewst.messzahl), § 184 AO, § 351 Abs. 2 AO, § 355 AO. Rechnung 100.000 − 24.500 = 75.500 × 3,5 % = 2.642,50 × 400 % = 10.570 € (Demo, ohne Hinzurechnungen). |
| Mi 06.01. 12:15 | 📱 Story `k2-021-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mi 06.01. 17:45 | 🖼️ Karussell `k2-021-karussell-elster_konto_anlegen` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 87a AO (elektronische Kommunikation), § 150 AO (Erklärung nach amtlichem Muster); keine Zahlen/Fristen genannt, nur qualitativ (Tage). |
| Do 07.01. 12:15 | 📱 Story `k2-022-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Do 07.01. 17:45 | 🖼️ Karussell `k2-022-karussell-pendlerpauschale_38_cent` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 9 Abs. 1 S. 3 Nr. 4 EStG, 0,38 €/km ab km 1 und 4.500 € laut Rechtsstand (lst.entfernungspauschale_km/_hoechst), § 9a 1.230 €. Rechnung 15 × 0,38 = 5,70; × 220 = 1.254. |
| Fr 08.01. 12:15 | 📱 Story `k2-023-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Fr 08.01. 17:45 | 🖼️ Karussell `k2-023-karussell-mythos_chef_zahlt_richtig` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 38 Abs. 2 EStG (Arbeitnehmer Steuerschuldner, AG behält ein), § 46 EStG (Veranlagung); keine Zahlen. |
| Sa 09.01. 12:15 | 📱 Story `k2-024-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Sa 09.01. 17:45 | 🖼️ Karussell `k2-024-karussell-vermietung_angehoerige` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 21 Abs. 2 EStG: ab 66 % voller Abzug, 50-66 % Totalüberschussprognose, unter 50 % Aufteilung (gesicherter Wert laut Brief). Rechnung 360/800 = 45 %; 0,45 × 6.000 = 2.700. NEUES STICHWORT VERMIETUNG. |
| So 10.01. 12:15 | 📱 Story `k2-025-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| So 10.01. 17:45 | 🖼️ Karussell `k2-025-karussell-weg_belege_schlagen_meinung` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 90 AO (Mitwirkung), § 158 AO (Beweiskraft der Buchführung); allgemein formuliert, kein Einzelfall, keine Interna. Loris bitte Hook-Wortlaut bestätigen. |
| Mo 11.01. 12:15 | 📱 Story `k2-026-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mo 11.01. 17:45 | 🖼️ Karussell `k2-026-karussell-erechnung_ausstellen_2027` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: E-Rechnung Ausstellen ab 1.1.2027 bei Vorjahresumsatz > 800.000 €, sonst ab 1.1.2028 (§ 27 Abs. 38 UStG; gesicherter Wert, deckt sich mit 2027.json ust.erechnung.uebergang). 'Empfang seit 1.1.2025 für alle' ist Allgemeinwissen, nicht im Brief. |
| Di 12.01. 12:15 | 📱 Story `k2-027-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Di 12.01. 17:45 | 🖼️ Karussell `k2-027-karussell-fragebogen_erfassung` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 138 Abs. 1b AO (elektronischer Fragebogen), § 37 EStG (Vorauszahlungen, Anpassung Abs. 3); keine Zahlen, keine Frist. NEUES STICHWORT START. |
| Mi 13.01. 12:15 | 📱 Story `k2-028-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Mi 13.01. 17:45 | 🖼️ Karussell `k2-028-karussell-freiberufler_oder_gewerbe` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 18 Abs. 1 Nr. 1 EStG (Katalog, ähnliche Berufe, Eigenverantwortung), § 2 GewStG (GewSt nur Gewerbebetrieb), § 15 Abs. 3 Nr. 1 EStG (Abfärbung, hier nur grob). Unsicher: Abfärbung bei Einzelunternehmern nur qualitativ. |
| Do 14.01. 12:15 | 📱 Story `k2-029-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Do 14.01. 17:45 | 🖼️ Karussell `k2-029-karussell-tierliste_absetzbar` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 9 Abs. 1 S. 3 Nr. 4 EStG (0,38 €), § 35a Abs. 3 EStG (20 %, max. 1.200 €; Rechnung+Überweisung nach § 35a Abs. 5 S. 3 aus Allgemeinwissen), § 9a EStG 1.230 €. Einordnung S-F ist Wertung. |
| Fr 15.01. 12:15 | 📱 Story `k2-030-story-janein` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). |
| Fr 15.01. 17:45 | 🖼️ Karussell `k2-030-karussell-mythos_selbststaendig_weniger_steuer` | 🟢 freigegeben (geht automatisch online) | 14.12.: Batch 1 der 200 Karussells (Loris: Autopilot, Wochenüberblick montags). Geprüft: § 2 Abs. 2 Nr. 1 EStG (Gewinn als Einkunft), § 15 EStG, § 37 EStG (Vorauszahlungen, vierteljährlich = Allgemeinwissen, Daten nicht genannt). Demo 80.000 - 30.000 = 50.000. |

## ✅ Zuletzt veröffentlicht (Autopilot)

- Mo 14.12. 12:15 · 📱 Story `40-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4052059056902365150) (online 2026-12-14 16:45)
- So 13.12. 17:45 · 🖼️ Karussell `46-karussell-dividenden-8b` · [ansehen](https://www.instagram.com/p/Dg5OgJ9IMPD/) (online 2026-12-13 17:45)
- So 13.12. 12:15 · 📱 Story `46-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4051332376127625356) (online 2026-12-13 16:41)
- Sa 12.12. 12:15 · 📱 Story `i12-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4050480782560833721) (online 2026-12-12 12:29)
- Fr 11.12. 12:15 · 📱 Story `57-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4049883700721090606) (online 2026-12-11 16:43)
- Do 10.12. 17:45 · 🖼️ Karussell `51-karussell-kapitalertraege` · [ansehen](https://www.instagram.com/p/DgxgF46EWVx/) (online 2026-12-10 17:45)
- Do 10.12. 12:15 · 📱 Story `51-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4049033489437932468) (online 2026-12-10 12:34)
- Mi 09.12. 12:15 · 📱 Story `39-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4048433372163268902) (online 2026-12-09 16:41)
- Di 08.12. 12:15 · 📱 Story `55-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4047611555848040356) (online 2026-12-08 13:28)
- Mo 07.12. 12:15 · 📱 Story `43-story-janein` · [ansehen](https://www.instagram.com/stories/maehrsteuern/4046873515680421959) (online 2026-12-07 13:02)

## 📈 Zahlen (täglich ca. 08:45)

**1409 Follower** · 62 Beiträge im Profil (Abruf 2026-12-14) · **+0** seit 2026-12-13
Reichweite pro Tag: 10.12. **145** · 11.12. **130** · 12.12. **141** · 13.12. **149**

| Story (letzte 24 h) | Aufrufe | Erreicht | Antworten | Profilbesuche | Follows |
|---|---|---|---|---|---|
| So 13.12. 16:41 | 141 | 121 | 0 | 0 | 0 |

| Beitrag (letzte 14 Tage) | Aufrufe | Erreicht | Likes | Komm. | Gespeichert | Geteilt |
|---|---|---|---|---|---|---|
| So 13.12. 17:45 [Dividenden unter GmbHs: 95 % steuerfrei ](https://www.instagram.com/p/Dg5OgJ9IMPD/) | 47 (+7) | 17 | 1 | 1 | 0 | 0 |
| Do 10.12. 17:45 [Kapitalerträge: Die Bank behält 25 % ein](https://www.instagram.com/p/DgxgF46EWVx/) | 102 (+0) | 36 | 3 | 1 | 0 | 0 |
| So 06.12. 17:45 [Jahresabschluss-Glossar: 5 Begriffe, die](https://www.instagram.com/p/DgnM-hEFCH8/) | 106 (+0) | 39 | 3 | 1 | 0 | 0 |
| Do 03.12. 17:45 [Festsetzungsverjährung: Nach vier Jahren](https://www.instagram.com/p/DgfemF7FTTr/) | 249 (+0) | 147 | 4 | 1 | 0 | 0 |
| Di 01.12. 19:14 [„Woher kommt diese Zahl?“ – die Frage ko](https://www.instagram.com/p/DgamQMhINYz/) | 91 (+0) | 37 | 2 | 3 | 0 | 0 |

Rohdaten: `automatik/statistik/`, Auswertung: `strategie/06_auswertung.md`

## ⚙️ Automatik

| Ablauf | Wann | Letzter Lauf |
|---|---|---|
| Lage + Google-Kalender | alle 15 Min. (LAGE.md, Kalender-Sync, Wächter) | ✅ ok |
| Posten | alle 15 Min. (postet freigegebene Einträge) | ✅ ok |
| Freigabe | bei neuen Entwürfen / Antwort im Issue | ✅ ok |
| Statistik | täglich ca. 08:45 | ✅ ok |
| Schlüssel verlängern | am 1. des Monats ca. 06:27 | 🔴 [fehlgeschlagen](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/actions/runs/49237523350) Mo 14.12. 08:46 |
| Radar + LinkedIn | täglich ca. 07:00 (Issue mit Arbeitsliste) | ✅ ok |
| Kommentare | nach jedem Posten-Takt (Vorschläge ins Issue) | ✅ ok |
| Wochenbericht | sonntags ca. 18:00 (ein Issue) | ✅ ok |
| Musik holen | nur von Hand | ✅ ok |

## 📜 Protokoll – jede Änderung

🤖 Autopilot · ✅ Freigabe · 📈 Statistik · 🎵 Musik · 🔀 Merge · ✍️ von Hand / Claude

**Mo 14.12.2026**
- 16:45 🤖 Autopilot: 40-story-janein veroeffentlicht ([`cddb842`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/cddb842894394b6a5f4d39286a5cd63f670847c3))
  - Plan: `40-story-janein` status: freigegeben → veroeffentlicht; `40-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4052059056902365150
- 16:41 🤖 Autopilot: Dateien fuer 40-story-janein vorbereitet ([`5567bd9`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/5567bd94b0a03dfd9add037a3fedadd1ac641076))
  - `posts/40_2026-10-28_reel_formeln`
- 08:53 📈 Statistik 2026-12-14 ([`3bf2a28`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/3bf2a28ef922b3de08e968979bcc5a764a2171c0))
  - `automatik/statistik`
- 08:46 ✍️ Vorbilder-Radar: Ausreißer der Woche ([`d1d8b52`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d1d8b522065e7013e089177dc12f90a1609fb061))
  - `recherche/vorbilder.json`, `recherche/vorbilder_bericht.md`
- 08:44 📡 Radar 2026-12-14: 0 Beiträge, 0 DM-Entwürfe ([`5e9b53b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/5e9b53bacdf55a45bfbf6000b0a7a16829abd22b))
  - `automatik/interaktion`
- 08:44 🔑 Schlüssel: Ablaufdaten aktualisiert ([`0e103d2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/0e103d2988423d111595cc79851fd476bb4681af))
  - `automatik/schluessel_ablauf.json`
- 07:18 ✍️ Wochenbericht KW 2026-50 ([`d8bcbb3`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d8bcbb34b5cb7709546ddcf66c6960bbbc7b60a8))
  - `automatik/statistik`

**So 13.12.2026**
- 23:25 📈 Statistik 2026-12-13 ([`0fa2272`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/0fa22721ac65b35a47a75f8c966cc02e5e62765c))
  - `automatik/statistik`
- 20:55 📡 Radar 2026-12-13: 0 Beiträge, 0 DM-Entwürfe ([`a3a1af2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/a3a1af24a1a05be383cedba269f21b4fd59fe594))
  - `automatik/interaktion`
- 19:00 ✍️ Wochenbericht KW 2026-50 ([`4df967d`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/4df967dbb82eb4cdf0982133ec0ad6f90bbb2052))
  - `automatik/statistik`
- 17:45 🤖 Autopilot: 46-karussell-dividenden-8b veroeffentlicht ([`0be8f4a`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/0be8f4a988393eff6cffdddca0280d68f3b1bb7b))
  - Plan: `46-karussell-dividenden-8b` status: freigegeben → veroeffentlicht; `46-karussell-dividenden-8b` online: https://www.instagram.com/p/Dg5OgJ9IMPD/
- 16:41 🤖 Autopilot: Dateien fuer 46-karussell-dividenden-8b vorbereitet ([`e199149`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e199149e7293c0a441e6d0cdc37da8f1ecc55f36))
  - `posts/46_2026-11-01_dividenden_8b`
- 16:41 🤖 Autopilot: 46-story-janein veroeffentlicht ([`f24ad7a`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/f24ad7aec07d521f5bcd9e01cea7629a5810d799))
  - Plan: `46-story-janein` status: freigegeben → veroeffentlicht; `46-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4051332376127625356
- 16:39 🤖 Autopilot: Dateien fuer 46-story-janein vorbereitet ([`e34547f`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e34547f1894543737598b3edf00fc37824bfe2f8))
  - `posts/46_2026-11-01_dividenden_8b`

**Sa 12.12.2026**
- 23:47 🔑 Schlüssel: Ablaufdaten aktualisiert ([`fe30e2b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/fe30e2b3b020d852eb12c541b7e0ec419c8ea48d))
  - `automatik/schluessel_ablauf.json`
- 21:44 📡 Radar 2026-12-12: 0 Beiträge, 0 DM-Entwürfe ([`36a8118`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/36a8118397ccd453dfeeb935531074c2cc7d95b7))
  - `automatik/interaktion`
- 12:29 🤖 Autopilot: i12-story-janein veroeffentlicht ([`12c7aa9`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/12c7aa998515e0dcce099307b3bace0c7da8e613))
  - Plan: `i12-story-janein` status: freigegeben → veroeffentlicht; `i12-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4050480782560833721
- 12:27 🤖 Autopilot: Dateien fuer i12-story-janein vorbereitet ([`d1d94d2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d1d94d2f23d9c1df700c092a420fe0cb6a080720))
  - `posts/i12_2026-10-26_insider_mbs_excel`
- 01:00 📈 Statistik 2026-12-12 ([`0ce7d60`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/0ce7d6022db4b9b0f1f436e5cc806de0233c4cc2))
  - `automatik/statistik`

**Fr 11.12.2026**
- 22:58 📡 Radar 2026-12-11: 0 Beiträge, 0 DM-Entwürfe ([`806a805`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/806a8051321e547276559dfe4118291ab0084c7b))
  - `automatik/interaktion`
- 21:09 🔑 Schlüssel: Ablaufdaten aktualisiert ([`f05150d`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/f05150d5d443147436d05f0a9893f7c97d03de7f))
  - `automatik/schluessel_ablauf.json`
- 16:43 🤖 Autopilot: 57-story-janein veroeffentlicht ([`f8c871b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/f8c871b44c6dbd3f4543d5ca1d11dd8d3ef31bb5))
  - Plan: `57-story-janein` status: freigegeben → veroeffentlicht; `57-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4049883700721090606
- 16:40 🤖 Autopilot: Dateien fuer 57-story-janein vorbereitet ([`349a5e8`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/349a5e8c551f11da2ce01295cdd86c094705ec8b))
  - `posts/57_2026-11-07_reel_verlust_8c`
- 00:37 📈 Statistik 2026-12-10 ([`5e6eb11`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/5e6eb11450386f96898ca8fbd1b5ffffc0da5778))
  - `automatik/statistik`

**Do 10.12.2026**
- 21:52 📡 Radar 2026-12-10: 0 Beiträge, 0 DM-Entwürfe ([`b383efb`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/b383efb3c0515d36ca77e703c0848ebb449656ae))
  - `automatik/interaktion`
- 17:48 🔑 Schlüssel: Ablaufdaten aktualisiert ([`7cd62d2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/7cd62d2c3f00220817dccb7665fae434c89d5eee))
  - `automatik/schluessel_ablauf.json`
- 17:45 🤖 Autopilot: 51-karussell-kapitalertraege veroeffentlicht ([`536a44b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/536a44b6eeefabe0c383ea1a0adcb9d7eec1da56))
  - Plan: `51-karussell-kapitalertraege` status: freigegeben → veroeffentlicht; `51-karussell-kapitalertraege` online: https://www.instagram.com/p/DgxgF46EWVx/
- 16:39 🤖 Autopilot: Dateien fuer 51-karussell-kapitalertraege vorbereitet ([`0ac403c`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/0ac403cee7a27616b25b0bd6157f3c5c3b820005))
  - `posts/51_2026-11-03_kapitalertraege`
- 12:34 🤖 Autopilot: 51-story-janein veroeffentlicht ([`4f82157`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/4f82157bd2b328100c81bebf5be206479ded71d2))
  - Plan: `51-story-janein` status: freigegeben → veroeffentlicht; `51-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4049033489437932468
- 12:31 🤖 Autopilot: Dateien fuer 51-story-janein vorbereitet ([`ac88fff`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ac88fff7454b2a7221155e73cce1f2e891800177))
  - `posts/51_2026-11-03_kapitalertraege`

**Mi 09.12.2026**
- 17:19 🔑 Schlüssel: Ablaufdaten aktualisiert ([`d84f3e9`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d84f3e9b25c512d31375ffc457aa08b7389189b4))
  - `automatik/schluessel_ablauf.json`
- 16:41 🤖 Autopilot: 39-story-janein veroeffentlicht ([`1daa14f`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/1daa14ffa985aa3e7c73c7365130b5d746c605ca))
  - Plan: `39-story-janein` status: freigegeben → veroeffentlicht; `39-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4048433372163268902
- 16:39 🤖 Autopilot: Dateien fuer 39-story-janein vorbereitet ([`e423328`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e42332834b22c1f29a6a1210c52d3658cfaf9b55))
  - `posts/39_2026-10-28_reel_holding`
- 09:11 📈 Statistik 2026-12-09 ([`fa2a13a`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/fa2a13ab2b6314947c629194ebf4ff74b9163751))
  - `automatik/statistik`
- 09:05 📡 Radar 2026-12-09: 0 Beiträge, 0 DM-Entwürfe ([`d5810e9`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d5810e90700d6c20b03345d69009e65fb4eb5b83))
  - `automatik/interaktion`

**Di 08.12.2026**
- 20:08 📈 Statistik 2026-12-08 ([`2db9ff6`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/2db9ff6e20aa0f94cf3258bce4fbae4c9f91ee0b))
  - `automatik/statistik`
- 17:41 📡 Radar 2026-12-08: 0 Beiträge, 0 DM-Entwürfe ([`b2f7bb0`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/b2f7bb0307b21c903aabbb8fcbabe6dcbfbb3bfa))
  - `automatik/interaktion`
- 13:28 🤖 Autopilot: 55-story-janein veroeffentlicht ([`50f275e`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/50f275e31ae7acb667fe9dba7d3fb384f219ce84))
  - Plan: `55-story-janein` status: freigegeben → veroeffentlicht; `55-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4047611555848040356
- 13:26 🤖 Autopilot: Dateien fuer 55-story-janein vorbereitet ([`27517b6`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/27517b6b509c6de95f6edfc5c2eb8200fbc00541))
  - `posts/55_2026-11-06_reel_thesaurierung`

<details><summary>Älter als 7 Tage</summary>

**Mo 07.12.2026**
- 21:20 📈 Statistik 2026-12-07 ([`e5d1fc3`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e5d1fc3b5a1dbe13d2cf15ec8cc48c336bfdfe60))
  - `automatik/statistik`
- 18:00 ✍️ Vorbilder-Radar: Ausreißer der Woche ([`70a946e`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/70a946e3d89e6ae2a84f84cd8f14d91b55356f26))
  - `recherche/vorbilder.json`, `recherche/vorbilder_bericht.md`
- 17:58 📡 Radar 2026-12-07: 0 Beiträge, 0 DM-Entwürfe ([`8d50c8f`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/8d50c8f7126a6f4aa61bd0535f3b30d642a303f0))
  - `automatik/interaktion`
- 16:44 🔑 Schlüssel: Ablaufdaten aktualisiert ([`bce6fc6`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/bce6fc62a058eb6fc7d6d274773eef8edbed1cc0))
  - `automatik/schluessel_ablauf.json`
- 13:02 🤖 Autopilot: 43-story-janein veroeffentlicht ([`7ee248c`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/7ee248cf096d609b23787fe57d7852566a9369f7))
  - Plan: `43-story-janein` status: freigegeben → veroeffentlicht; `43-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4046873515680421959
- 13:00 🤖 Autopilot: Dateien fuer 43-story-janein vorbereitet ([`debf094`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/debf0944145a9b940f0f2fc521030c5ce625111a))
  - `posts/43_2026-10-30_reel_par35`

**So 06.12.2026**
- 23:45 ✍️ Wochenbericht KW 2026-49 ([`a646e70`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/a646e7034fa6c449f70c9e817318b77405fbda2c))
  - `automatik/statistik`
- 17:45 🤖 Autopilot: 44-karussell-glossar veroeffentlicht ([`06941f3`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/06941f35814d3938aee7e808ef4987aeabdac325))
  - Plan: `44-karussell-glossar` status: freigegeben → veroeffentlicht; `44-karussell-glossar` online: https://www.instagram.com/p/DgnM-hEFCH8/
- 17:03 📈 Statistik 2026-12-06 ([`90279ae`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/90279aed832bee2a1e3a16aa8a9fd99d0ca78ab8))
  - `automatik/statistik`
- 16:39 🤖 Autopilot: Dateien fuer 44-karussell-glossar vorbereitet ([`3d8495b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/3d8495ba823ab6734a65de5137989670308e06dc))
  - `posts/44_2026-10-30_glossar`
- 16:36 🔑 Schlüssel: Ablaufdaten aktualisiert ([`740f2b5`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/740f2b59ab444afd141691bb0c7ddd0306989819))
  - `automatik/schluessel_ablauf.json`
- 15:24 📡 Radar 2026-12-06: 0 Beiträge, 0 DM-Entwürfe ([`e7869e8`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e7869e83be407330237317ffdee0024fb50a5334))
  - `automatik/interaktion`
- 13:36 🤖 Autopilot: 44-story-janein veroeffentlicht ([`c39be51`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/c39be5133fba878e5d690b0d82ac95bc9264727a))
  - Plan: `44-story-janein` status: freigegeben → veroeffentlicht; `44-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4046166014878808018
- 13:34 🤖 Autopilot: Dateien fuer 44-story-janein vorbereitet ([`29efa8b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/29efa8b1575dbbe9957e5e4eff684a169cd750e5))
  - `posts/44_2026-10-30_glossar`

**Sa 05.12.2026**
- 17:01 📈 Statistik 2026-12-05 ([`cf84838`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/cf848380d2e6cff1f01cea5fffd04af9c55c8f9b))
  - `automatik/statistik`
- 16:41 🤖 Autopilot: 54-story-janein veroeffentlicht ([`45798a2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/45798a23a26be2149b6478d6687e6a2c7189b255))
  - Plan: `54-story-janein` status: freigegeben → veroeffentlicht; `54-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4045534143929116598
- 16:39 🤖 Autopilot: Dateien fuer 54-story-janein vorbereitet ([`374bfa0`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/374bfa03f5cfdab62490789ad0fb4570f8e17a5a))
  - `posts/54_2026-11-05_reel_reverse_charge`
- 08:30 📡 Radar 2026-12-05: 0 Beiträge, 0 DM-Entwürfe ([`d6e6a9e`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d6e6a9edc143e1131d60cb883f41586a7de55dea))
  - `automatik/interaktion`

**Fr 04.12.2026**
- 16:42 🤖 Autopilot: 34-story-janein veroeffentlicht ([`7645055`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/7645055da474b348856d0376efe03c3817949965))
  - Plan: `34-story-janein` status: freigegeben → veroeffentlicht; `34-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4044809985137606465
- 16:40 🤖 Autopilot: Dateien fuer 34-story-janein vorbereitet ([`050cc48`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/050cc488a2deba5f6e656a1ba1aebcf448b9dd25))
  - `posts/34_2026-10-25_reel_einspruch`
- 09:27 📈 Statistik 2026-12-04 ([`46ad58b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/46ad58beb1a356c72c580c9b0adc9ce2652aa902))
  - `automatik/statistik`
- 06:57 📡 Radar 2026-12-04: 0 Beiträge, 0 DM-Entwürfe ([`6c53eca`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/6c53ecab3f7567f105b233aab4757289f6333c3a))
  - `automatik/interaktion`

**Do 03.12.2026**
- 17:45 🤖 Autopilot: 56-karussell-verjaehrung veroeffentlicht ([`36677c9`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/36677c95d2c56e169bb8b58a5f939fd0cad70d5a))
  - Plan: `56-karussell-verjaehrung` status: freigegeben → veroeffentlicht; `56-karussell-verjaehrung` online: https://www.instagram.com/p/DgfemF7FTTr/
- 16:39 🤖 Autopilot: Dateien fuer 56-karussell-verjaehrung vorbereitet ([`dcf305a`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/dcf305ac583aa262af7d56b4ad703138449a4c1a))
  - `posts/56_2026-11-06_verjaehrung`
- 14:19 🤖 Autopilot: 56-story-janein veroeffentlicht ([`79e45cd`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/79e45cd9fe15b583a7377ab498af24fe020cd4fe))
  - Plan: `56-story-janein` status: freigegeben → veroeffentlicht; `56-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4044013032556950474
- 14:16 🤖 Autopilot: Dateien fuer 56-story-janein vorbereitet ([`3bb46be`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/3bb46be00783e9f42e868a616c47ee52c65c8cfd))
  - `posts/56_2026-11-06_verjaehrung`
- 09:22 📈 Statistik 2026-12-03 ([`c390350`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/c390350737b0546d6e323d28bb4b4eeecaf541b4))
  - `automatik/statistik`
- 06:02 📡 Radar 2026-12-03: 8 Beiträge, 0 DM-Entwürfe ([`587cfe6`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/587cfe69ea0272519c59d523d454d27ab61424c9))
  - `automatik/interaktion`

**Mi 02.12.2026**
- 12:15 🤖 Autopilot: 53-story-janein-reel veroeffentlicht ([`be3f108`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/be3f108b29674a3ae1037a1a6d54de26b0a4cf54))
  - Plan: `53-story-janein-reel` status: freigegeben → veroeffentlicht; `53-story-janein-reel` online: https://www.instagram.com/stories/maehrsteuern/4043220020758663837
- 12:01 🤖 Autopilot: Dateien fuer 53-story-janein-reel vorbereitet ([`a83d30f`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/a83d30f472b77fc88839be85410522486f4fa904))
  - `posts/53_2026-11-04_iab`
- 04:38 📈 Statistik 2026-12-02 ([`e1978d3`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e1978d3ff3e57b9a6bcd23a5304647e431665b7b))
  - `automatik/statistik`
- 00:54 📡 Radar 2026-12-02: 8 Beiträge, 0 DM-Entwürfe ([`462e1ca`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/462e1caeebc1b949bec5cda0459fabe7aae5ffc4))
  - `automatik/interaktion`

**Di 01.12.2026**
- 19:14 🤖 Autopilot: 38k-karussell-pruefpfad veroeffentlicht ([`1b7ad89`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/1b7ad89dda708a81462ad92473754226e3d58b0d))
  - Plan: `38k-karussell-pruefpfad` status: freigegeben → veroeffentlicht; `38k-karussell-pruefpfad` online: https://www.instagram.com/p/DgamQMhINYz/
- 19:10 🤖 Autopilot: Dateien fuer 38k-karussell-pruefpfad vorbereitet ([`e733fa4`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/e733fa4665cb6c278db4de189dc9734409633cd2))
  - `posts/38k_2026-12-01_pruefpfad_karussell`
- 19:08 ✍️ Karussell 38k Prüfpfad aus Story-Thema 01.12. (Loris volle Freigabe), sofort posten ([`45078e3`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/45078e3db49e46b47be9c95cb25a937829a29749))
  - Plan: neu `38k-karussell-pruefpfad` (2026-12-01 19:15, freigegeben)
- 13:23 🤖 Autopilot: 38-story-janein veroeffentlicht ([`dab3bc2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/dab3bc235969bdf5e12e074a5c77b38e57ff3704))
  - Plan: `38-story-janein` status: freigegeben → veroeffentlicht; `38-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4042535495691659215
- 13:20 🤖 Autopilot: Dateien fuer 38-story-janein vorbereitet ([`81ae5bf`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/81ae5bf77e9ec6d2491906399493b8eca2f42572))
  - `posts/38_2026-10-27_reel_pruefpfad`

**Mo 30.11.2026**
- 20:48 📈 Statistik 2026-11-30 ([`96f11d6`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/96f11d62bb07dd66a656ef03ac260235cec9cad0))
  - `automatik/statistik`
- 17:59 ✍️ Vorbilder-Radar: Ausreißer der Woche ([`ca4673c`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ca4673c4846484d7da9604432f285a4d7802202e))
  - `recherche/viral_liste.csv`, `recherche/vorbilder.json`, `recherche/vorbilder_bericht.md`
- 17:56 📡 Radar 2026-11-30: 8 Beiträge, 0 DM-Entwürfe ([`03e7d4e`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/03e7d4edffd10861dbabd190bb4cf0d7bda665d4))
  - `automatik/interaktion`
- 12:15 🤖 Autopilot: 50-story-janein veroeffentlicht ([`376d232`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/376d232d28e04bb10dc478ccf9ea7720b9e342fa))
  - Plan: `50-story-janein` status: freigegeben → veroeffentlicht; `50-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4041755342723449467
- 11:31 🤖 Autopilot: Dateien fuer 50-story-janein vorbereitet ([`9fbc60c`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/9fbc60c82b7029a01102bc73ca1e2bf8cc330332))
  - `posts/50_2026-11-03_reel_gebaeude_afa`

**So 29.11.2026**
- 20:14 ✍️ Wochenbericht KW 2026-48 ([`61e030d`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/61e030d6294812c2ff3a69dfd1d81e473adfc962))
  - `automatik/statistik`
- 17:45 🤖 Autopilot: 53-karussell-iab veroeffentlicht ([`ee2b6e0`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ee2b6e0084fa48b948c155fbc8cf73d16438197f))
  - Plan: `53-karussell-iab` status: freigegeben → veroeffentlicht; `53-karussell-iab` online: https://www.instagram.com/p/DgVLXTykcFm/
- 17:02 📈 Statistik 2026-11-29 ([`3cc0594`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/3cc05946d4e76dc7a27627e9145cd6a56cca8499))
  - `automatik/statistik`
- 16:39 🤖 Autopilot: Dateien fuer 53-karussell-iab vorbereitet ([`fcd72ad`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/fcd72ad60f98aa6f98a1c5834b347810ccbcc44f))
  - `posts/53_2026-11-04_iab`
- 15:16 📡 Radar 2026-11-29: 8 Beiträge, 0 DM-Entwürfe ([`b5e9e85`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/b5e9e85e4890c3b69315c85b1f5afb7d2c262829))
  - `automatik/interaktion`
- 13:36 🤖 Autopilot: Reel nur noch mit bestandenem Ton-Check (ton_check.json + SHA-256); Handwerker-Reel archiviert ([`ab52d50`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ab52d501e46d8f9d208ffb634633d897f9283b87))
  - Plan: `o21-reel-handwerker-silvester` status: veroeffentlicht → archiviert
- 12:15 🤖 Autopilot: 53-story-janein-karussell veroeffentlicht ([`d7a2a7b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d7a2a7b74e1ca3f0f371230ac94dbb3a741e7c35))
  - Plan: `53-story-janein-karussell` status: freigegeben → veroeffentlicht; `53-story-janein-karussell` online: https://www.instagram.com/stories/maehrsteuern/4041047402702363058
- 12:04 🤖 Autopilot: Dateien fuer 53-story-janein-karussell vorbereitet ([`45b1593`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/45b1593925833ce1d92356e9612a2f4bb94bcc57))
  - `posts/53_2026-11-04_iab`

**Sa 28.11.2026**
- 22:43 🤖 Autopilot: o21-reel-handwerker-silvester veroeffentlicht ([`73af272`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/73af2728692e5917f66c2727766c3ff02696ea2e))
  - Plan: `o21-reel-handwerker-silvester` status: freigegeben → veroeffentlicht; `o21-reel-handwerker-silvester` online: https://www.instagram.com/reel/DgTPpl5C7DD/
- 16:41 🤖 Autopilot: Dateien fuer o21-reel-handwerker-silvester vorbereitet ([`57db088`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/57db088be7808229a9bf2f73156375c9c9b97f56))
  - `posts/o21_2026-11-28_handwerker_silvester`
- 16:41 🤖 Autopilot: o21-story-handwerker-silvester veroeffentlicht ([`75f9b60`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/75f9b60859a6479e18bef19c18bd454fd1e3a747))
  - Plan: `o21-story-handwerker-silvester` status: freigegeben → veroeffentlicht; `o21-story-handwerker-silvester` online: https://www.instagram.com/stories/maehrsteuern/4040460785012739140
- 16:39 🤖 Autopilot: Dateien fuer o21-story-handwerker-silvester vorbereitet ([`162f525`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/162f525b70ce71469b4973acbb61fed29fc42d10))
  - `posts/o21_2026-11-28_handwerker_silvester`
- 15:13 📡 Radar 2026-11-28: 8 Beiträge, 0 DM-Entwürfe ([`43a9866`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/43a98667aa580a718c95602805553bc838431dbf))
  - `automatik/interaktion`
- 14:29 ✍️ Lage: Anzeige Mein Weg #01 (27./28.11.) eingetragen, 1,16 € je Follower ([`3b77137`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/3b77137128627b37d92bd64f5c391388069ce1da))
  - `LAGE.html`, `automatik/lage_notizen.md`
- 14:24 📈 Statistik 2026-11-28 ([`737243f`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/737243f5243e5b19fe1f9eda4017c8598cc8d1e1))
  - `automatik/statistik`
- 14:18 ✍️ Samstag 28.11.: Handwerker-vor-Silvester-Reel 17:45 + Teaser 16:40 freigegeben (Loris) ([`39f974e`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/39f974ebdb617b1978e37f3f137f12696599c313))
  - Plan: `o21-story-handwerker-silvester` status: pausiert → freigegeben; `o21-story-handwerker-silvester` zeit: 2026-11-28 12:15 → 2026-11-28 16:40; `o21-reel-handwerker-silvester` status: pausiert → freigegeben
- 12:16 ✍️ Zeitplan um 4 Tage verschoben: Autopilot stand wegen GitHub-Abrechnungssperre seit 25.11. still ([`d4ddbe1`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/d4ddbe171beeea274efb2f633b5d7c5ab7053ab7))
  - Plan: `53-karussell-iab` zeit: 2026-11-25 17:45 → 2026-11-29 17:45; `50-reel-gebaeude-afa` zeit: 2026-11-26 17:45 → 2026-11-30 17:45; `38-reel-pruefpfad` zeit: 2026-11-27 17:45 → 2026-12-01 17:45; `53-reel-iab` zeit: 2026-11-28 17:45 → 2026-12-02 17:45; `56-karussell-verjaehrung` zeit: 2026-11-29 17:45 → 2026-12-03 17:45; `34-reel-einspruch` zeit: 2026-11-30 17:45 → 2026-12-04 17:45; `54-reel-reverse-charge` zeit: 2026-12-01 17:45 → 2026-12-05 17:45; `44-karussell-glossar` zeit: 2026-12-02 17:45 → 2026-12-06 17:45; `43-reel-par35` zeit: 2026-12-03 17:45 → 2026-12-07 17:45; `55-reel-thesaurierung` zeit: 2026-12-04 17:45 → 2026-12-08 17:45; `39-reel-holding` zeit: 2026-12-05 17:45 → 2026-12-09 17:45; `51-karussell-kapitalertraege` zeit: 2026-12-06 17:45 → 2026-12-10 17:45; `57-reel-verlust-8c` zeit: 2026-12-07 17:45 → 2026-12-11 17:45; `i12-reel-insider-mbs-excel` zeit: 2026-12-08 17:45 → 2026-12-12 17:45; `34-story-tipp` zeit: 2026-11-30 17:50 → 2026-12-04 17:50; `46-karussell-dividenden-8b` zeit: 2026-12-09 17:45 → 2026-12-13 17:45; `40-reel-formeln` zeit: 2026-12-10 17:45 → 2026-12-14 17:45; `32-reel-mindeststeuer` zeit: 2026-12-11 17:45 → 2026-12-15 17:45; `33-reel-paragraf-formel` zeit: 2026-12-12 17:45 → 2026-12-16 17:45; `59-karussell-pensionen` zeit: 2026-12-13 17:45 → 2026-12-17 17:45; `41-karussell-mythen` zeit: 2026-12-14 17:45 → 2026-12-18 17:45; `53-story-janein-karussell` zeit: 2026-11-25 12:15 → 2026-11-29 12:15; `50-story-janein` zeit: 2026-11-26 12:15 → 2026-11-30 12:15; `38-story-janein` zeit: 2026-11-27 12:15 → 2026-12-01 12:15; `53-story-janein-reel` zeit: 2026-11-28 12:15 → 2026-12-02 12:15; `56-story-janein` zeit: 2026-11-29 12:15 → 2026-12-03 12:15; `34-story-janein` zeit: 2026-11-30 12:15 → 2026-12-04 12:15; `54-story-janein` zeit: 2026-12-01 12:15 → 2026-12-05 12:15; `44-story-janein` zeit: 2026-12-02 12:15 → 2026-12-06 12:15; `43-story-janein` zeit: 2026-12-03 12:15 → 2026-12-07 12:15; `55-story-janein` zeit: 2026-12-04 12:15 → 2026-12-08 12:15; `39-story-janein` zeit: 2026-12-05 12:15 → 2026-12-09 12:15; `51-story-janein` zeit: 2026-12-06 12:15 → 2026-12-10 12:15; `57-story-janein` zeit: 2026-12-07 12:15 → 2026-12-11 12:15; `i12-story-janein` zeit: 2026-12-08 12:15 → 2026-12-12 12:15; `46-story-janein` zeit: 2026-12-09 12:15 → 2026-12-13 12:15; `40-story-janein` zeit: 2026-12-10 12:15 → 2026-12-14 12:15; `32-story-janein` zeit: 2026-12-11 12:15 → 2026-12-15 12:15; `33-story-janein` zeit: 2026-12-12 12:15 → 2026-12-16 12:15; `59-story-janein` zeit: 2026-12-13 12:15 → 2026-12-17 12:15; `41-story-janein` zeit: 2026-12-14 12:15 → 2026-12-18 12:15

**Di 24.11.2026**
- 19:24 📈 Statistik 2026-11-24 ([`1879de9`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/1879de93cbad2382b199b42075b72af1c0651d0b))
  - `automatik/statistik`
- 17:45 🤖 Autopilot: 48-reel-firmenwagen veroeffentlicht ([`0ae0f58`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/0ae0f582ec16c0b70b898065589a8ae1c9f5b47c))
  - Plan: `48-reel-firmenwagen` status: freigegeben → veroeffentlicht; `48-reel-firmenwagen` online: https://www.instagram.com/reel/DgITR74gV45/
- 16:56 📡 Radar 2026-11-24: 8 Beiträge, 0 DM-Entwürfe ([`48b0222`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/48b0222a36e67d31659aba81534e3e3b769d12e0))
  - `automatik/interaktion`
- 16:39 🤖 Autopilot: Dateien fuer 48-reel-firmenwagen vorbereitet ([`ff5e18b`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ff5e18b9722ce49632f59b1c9c31f4ac20c4340f))
  - `posts/48_2026-11-02_reel_firmenwagen`
- 12:15 🤖 Autopilot: 48-story-janein veroeffentlicht ([`579459f`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/579459fd27b56f6d01ec914915292cdcdab5c5a8))
  - Plan: `48-story-janein` status: freigegeben → veroeffentlicht; `48-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4037407093590526479
- 11:30 🤖 Autopilot: Dateien fuer 48-story-janein vorbereitet ([`364019c`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/364019c29ecce62e9c221e49a3cead9e75d6461b))
  - `posts/48_2026-11-02_reel_firmenwagen`

**Mo 23.11.2026**
- 19:52 📈 Statistik 2026-11-23 ([`ef28cb2`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ef28cb28a5aa9becf2039801ce6b839d1fe5b8dd))
  - `automatik/statistik`
- 17:45 🤖 Autopilot: 49-reel-kleinunternehmer veroeffentlicht ([`5e80fcd`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/5e80fcda5f72b008ccf98216369412d35dc79064))
  - Plan: `49-reel-kleinunternehmer` status: freigegeben → veroeffentlicht; `49-reel-kleinunternehmer` online: https://www.instagram.com/reel/DgFuzCXgFmz/
- 17:06 ✍️ Vorbilder-Radar: Ausreißer der Woche ([`9b7cc70`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/9b7cc70a2b9c5c89d328f3e633763ae38241dd63))
  - `recherche/viral_liste.csv`, `recherche/vorbilder.json`, `recherche/vorbilder_bericht.md`
- 17:03 📡 Radar 2026-11-23: 8 Beiträge, 0 DM-Entwürfe ([`654c2c4`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/654c2c4fdd60f8e1e7082dccf09eabee6de6fdec))
  - `automatik/interaktion`
- 16:41 🤖 Autopilot: Dateien fuer 49-reel-kleinunternehmer vorbereitet ([`ed4c035`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/ed4c03524bc1e23a7b92d492a32c712cad14c7fc))
  - `posts/49_2026-11-02_reel_kleinunternehmer`
- 14:02 🤖 Autopilot: 49-story-janein veroeffentlicht ([`528982d`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/528982d840bac22b763db4b205ea1ea86f12b485))
  - Plan: `49-story-janein` status: freigegeben → veroeffentlicht; `49-story-janein` online: https://www.instagram.com/stories/maehrsteuern/4036756907843025746
- 14:00 🤖 Autopilot: Dateien fuer 49-story-janein vorbereitet ([`cc83cbb`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/cc83cbbbce874856ec75e4018648cbb034a8df57))
  - `posts/49_2026-11-02_reel_kleinunternehmer`
- 12:42 ✍️ Reel 49 Kleinunternehmer: animierter Triple Hook am Anfang (Ton unverändert) ([`a016018`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/a0160184883a4488978a88b8dee82f791416cf31))
  - `posts/49_2026-11-02_reel_kleinunternehmer`

**So 22.11.2026**
- 18:30 ✍️ Wochenbericht KW 2026-47 ([`7ef9a86`](https://github.com/MBS-maehrsteuern/Instagram-maehrsteuern/commit/7ef9a8683a37720c24e3d13177d0e379609275ab))
  - `automatik/statistik`

</details>
