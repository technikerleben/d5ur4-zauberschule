import json, wave, numpy as np
info = json.load(open('audio/info.json'))
SR = 22050
LEAD, GAP, TAIL = 0.9, 0.5, 1.3
tl = {}
for name, saetze in info.items():
    parts, cues, t = [np.zeros(int(LEAD*SR), np.int16)], [], LEAD
    for i, s in enumerate(saetze):
        with wave.open(s['datei']) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16)
        cues.append({'start': round(t, 3), 'ende': round(t + s['dauer'], 3), 'text': s['text']})
        parts.append(a); t += s['dauer']
        g = GAP + (0.25 if s['text'].rstrip().endswith((':', '.')) and i < len(saetze)-1 else 0)
        if i < len(saetze) - 1:
            parts.append(np.zeros(int(g*SR), np.int16)); t += g
    parts.append(np.zeros(int(TAIL*SR), np.int16)); t += TAIL
    a = np.concatenate(parts)
    dur = round(len(a) / SR, 3)
    with wave.open(f'audio/szene_{name}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
    tl[name] = {'dauer': dur, 'cues': cues}
json.dump(tl, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print({k: v['dauer'] for k, v in tl.items()}, round(sum(v['dauer'] for v in tl.values()), 1))
