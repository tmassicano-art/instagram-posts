# Reel "Curiosidades no Direito"

Figurinha P&B do Thiago (recorte da foto real, sem redesenhar o rosto) com balões de fala que entram no tempo da voz. Formato 1080x1920, 30 fps.

## Passo a passo de um episódio

1. **Roteiro** de 15 a 25 s em 4 cenas: gancho, problema com base legal, o que fazer, CTA "Comenta CHECKLIST".
2. **Voz**: o Thiago grava o roteiro no celular (.m4a). Nunca usar voz sintética nem clonagem.
3. **Limpar o áudio** (cortar o início e o fim sem fala):
   `ffmpeg -ss INICIO -to FIM -i voz.m4a -af "highpass=f=80,afftdn=nf=-30,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 44100 -ac 1 clean.wav`
4. **Marcar as frases**: localizar as pausas (`ffmpeg -i clean.wav -af silencedetect=noise=-30dB:d=0.25 -f null -`) e, se possível, transcrever (Whisper) para achar o fim de cada frase. Anote os 3 pontos de corte entre as 4 frases (no meio das pausas longas).
5. **Voz mais rápida (padrão)**: `python voz_rapida.py clean.wav fast.wav CORTE1 CORTE2 CORTE3` acelera a fala em 12% sem mudar o tom, encurta as pausas e põe 0,35 s entre as frases. O script imprime o início de cada frase no áudio novo.
6. **Configurar** `episodio-NN.json` com `"audio": "fast.wav"` e as cenas começando 0,15 s antes de cada frase (etiqueta `CURIOSIDADES NO DIREITO  #NN`; `"destaque": true` vira a faixa preta).
7. **Conferir quadros**: `python render.py episodio-NN.json 2 8` gera `check_2.jpg` e `check_8.jpg` ao lado da saída.
8. **Renderizar** (`python render.py episodio-NN.json`) e **mixar com a trilha de fundo (padrão)**: `python trilha.py musica.wav DURACAO` gera a trilha instrumental original da série; depois
   `ffmpeg -i fast.wav -i musica.wav -filter_complex "[0:a]aformat=channel_layouts=stereo,asplit=2[v][sc];[1:a]lowpass=f=7000,highpass=f=60,volume=0.45[m];[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=450[md];[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[a]" -ar 44100 mix.wav`
   e `ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4`. A música fica baixa e abaixa sozinha quando há voz.
9. **Publicar** o Reel em `AAAA-Www/NN/`, o material em `materiais/` (entrada no topo de `materiais/README.md` e `python scripts/build_materiais.py`).

Dependências: Pillow, numpy, soundfile, ffmpeg; fontes Archivo Black e Poppins Bold (caminhos no topo de `render.py`).
`trilha.py` gera a música de fundo (composição própria, sem direitos de terceiros); `voz_rapida.py` acelera a voz.
`sticker.py` refaz a figurinha a partir de um recorte PNG (`python sticker.py recorte.png figurinha.png`).
