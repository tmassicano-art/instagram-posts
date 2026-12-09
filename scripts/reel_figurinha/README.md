# Reel "Curiosidades no Direito"

Figurinha P&B do Thiago (recorte da foto real, sem redesenhar o rosto) com balões de fala que entram no tempo da voz. Formato 1080x1920, 30 fps.

## Passo a passo de um episódio

1. **Roteiro** de 15 a 25 s em 4 cenas: gancho, problema com base legal, o que fazer, CTA "Comenta CHECKLIST".
2. **Voz**: o Thiago grava o roteiro no celular (.m4a). Nunca usar voz sintética nem clonagem.
3. **Limpar o áudio** (cortar o início e o fim sem fala):
   `ffmpeg -ss INICIO -to FIM -i voz.m4a -af "highpass=f=80,afftdn=nf=-30,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 44100 -ac 1 clean.wav`
4. **Marcar as cenas**: localizar as pausas (`ffmpeg -i clean.wav -af silencedetect=noise=-38dB:d=0.25 -f null -`) e, se possível, transcrever (Whisper) para achar o início de cada frase.
5. **Configurar** `episodio-NN.json` (etiqueta, áudio, cenas com início, fim e linhas; `"destaque": true` vira a faixa preta).
6. **Conferir quadros**: `python render.py episodio-NN.json 2 8` gera `check_2.jpg` e `check_8.jpg` ao lado da saída.
7. **Renderizar**: `python render.py episodio-NN.json` e juntar a voz:
   `ffmpeg -i video.mp4 -i clean.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4`
8. **Publicar** o Reel em `AAAA-Www/NN/`, o material em `materiais/` (entrada no topo de `materiais/README.md` e `python scripts/build_materiais.py`).

Dependências: Pillow, numpy, soundfile, ffmpeg; fontes Archivo Black e Poppins Bold (caminhos no topo de `render.py`).
`sticker.py` refaz a figurinha a partir de um recorte PNG (`python sticker.py recorte.png figurinha.png`).
