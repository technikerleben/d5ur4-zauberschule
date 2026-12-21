# Erklärvideo „Spannend erzählen · So läuft die Reihe“

`Spannend-erzaehlen-So-laeuft-die-Reihe.mp4` · 3:44 · 1920 × 1080 · Thorsten-Stimme (Piper) · Untertitel eingebrannt

## Neu bauen (aus diesem Ordner)

```bash
pip install piper-tts playwright numpy && python3 -m playwright install chromium
# Stimme: de_DE-thorsten-high.onnx (+ .json) von huggingface.co/rhasspy/piper-voices nach voice/thorsten.onnx
python3 tts.py        # Sätze aus skript.py sprechen (audio/)
python3 timeline.py   # Szenen-Tonspuren + timeline.json (Zeitmarken für Animation und Untertitel)
python3 render.py     # Szenen rendern (szenen/); einzelne Szene: python3 render.py arbeit
for n in einstieg ziel ablauf etappe etappen stufen arbeit schluss; do echo "file 'szenen/$n.mp4'"; done > liste.txt
ffmpeg -f concat -safe 0 -i liste.txt -c copy -movflags +faststart video.mp4
```

Text ändern: `skript.py`, dann alle drei Schritte. Nur Bild ändern: `anim.html`, dann `render.py <szene>` und zusammenfügen.
