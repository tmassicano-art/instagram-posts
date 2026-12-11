"""Acelera a voz (sem mudar o tom) e encurta as pausas, frase por frase, para os balões ficarem exatos.

Uso: python voz_rapida.py clean.wav saida.wav FIM_FRASE1 FIM_FRASE2 FIM_FRASE3 [--tempo 1.12]
Os limites são os pontos de corte entre as 4 frases em clean.wav (no meio das pausas longas).
Imprime o início de cada frase no áudio novo: use esses valores (menos 0,15 s) como "inicio" das cenas.
"""
import subprocess, sys
import numpy as np, soundfile as sf

args = [a for a in sys.argv[1:] if not a.startswith('--')]
tempo = 1.12
if '--tempo' in sys.argv:
    tempo = float(sys.argv[sys.argv.index('--tempo') + 1]); args.remove(str(sys.argv[sys.argv.index('--tempo') + 1]))
src, dst = args[0], args[1]
dur = sf.info(src).duration
cuts = [0.0] + [float(x) for x in args[2:]] + [dur]
FILTRO = ('silenceremove=start_periods=1:start_threshold=-30dB:start_silence=0.08,areverse,'
          'silenceremove=start_periods=1:start_threshold=-30dB:start_silence=0.1,areverse,'
          'silenceremove=start_periods=0:stop_periods=-1:stop_duration=0.3:stop_threshold=-30dB:stop_silence=0.25,'
          f'atempo={tempo}')
partes = []
for k in range(len(cuts) - 1):
    tmp = f'{dst}.parte{k}.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(cuts[k]), '-to', str(cuts[k + 1]),
                    '-i', src, '-af', FILTRO, tmp], check=True)
    a, sr = sf.read(tmp); partes.append(a)
gap = np.zeros(int(0.35 * sr))
saida, t, inicios = [], 0.0, []
for k, a in enumerate(partes):
    if k:
        saida.append(gap); t += len(gap) / sr
    inicios.append(round(t, 2)); saida.append(a); t += len(a) / sr
sf.write(dst, np.concatenate(saida), sr)
print('inicios das frases:', inicios, '| duracao total:', round(t, 2))
