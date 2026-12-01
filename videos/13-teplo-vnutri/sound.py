"""Soundtrack for 13-teplo-vnutri (23 s), synced to index.html.
    python3 videos/13-teplo-vnutri/sound.py out.wav
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from audio_lib import Mix, tvec, note

m = Mix(23.0, seed=1313)

# ---- cold: wind + sparse minor music box ----
d = 7.5; t = tvec(d)
wind = m.bandnoise(d, 180, 1300) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t))
wind *= np.minimum(1, t / 0.4) * np.clip((7.5 - t) / 2.0, 0, 1)
m.add(wind, 0, 0.55, 0, rev=0.1)
m.add(m.pad([note('A3'), note('C4'), note('E4')], 6.0), 0, 0.07, 0, rev=0.6)
for tt, nm in [(0.4, 'A4'), (1.2, 'C5'), (2.0, 'E5'), (2.8, 'D5'), (3.6, 'C5'), (4.4, 'B4')]:
    m.add(m.musicbox(note(nm), 2.2), tt, 0.17, 0, rev=0.8)
m.sparkle(0.4, ['E6', 'A6', 'C7'], 0.12, 0.08)
m.sparkle(3.3, ['G6', 'C7', 'E7'], 0.12, 0.1)

# ---- opening ----
m.add(m.rustle(0.7), 3.8, 0.45, 0, rev=0.2)                 # bow unties
m.add(m.whoosh(0.5, 1500, 7000), 4.3, 0.25, 0.3, rev=0.2)   # ribbon slides off
for k in range(5):                                           # box wobble
    m.add(m.bandnoise(0.03, 800, 4000) * np.exp(-tvec(0.03) * 150), 4.5 + k * 0.08, 0.25, 0, rev=0.05)
m.add(m.pop(480), 4.8, 0.45, 0, rev=0.2)                     # lid pops
m.add(m.whoosh(1.0, 300, 4000), 4.85, 0.4, 0.4, rev=0.3)

# ---- warmth floods in ----
d = 2.6; t = tvec(d)
swell = m.pad([note('C3'), note('G3'), note('C4'), note('E4')], d) * (t / d) ** 1.5
m.add(swell, 5.4, 0.35, 0, rev=0.6)
m.sparkle(5.8, ['C5', 'E5', 'G5', 'C6', 'E6', 'G6', 'C7', 'E7'], 0.06, 0.2)
for nm in ['C4', 'E4', 'G4', 'C5']:
    m.add(m.bell(note(nm), 3.0), 6.0, 0.12, 0, rev=0.6)
m.music_loop(6.0, 6)                                         # 6 .. 18 + ring

# ---- items rise ----
for i, nm in enumerate(['C5', 'E5', 'G5', 'A5', 'C6']):
    s0 = 6.8 + i * 1.1
    m.add(m.pop(430 + 60 * i), s0, 0.3, -0.5 + 0.25 * i, rev=0.15)
    m.add(m.whoosh(0.7, 700, 5000), s0, 0.14, -0.4 + 0.2 * i, rev=0.2)
    m.add(m.bell(note(nm), 1.5), s0 + 0.95, 0.2, -0.5 + 0.25 * i, rev=0.5)

# ---- orbit, title, push to the card ----
m.add(m.whoosh(3.0, 200, 2500), 12.3, 0.18, -0.3, rev=0.3)
m.sparkle(12.6, ['G6', 'C7', 'E7'], 0.08, 0.12)
m.add(m.whoosh(1.4, 300, 3500), 15.6, 0.25, 0, rev=0.3)
m.sparkle(16.0, ['E6', 'G6', 'C7', 'E7'], 0.1, 0.14)

# ---- outro ----
m.add(m.whoosh(0.5, 300, 3000), 18.25, 0.25, 0, rev=0.3)
m.sparkle(18.4, ['C5', 'E5', 'G5', 'C6', 'E6', 'G6', 'C7'], 0.06, 0.15)
for nm in ['C4', 'E4', 'G4', 'C5']:
    m.add(m.bell(note(nm), 3.0), 18.6, 0.12, 0, rev=0.6)
m.add(m.pop(700), 19.5, 0.35, 0, rev=0.2)
m.add(m.pop(650), 20.3, 0.4, 0, rev=0.2)

m.write(sys.argv[1] if len(sys.argv) > 1 else 'sound.wav')
