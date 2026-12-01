#!/usr/bin/env python3
"""Stimmspur säubern, OHNE Zeitverschiebung (Bild bleibt synchron) – Loris 29.11.

Alles zwischen den erkannten Wörtern wird stummgeschaltet (Seufzer, Atmer, Schmatzer, Wind), mit 25 ms Blende.
Zusätzlich lassen sich Bereiche gezielt stummschalten (Versprecher, doppelte Wörter):
    python3 stimme_saeubern.py ton/stimme.wav ton/stimme_sauber.wav [--stumm 27.22-27.66 ...] [--rand 0.06]
Danach mit premium/reel_bauen.py --nur-ton neu mischen und ton_check.py laufen lassen.
"""
import argparse, json, subprocess, sys, wave
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__file__))
import ton_check

ap = argparse.ArgumentParser()
ap.add_argument("ein"); ap.add_argument("aus")
ap.add_argument("--stumm", nargs="*", default=[], help="zusätzliche Bereiche von-bis in s")
ap.add_argument("--rand", type=float, default=0.06, help="Luft um jedes Wort in s")
ap.add_argument("--bericht")
a = ap.parse_args()

w = wave.open(a.ein); p = w.getparams(); roh = w.readframes(p.nframes); w.close()
x = np.frombuffer(roh, np.int16).astype(np.float32).reshape(-1, p.nchannels)
sr = p.framerate
W = ton_check.woerter(ton_check.lade(a.ein))

maske = np.zeros(len(x), np.float32)
# v2 (Loris 01.12.: v1 schnitt Wortendungen ab, weil Whisper Wortenden zu früh setzt):
# Nicht an Whisper-Grenzen schneiden, sondern an echten Stille-Stellen. Jede zusammenhängende „laute Insel“
# (Pegel über Grundrauschen) bleibt KOMPLETT erhalten, sobald sie ein Wort berührt – samt Ausklang.
# Stumm wird nur eine Insel, die kein Wort berührt (Seufzer, Atmer, Wind in einer Pause).
fen = 0.01; n = int(sr * fen); mono = x.mean(1)
k_ = len(mono) // n
db = 20 * np.log10(np.sqrt((mono[:k_ * n].reshape(k_, n) / 32768) ** 2).mean(1) + 1e-12)
grund = np.percentile(db, 10); sprache = np.percentile(db, 85)
laut = db > grund + 0.25 * (sprache - grund)
# kleine Löcher (< 80 ms, z. B. Verschlusslaute) füllen, damit Wörter eine Insel bleiben
i = 0
while i < k_:
    if not laut[i]:
        j = i
        while j < k_ and not laut[j]:
            j += 1
        if j - i < 8 and i > 0 and j < k_:
            laut[i:j] = True
        i = j
    else:
        i += 1
wortfen = np.zeros(k_, bool)
for wd in W:
    wortfen[max(0, int((wd["s"] - 0.05) / fen)):min(k_, int((wd["e"] + 0.05) / fen) + 1)] = True
i = 0
while i < k_:
    if laut[i]:
        j = i
        while j < k_ and laut[j]:
            j += 1
        seg = mono[i * n:j * n]
        zcr = float(((seg[:-1] * seg[1:]) < 0).mean()) if len(seg) > 1 else 0
        # behalten, wenn die Insel ein Wort berührt ODER stimmhaft-laut ist (Whisper überhört manchmal Wörter,
        # z. B. „ab“ in 55 bei 10,8 s). Stumm nur: leise Insel oder rauschig-hauchig (Atmer/Seufzer, zcr > 0,10).
        stimmhaft_laut = db[i:j].max() > sprache - 18 and zcr <= 0.10
        if wortfen[i:j].any() or stimmhaft_laut:   # ganz behalten + 120 ms Ausklang, 40 ms Anlauf
            maske[max(0, (i - 4) * n):min(len(x), (j + 12) * n)] = 1
        i = j
    else:
        i += 1
for b in a.stumm:
    v, b2 = map(float, b.split("-"))
    maske[int(v * sr):int(b2 * sr)] = 0
# weiche Blenden (25 ms), damit kein Klick entsteht
k = int(0.025 * sr); kern = np.ones(k, np.float32) / k
maske = np.convolve(maske, kern, mode="same").clip(0, 1)
y = (x * maske[:, None]).clip(-32768, 32767).astype(np.int16)
o = wave.open(a.aus, "wb"); o.setparams(p); o.writeframes(y.tobytes()); o.close()
stumm_s = float((maske < 0.5).sum()) / sr
print(f"✓ {a.aus}: {len(W)} Wörter, {stumm_s:.1f} s stummgeschaltet, Länge unverändert {len(x)/sr:.2f} s")
if a.bericht:
    json.dump(dict(woerter=W, stumm=a.stumm, rand=a.rand), open(a.bericht, "w"), ensure_ascii=False, indent=1, default=float)
