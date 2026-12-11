"""Gera as legendas (texto falado) do episódio e grava em "legendas" no episodio-NN.json.

Uso: python legendas.py episodio-NN.json
Cada cena precisa do campo "fala" com a frase exata que o Thiago disse (de preferência conferida na transcrição).
A frase é dividida em blocos curtos (até ~24 caracteres, quebrando em vírgulas) e os blocos são distribuídos
pelos trechos com voz dentro da cena, proporcionalmente ao número de letras.
"""
import json, re, sys
import numpy as np, soundfile as sf

p = sys.argv[1]
cfg = json.load(open(p, encoding='utf-8'))
a, sr = sf.read(cfg['audio'], dtype='float32')
if a.ndim > 1: a = a.mean(1)
hop = int(sr * 0.01)
rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
db = 20 * np.log10(rms + 1e-9)
voz = db > max(-40, db.max() - 32)

FUNC = {'a', 'o', 'e', 'é', 'de', 'do', 'da', 'no', 'na', 'em', 'um', 'uma', 'que', 'para', 'os', 'as', 'eu', 'te', 'se', 'por', 'com'}

def blocos(frase, maxc=24):
    out, cur = [], ''
    for w in frase.split():
        cand = (cur + ' ' + w).strip()
        if cur and len(cand) > maxc:
            out.append(cur); cur = w
        else:
            cur = cand
        if cur.endswith((',', '.', '?', '!', ':')) and len(cur) >= 12:
            out.append(cur); cur = ''
    if cur: out.append(cur)
    # não termina bloco em palavra de ligação: ela passa para o bloco seguinte
    for i in range(len(out) - 1):
        ws = out[i].split()
        while len(ws) > 1 and ws[-1].lower() in FUNC:
            out[i + 1] = ws.pop() + ' ' + out[i + 1]
        out[i] = ' '.join(ws)
    # bloco final muito curto junta com o anterior
    if len(out) > 1 and len(out[-1]) < 10 and len(out[-2]) + len(out[-1]) <= 36:
        ultimo = out.pop(); out[-1] += ' ' + ultimo
    return out

leg = []
for c in cfg['cenas']:
    if not c.get('fala'): continue
    i0, i1 = int(c['inicio'] / 0.01), min(len(voz), int(c['fim'] / 0.01))
    idx = np.where(voz[i0:i1])[0] + i0          # centésimos de segundo com voz
    if len(idx) == 0: continue
    bl = blocos(c['fala'])
    peso = np.array([len(re.sub(r'\W', '', b)) for b in bl], float); cum = np.concatenate([[0], np.cumsum(peso) / peso.sum()])
    n = len(idx)
    for k, b in enumerate(bl):
        s = idx[min(n - 1, int(cum[k] * n))] * 0.01
        e = idx[min(n - 1, max(0, int(cum[k + 1] * n) - 1))] * 0.01 + 0.12
        leg.append({'inicio': round(s - 0.05, 2), 'fim': round(e, 2), 'texto': b.rstrip(',.')})
# sem buracos curtos entre blocos da mesma frase
for x, y in zip(leg, leg[1:]):
    if y['inicio'] - x['fim'] < 0.45: x['fim'] = y['inicio']
cfg['legendas'] = leg
json.dump(cfg, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
for x in leg: print(f"{x['inicio']:6.2f} {x['fim']:6.2f}  {x['texto']}")
