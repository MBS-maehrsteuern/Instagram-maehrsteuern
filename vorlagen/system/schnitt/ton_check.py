#!/usr/bin/env python3
"""Ton-Check für fertige Reels (Pflicht vor jeder Freigabe, Loris 30.10. + 29.11.).

Prüft die Endfassung (mp4 oder wav) auf:
  1. Geräusche ohne Wort  – Seufzer, Atmer, Lacher, Wind: Pegel deutlich über Grundrauschen,
                             aber kein erkanntes Wort (≥ 0,20 s).
  2. Lange Pausen         – Lücke zwischen zwei Wörtern > 0,5 s.
  3. Versprecher          – Wort oder Wortpaar direkt doppelt, abgebrochene Wortanfänge.
  4. Abgeschnittenes Ende – letztes Wort endet < 0,15 s vor Dateiende.
Aufruf:  python3 ton_check.py reel.mp4 [--json bericht.json]
Exit 0 = sauber, 1 = Befunde (Bericht lesen, Stellen anhören, schneiden, erneut prüfen).
"""
import argparse, json, os, re, subprocess, sys, tempfile, wave
import numpy as np

PAUSE_MAX = 0.5
GERAEUSCH_MIN = 0.12
WORT_MAX_PRO_ZEICHEN = 0.16   # normal ~0,06–0,09 s je Buchstabe
ENDE_LUFT = 0.15


def lade(pfad):
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pfad, "-map", "0:a:0", "-ac", "1", "-ar", "16000", tmp], check=True)
    with wave.open(tmp) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.unlink(tmp)
    return a


def woerter(a):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a, language="de", word_timestamps=True, vad_filter=False,
                           condition_on_previous_text=False)
    return [dict(w=x.word.strip(), s=x.start, e=x.end, p=x.probability) for s in segs for x in s.words]


def pegel(a, fen=0.02):
    n = int(16000 * fen)
    k = len(a) // n
    r = np.sqrt((a[:k * n].reshape(k, n) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(r), fen


def pruefe(pfad):
    a = lade(pfad)
    dauer = len(a) / 16000
    W = woerter(a)
    db, fen = pegel(a)
    grund = np.percentile(db, 15)
    sprache = np.percentile(db, 80)
    schwelle = grund + 0.45 * (sprache - grund)   # klar hörbar, aber leiser als Sprache reicht
    befunde = []

    # 1. Geräusche außerhalb von Wörtern (Wortgrenzen ±60 ms Toleranz)
    belegt = np.zeros(len(db), bool)
    for w in W:
        i0 = max(0, int((w["s"] - 0.06) / fen)); i1 = min(len(db), int((w["e"] + 0.06) / fen) + 1)
        belegt[i0:i1] = True
    laut = (db > schwelle) & ~belegt
    i = 0
    while i < len(laut):
        if laut[i]:
            j = i
            while j < len(laut) and laut[j]:
                j += 1
            if (j - i) * fen >= GERAEUSCH_MIN:
                befunde.append(dict(art="geraeusch_ohne_wort", von=round(float(i * fen), 2), bis=round(float(j * fen), 2),
                                    pegel_db=round(float(db[i:j].max() - grund), 1)))
            i = j
        else:
            i += 1

    # 2. Lange Pausen
    for x, y in zip(W, W[1:]):
        if y["s"] - x["e"] > PAUSE_MAX:
            befunde.append(dict(art="pause", von=round(float(float(x["e"])), 2), bis=round(float(float(y["s"])), 2),
                                nach=x["w"], vor=y["w"]))

    # 3. Versprecher: Doppelungen und abgebrochene Wörter
    norm = [re.sub(r"[^\wäöüß]", "", w["w"].lower()) for w in W]
    for k in range(1, len(norm)):
        if norm[k] and norm[k] == norm[k - 1] and len(norm[k]) > 2:
            befunde.append(dict(art="doppelt", von=round(float(W[k - 1]["s"]), 2), bis=round(float(W[k]["e"]), 2), wort=W[k]["w"]))
        if k > 1 and norm[k - 1:k + 1] == norm[k - 3:k - 1] and all(norm[k - 3:k + 1]):
            befunde.append(dict(art="doppelt_paar", von=round(float(W[k - 3]["s"]), 2), bis=round(float(W[k]["e"]), 2),
                                text=" ".join(w["w"] for w in W[k - 1:k + 1])))
        if norm[k - 1] and norm[k].startswith(norm[k - 1]) and len(norm[k - 1]) >= 2 and norm[k] != norm[k - 1] \
                and W[k]["s"] - W[k - 1]["e"] < 0.6 and W[k - 1]["e"] - W[k - 1]["s"] < 0.35:
            befunde.append(dict(art="neuansatz", von=round(float(W[k - 1]["s"]), 2), bis=round(float(W[k]["e"]), 2),
                                text=W[k - 1]["w"] + " … " + W[k]["w"]))
    for w in W:
        if w["p"] < 0.35 and len(w["w"]) > 3:
            befunde.append(dict(art="unsicheres_wort", von=round(float(w["s"]), 2), bis=round(float(w["e"]), 2), wort=w["w"],
                                hinweis="evtl. angeschnitten/genuschelt – anhören"))

    # 3b. Überlange Wörter: Whisper schluckt Seufzer/Neuansätze gern in ein Wort (o21 „offene“ = 3,0 s)
    for w, n in zip(W, norm):
        d = w["e"] - w["s"]
        if d > max(0.8, WORT_MAX_PRO_ZEICHEN * max(len(n), 1)):
            befunde.append(dict(art="wort_zu_lang", von=round(float(w["s"]), 2), bis=round(float(w["e"]), 2), wort=w["w"],
                                dauer=round(d, 2), hinweis="darin steckt oft ein Seufzer/Versprecher – anhören"))

    # 4. Ende
    if W and dauer - W[-1]["e"] < ENDE_LUFT:
        befunde.append(dict(art="ende_knapp", von=round(float(W[-1]["s"]), 2), bis=round(float(dauer), 2), wort=W[-1]["w"]))

    return dict(datei=pfad, dauer=round(dauer, 2), woerter=len(W),
                text=" ".join(w["w"] for w in W), befunde=sorted(befunde, key=lambda b: b["von"]),
                ok=not befunde)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("datei"); ap.add_argument("--json")
    ap.add_argument("--stimme", help="zusätzlich die reine Stimmspur prüfen (weniger Fehlalarme durch Musik/SFX)")
    ap.add_argument("--speichern", action="store_true",
                    help="ton_check.json neben das Video legen (Pflicht für den Autopiloten)")
    ap.add_argument("--abgenommen", help="Befunde nach Anhören bewusst akzeptiert: Begründung (z. B. 'Steuern x3 ist Stilmittel')")
    a = ap.parse_args()
    r = pruefe(a.datei)
    if a.stimme:
        rs = pruefe(a.stimme)
        r["befunde_stimme"] = rs["befunde"]; r["ok"] = r["ok"] and rs["ok"]
    if a.abgenommen:
        r["abgenommen"] = a.abgenommen; r["ok"] = True
    if a.json:
        json.dump(r, open(a.json, "w"), ensure_ascii=False, indent=1, default=float)
    if a.speichern:
        import hashlib
        r["sha256"] = hashlib.sha256(open(a.datei, "rb").read()).hexdigest()
        ziel = os.path.join(os.path.dirname(os.path.abspath(a.datei)), "ton_check.json")
        json.dump(r, open(ziel, "w"), ensure_ascii=False, indent=1, default=float)
        print("gespeichert:", ziel)
    print(("✓ sauber" if r["ok"] else f"✗ {len(r['befunde'])} Befunde") + f" – {r['datei']} ({r['dauer']} s)")
    for b in r["befunde"]:
        print("  ", b)
    sys.exit(0 if r["ok"] else 1)
