"""Soundtrack for 12-skazka (29 s), synced to the GSAP timeline in index.html.
    python3 videos/12-skazka/sound.py out.wav
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from audio_lib import Mix, SR, tvec, note

m = Mix(29.0, seed=1212)


def buzz(d=0.7):
    t = tvec(d)
    s = np.sin(2 * np.pi * 150 * t) + 0.5 * np.sin(2 * np.pi * 300 * t)
    return s * (np.sin(2 * np.pi * 14 * t) > 0) * np.minimum(1, (d - t) / 0.05)


def creak(d=0.6):
    t = tvec(d)
    f = 180 + 120 * np.sin(np.pi * t / d)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t))
    return (0.5 * tone + m.bandnoise(d, 300, 1500)) * np.sin(np.pi * t / d)


def heartbeat():
    t = tvec(0.25)
    return np.sin(2 * np.pi * (50 + 40 * np.exp(-t * 20)) * t) * np.exp(-t * 14)


def pen(d):
    t = tvec(d)
    strokes = 0.5 + 0.5 * np.sin(2 * np.pi * 7 * t) * np.sin(2 * np.pi * 2.3 * t)
    return m.bandnoise(d, 2500, 8000) * strokes * np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.1)


# ---- A: fairy-tale opening (sparse music box + soft pad) ----
m.add(m.pad([note('C4'), note('E4'), note('G4')], 4.2), 0, 0.07, 0, rev=0.6)
m.sparkle(0.3, ['G5', 'C6', 'E6', 'G6', 'C7', 'E7'], 0.12, 0.12)
for tt, nm in [(0.4, 'E5'), (1.1, 'G5'), (1.8, 'C6'), (2.5, 'B5'), (3.2, 'A5'), (3.9, 'G5')]:
    m.add(m.musicbox(note(nm), 2.0), tt, 0.16, 0, rev=0.7)
m.add(buzz(), 2.9, 0.18, 0.5, rev=0.05)
m.add(m.pop(900), 3.2, 0.2, -0.2, rev=0.2)                 # surprised "o!"

# ---- B: phone ----
m.add(m.whoosh(0.6, 300, 4000), 3.95, 0.3, 0.4, rev=0.2)
m.add(m.bell(note('G6'), 0.6), 4.85, 0.22, 0, rev=0.3)       # notification
m.add(m.bell(note('C7'), 0.9), 4.95, 0.22, 0, rev=0.3)
m.add(m.pop(600), 5.5, 0.35, 0, rev=0.15)                    # envelope pops in
m.sparkle(6.2, ['C6', 'E6', 'G6', 'C7'], 0.12, 0.13)         # morph shimmer
for tt in (7.0, 7.36, 7.72):
    m.add(heartbeat(), tt, 0.5, 0, rev=0.1)
    m.add(heartbeat(), tt + 0.16, 0.35, 0, rev=0.1)

# ---- warm music from the door scene on ----
m.music_loop(7.9, 8, gain=0.9)                               # 7.9 .. 23.9 + ring

# ---- C: door ----
for k in range(6):
    tap = m.bandnoise(0.06, 300, 2500) * np.exp(-tvec(0.06) * 90)
    m.add(tap, 8.15 + k * 0.15, 0.3, -0.6 + 0.1 * k, rev=0.05)
m.add(creak(), 9.0, 0.3, 0.2, rev=0.3)
m.add(m.pop(800), 9.5, 0.3, 0.4, rev=0.15)                   # "Вам посылка!"
for k, nm in enumerate(['C6', 'D6', 'E6', 'G6', 'A6', 'C7', 'E7']):   # magic trail
    m.add(m.bell(note(nm), 0.9), 10.15 + k * 0.12, 0.11, 0.6 - 0.18 * k, rev=0.5)
m.add(m.fwump(), 11.1, 0.5, -0.5, rev=0.1)
for k in range(2):
    m.add(m.pop(500 + 120 * k), 11.2 + k * 0.44, 0.3, -0.5, rev=0.15)  # happy hops
m.add(m.thump(0.4), 12.35, 0.4, 0.2, rev=0.2)                # door closes

# ---- D: unboxing ----
m.add(m.whoosh(0.5, 300, 3000), 12.35, 0.22, 0, rev=0.2)
m.sparkle(12.8, ['E6', 'G6', 'C7'], 0.06, 0.12)
m.add(m.rustle(0.45), 13.3, 0.45, 0, rev=0.2)
m.add(m.pop(520), 13.9, 0.4, 0, rev=0.15)
m.add(m.whoosh(0.6, 500, 5000), 13.9, 0.3, 0.4, rev=0.2)
m.sparkle(14.1, ['C6', 'E6', 'G6', 'C7', 'E7'], 0.04, 0.14)
for i, nm in enumerate(['C5', 'E5', 'G5', 'A5', 'C6']):
    at = 14.4 + i * 0.25
    m.add(m.pop(450 + 60 * i), at, 0.28, -0.6 + 0.3 * i, rev=0.15)
    m.add(m.bell(note(nm), 1.4), at + 0.8, 0.16, -0.6 + 0.3 * i, rev=0.4)
m.add(m.whoosh(0.6, 400, 4000), 16.4, 0.25, 0, rev=0.2)

# ---- E: the card ----
m.add(m.rustle(0.4), 17.1, 0.4, 0, rev=0.2)
m.add(m.bell(note('E6'), 0.8), 17.6, 0.1, -0.5, rev=0.4)
m.add(m.bell(note('A6'), 0.8), 18.5, 0.1, -0.2, rev=0.4)
m.add(pen(1.75), 17.8, 0.13, 0.3, rev=0.05)                   # writing
m.sparkle(19.6, ['G6', 'C7', 'E7'], 0.15, 0.12, 0.2, 0.5)     # heart drawn

# ---- F: scarf + hug ----
m.add(m.whoosh(0.5, 300, 3000), 20.85, 0.2, 0, rev=0.2)
m.add(m.whoosh(0.9, 400, 5000), 21.5, 0.35, 0.6, rev=0.2)
m.add(m.fwump(), 22.35, 0.55, 0, rev=0.1)
m.sparkle(22.4, ['C5', 'E5', 'G5', 'C6', 'E6', 'G6', 'C7'], 0.05, 0.2)
for nm in ['C4', 'E4', 'G4', 'C5']:
    m.add(m.bell(note(nm), 2.5), 22.45, 0.12, 0, rev=0.6)
for k in range(10):
    m.add(m.bell(note(['G6', 'C7', 'E6', 'A6', 'D7', 'G6', 'C7', 'E7', 'A6', 'G6'][k]), 0.8), 22.5 + k * 0.15, 0.05, -0.8 + 0.18 * k, rev=0.5)

# ---- G: outro ----
m.add(m.whoosh(0.5, 300, 3000), 25.05, 0.25, 0, rev=0.3)
m.sparkle(25.2, ['C5', 'E5', 'G5', 'C6', 'E6', 'G6', 'C7'], 0.06, 0.15)
for nm in ['C4', 'E4', 'G4', 'C5']:
    m.add(m.bell(note(nm), 3.0), 25.4, 0.12, 0, rev=0.6)
m.add(m.pop(700), 26.3, 0.35, 0, rev=0.2)
m.add(m.pop(650), 27.1, 0.4, 0, rev=0.2)

m.write(sys.argv[1] if len(sys.argv) > 1 else 'sound.wav')
