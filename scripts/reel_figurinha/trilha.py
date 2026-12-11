"""Trilha instrumental original da série (pizzicato, marimba, baixo e shaker), sem direitos de terceiros.
Uso: python trilha.py musica.wav DURACAO_EM_SEGUNDOS"""
import sys
import numpy as np, soundfile as sf

SR = 44100
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 38.0
BPM = 112
beat = 60 / BPM
e8 = beat / 2
rng = np.random.default_rng(7)
N = int(SR * (DUR + 2))
L = np.zeros(N); R = np.zeros(N)

def midi(m): return 440 * 2 ** ((m - 69) / 12)

def pluck(f, dur, bright=0.5):
    # Karplus-Strong (pizzicato)
    n = int(SR * dur); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.994 - 0.01 * (1 - bright))
    return out * np.exp(-np.linspace(0, 6, n))

def marimba(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2*np.pi*f*t) * np.exp(-t*7) + 0.35*np.sin(2*np.pi*f*4*t) * np.exp(-t*22) + 0.15*np.sin(2*np.pi*f*10*t)*np.exp(-t*40)
    return s * np.minimum(1, t / 0.002)

def bass(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2*np.pi*f*t) + 0.25*np.sin(2*np.pi*2*f*t)
    return s * np.exp(-t*3.2) * np.minimum(1, t/0.005)

def shaker(dur):
    n = int(SR*dur); s = rng.normal(0, 1, n)
    s = np.diff(s, prepend=0)  # agudo
    return s * np.exp(-np.linspace(0, 9, n))

def put(sig, t, g=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[: j - i] * g
    L[i:j] += s * (1 - pan) / 2 + s / 2
    R[i:j] += s * (1 + pan) / 2 + s / 2

# progressão em Fá maior: F  Dm  Bb  C  (2 tempos cada? usamos 1 compasso cada)
chords = [(53, [65, 69, 72, 77]), (50, [62, 65, 69, 74]), (46, [62, 65, 70, 74]), (48, [64, 67, 72, 76])]
# arpejo saltitante de colcheias (padrão 'curioso')
arp_pat = [0, 2, 1, 3, 2, 1, 3, 2]
melody = [  # notas da marimba por compasso (tempo, midi) — frase brincalhona
    [(0, 77), (1.5, 79), (2, 81), (3, 77)],
    [(0, 74), (1, 77), (2.5, 76), (3, 74)],
    [(0, 74), (1.5, 77), (2, 79), (3, 82)],
    [(0, 81), (1, 79), (2, 76), (3.5, 72)],
]
bar = 4 * beat
nbars = int(DUR / bar) + 2
for b in range(nbars):
    t0 = b * bar
    root, notes = chords[b % 4]
    # baixo: tempos 1 e 3, staccato
    put(bass(midi(root - 12 + 12), beat*0.9), t0, 0.32)
    put(bass(midi(root + 7 - 12 + 12), beat*0.9), t0 + 2*beat, 0.26)
    # pizzicato arpejado
    for k, idx in enumerate(arp_pat):
        put(pluck(midi(notes[idx]), 0.35, 0.6), t0 + k*e8 + rng.uniform(0, 0.006), 0.16 if k % 2 else 0.21, pan=0.35)
    # marimba: entra a partir do compasso 2, frase alternada (deixa espaço para a voz)
    if b >= 1 and b % 2 == 1:
        for tb, m in melody[(b // 2) % 4]:
            put(marimba(midi(m), 0.6), t0 + tb*beat, 0.13, pan=-0.35)
    # shaker em contratempo
    for k in range(8):
        put(shaker(0.07), t0 + k*e8, 0.035 if k % 2 else 0.02)

mix = np.stack([L, R], 1)[: int(SR * DUR)]
# fade in/out
fi, fo = int(SR*1.0), int(SR*2.5)
env = np.ones(len(mix)); env[:fi] = np.linspace(0, 1, fi); env[-fo:] = np.linspace(1, 0, fo)
mix *= env[:, None]
mix /= np.abs(mix).max() * 1.12
sf.write(sys.argv[1], mix.astype(np.float32), SR)
print('ok', len(mix)/SR)
