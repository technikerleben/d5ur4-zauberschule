import json, wave, sys
sys.path.insert(0, '.')
from skript import SZENEN
from piper import PiperVoice
from piper.config import SynthesisConfig
v = PiperVoice.load('voice/thorsten.onnx')
cfg = SynthesisConfig(length_scale=1.08)  # etwas langsamer für Klasse 5
import os; os.makedirs('audio', exist_ok=True)
info = {}
for name, saetze in SZENEN:
    info[name] = []
    for i, s in enumerate(saetze):
        sp, ut = (s, s) if isinstance(s, str) else s
        fn = f'audio/{name}_{i:02d}.wav'
        with wave.open(fn, 'wb') as w:
            v.synthesize_wav(sp, w, syn_config=cfg)
        with wave.open(fn) as w:
            d = w.getnframes() / w.getframerate(); sr = w.getframerate()
        info[name].append({'datei': fn, 'dauer': round(d, 3), 'text': ut})
json.dump(info, open('audio/info.json', 'w'), ensure_ascii=False, indent=1)
print(sr, {k: round(sum(x['dauer'] for x in v_), 1) for k, v_ in info.items()}, round(sum(x['dauer'] for v_ in info.values() for x in v_), 1))
