import json, sys, numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 44100
DUR = 44.0
N = int(SR * DUR)
rng = np.random.default_rng(5)
BPM = 72
BEAT = 60 / BPM
BAR = 4 * BEAT

def mtof(m): return 440 * 2 ** ((m - 69) / 12)

def ep_note(freq, dur, vel=1.0):
    """warm electric-piano-ish tone"""
    n = int(SR * dur); t = np.arange(n) / SR
    out = np.zeros(n)
    for h, amp, tau in ((1, 1.0, 1.6), (2, 0.28, 0.7), (3, 0.08, 0.35), (4, 0.035, 0.2)):
        for det in (-0.0012, 0.0012):
            out += amp * np.exp(-t / tau) * np.sin(2 * np.pi * freq * h * (1 + det) * t + rng.uniform(0, 6))
    att = np.minimum(1, t / 0.012)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.3 * t)
    rel = np.minimum(1, (dur - t) / 0.25)
    return out * att * trem * rel * vel * 0.5

def bell(freq, dur, vel):
    n = int(SR * dur); t = np.arange(n) / SR
    out = np.sin(2 * np.pi * freq * t) * np.exp(-t / 1.1) + 0.22 * np.sin(2 * np.pi * freq * 3 * t) * np.exp(-t / 0.4) \
        + 0.08 * np.sin(2 * np.pi * freq * 4.01 * t) * np.exp(-t / 0.25)
    return out * np.minimum(1, t / 0.006) * np.minimum(1, (dur - t) / 0.2) * vel

def add(buf, x, t0):
    i = int(t0 * SR)
    if i >= len(buf): return
    x = x[:len(buf) - i]; buf[i:i + len(x)] += x

keys = np.zeros(N); bass = np.zeros(N); mel = np.zeros(N); drums = np.zeros(N)
# Fmaj9  Em7  Dm9  Cmaj7(add9)
CH = [(41, [57, 60, 64, 67]), (40, [55, 59, 62, 67]), (38, [53, 57, 60, 64]), (36, [52, 55, 59, 62])]
MEL = [[(0.5, 76, 1.0), (2.0, 74, 0.8), (3.0, 72, 0.6)],
       [(1.0, 71, 0.9), (2.5, 74, 0.7)],
       [(0.5, 72, 0.9), (1.5, 69, 0.7), (3.0, 67, 0.7)],
       [(1.0, 71, 0.8), (2.0, 74, 0.6), (3.5, 79, 0.5)]]
nbars = int(DUR / BAR) + 1
for b in range(nbars):
    t0 = 0.4 + b * BAR
    root, notes = CH[b % 4]
    for k, m in enumerate(notes):
        add(keys, ep_note(mtof(m), BAR * 0.95, 0.55), t0 + k * 0.03)
    for k, m in enumerate(notes[1:]):
        add(keys, ep_note(mtof(m), BEAT * 1.4, 0.25), t0 + 2.5 * BEAT + k * 0.02)
    if b >= 1:
        for bt, dur in ((0, 1.8), (2.5, 1.3)):
            n = int(SR * dur * BEAT); t = np.arange(n) / SR
            f = mtof(root + 12)
            x = (np.sin(2 * np.pi * f * t) + 0.15 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 1.2) * np.minimum(1, t / 0.02) * np.minimum(1, (n / SR - t) / 0.1)
            add(bass, x * 0.55, t0 + bt * BEAT)
    if 2 <= b < nbars - 1:
        for bt, m, v in MEL[b % 4]:
            add(mel, bell(mtof(m), 2.0, 0.28 * v), t0 + bt * BEAT)
    if b >= 2 and b < nbars - 1:
        for bt in range(4):
            tb = t0 + bt * BEAT
            if bt in (0, 2) or (bt == 3 and b % 2):
                n = int(SR * 0.35); t = np.arange(n) / SR
                f = 48 + 55 * np.exp(-t / 0.03)
                k = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16)
                add(drums, k * (0.7 if bt != 3 else 0.35), tb + (0.5 * BEAT if bt == 3 else 0))
            if bt in (1, 3):
                n = int(SR * 0.2); t = np.arange(n) / SR
                s = rng.normal(0, 1, n); s = signal.sosfilt(signal.butter(2, [900, 4500], 'bandpass', fs=SR, output='sos'), s)
                add(drums, s * np.exp(-t / 0.06) * 0.35, tb + 0.01)
            for half in (0, 1):
                n = int(SR * 0.05); t = np.arange(n) / SR
                h = signal.sosfilt(signal.butter(2, 7000, 'highpass', fs=SR, output='sos'), rng.normal(0, 1, n))
                add(drums, h * np.exp(-t / 0.015) * (0.10 if half == 0 else 0.06), tb + half * BEAT * 0.58)

# reverb via noise impulse response
def reverb(x, secs=2.2, wet=0.3):
    n = int(SR * secs); t = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-t / (secs / 5))
    ir = signal.sosfilt(signal.butter(1, 3500, 'lowpass', fs=SR, output='sos'), ir)
    ir /= np.sqrt((ir ** 2).sum())
    y = signal.fftconvolve(x, ir)[:len(x)]
    return x * (1 - wet) + y * wet * 2.5

music = reverb(keys, wet=0.35) + reverb(mel, 3.0, 0.45) + bass + reverb(drums, 1.2, 0.15) * 0.8
music = signal.sosfilt(signal.butter(2, 4200, 'lowpass', fs=SR, output='sos'), music)
# gentle wow
music *= 1.0

# fireplace: low rumble + crackles
rumble = signal.sosfilt(signal.butter(2, 180, 'lowpass', fs=SR, output='sos'), rng.normal(0, 1, N))
rumble *= 0.5 + 0.5 * signal.sosfilt(signal.butter(1, 0.7, 'lowpass', fs=SR, output='sos'), np.abs(rng.normal(0, 1, N))) * 3
crack = np.zeros(N)
t = 0.0
while t < DUR:
    t += rng.exponential(0.16)
    n = int(SR * rng.uniform(0.004, 0.03)); tt = np.arange(n) / SR
    pop = rng.normal(0, 1, n) * np.exp(-tt / rng.uniform(0.002, 0.01)) * rng.uniform(0.05, 1) ** 2
    add(crack, pop, t)
crack = signal.sosfilt(signal.butter(2, [600, 6000], 'bandpass', fs=SR, output='sos'), crack)

# marker on paper, built stroke by stroke from strokes.json (written by render.py)
strokes = json.load(open('strokes.json'))
scrL = np.zeros(N); scrR = np.zeros(N)
bp_cache = {}
def bp(lo, hi, order=2):
    key = (lo, hi, order)
    if key not in bp_cache: bp_cache[key] = signal.butter(order, [lo, hi], 'bandpass', fs=SR, output='sos')
    return bp_cache[key]
hp_scratch = signal.butter(2, [3500, 9000], 'bandpass', fs=SR, output='sos')
lp_grain = signal.butter(1, 180, 'lowpass', fs=SR, output='sos')
lp_body = signal.butter(2, 900, 'lowpass', fs=SR, output='sos')
for st in strokes:
    d = st['t1'] - st['t0']
    if d <= 0.004: continue
    n = int((d + 0.06) * SR); tt = np.arange(n) / SR
    speed = st['len'] / d                          # px per second
    loud = min(1.0, (speed / 2500) ** 0.6) * (0.75 + st['w'] / 120) * min(1.0, st['len'] / 90) ** 0.7
    # envelope: soft start, slight slow-down into the turn, short tail
    u = np.clip(tt / d, 0, 1)
    env = np.minimum(1, tt / 0.008) * (0.12 + 0.88 * np.sin(np.pi * u) ** 0.7) * np.where(tt < d, 1, np.exp(-(tt - d) / 0.01))
    # felt tip friction: mid band "shh", centre varies per stroke
    fc = rng.uniform(900, 1900) * (1.15 - st['w'] / 120)
    body = signal.sosfilt(bp(fc * 0.55, fc * 1.7), rng.normal(0, 1, n))
    # paper tooth: fine high scratch, amplitude-grained
    scratch = signal.sosfilt(hp_scratch, rng.normal(0, 1, n)) * 0.28
    grain = np.clip(1 + 1.4 * signal.sosfilt(lp_grain, rng.normal(0, 1, n)) * 6, 0.25, 2.2)
    # soft low "drag" of the hand/paper
    drag = signal.sosfilt(lp_body, rng.normal(0, 1, n)) * 0.35
    x = (body + scratch * grain + drag) * env * loud
    # occasional little squeak of the felt tip
    if rng.random() < 0.07 and d > 0.05:
        f0 = rng.uniform(2400, 3600)
        sq = signal.sosfilt(bp(f0 * 0.97, f0 * 1.03, 2), rng.normal(0, 1, n)) * 6
        x += sq * env * loud * 0.18 * np.sin(np.pi * u)
    # tip touching down at the start of a pass
    if st['first']:
        m = int(0.03 * SR); tm = np.arange(m) / SR
        tap = (np.sin(2 * np.pi * 140 * tm) * 0.8 + signal.sosfilt(lp_body, rng.normal(0, 1, m)) * 0.6) * np.exp(-tm / 0.008)
        x[:m] += tap * 0.9
    pan = 0.5 + (st['x'] - 0.5) * 0.6
    i0 = int(st['t0'] * SR)
    if i0 >= N: continue
    seg = x[:N - i0]
    scrL[i0:i0 + len(seg)] += seg * np.sqrt(1 - pan)
    scrR[i0:i0 + len(seg)] += seg * np.sqrt(pan)
scribble = (scrL + scrR) / 2

def norm(x): return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
NO_MUSIC = '--no-music' in sys.argv
PEN = 0.07 if NO_MUSIC else 0.10        # pen level relative to the music
sn = np.sqrt(np.mean(scribble ** 2)) + 1e-9
bed = (0 if NO_MUSIC else 1.0) * norm(music) + norm(rumble) * 0.10 + norm(crack) * 0.08
bed_r = np.concatenate([np.zeros(int(SR * 0.008)), bed[:-int(SR * 0.008)]]) * 0.5 + bed * 0.5
L = bed + scrL / sn * PEN * 1.4
R = bed_r + scrR / sn * PEN * 1.4
tt = np.arange(N) / SR
fade = np.minimum(1, tt / 1.5) * np.minimum(1, (DUR - tt) / 4.0)
st = np.stack([L * fade, R * fade], 1)
st = np.tanh(st / (np.max(np.abs(st)) * 0.8))
st = st / np.max(np.abs(st)) * (0.25 if NO_MUSIC else 0.45)
wavfile.write('audio.wav', SR, (st * 32767).astype(np.int16))
print('rms dBFS', 20 * np.log10(np.sqrt(np.mean(st ** 2))))
