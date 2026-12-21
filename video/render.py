from pathlib import Path
import json, base64, subprocess, os, sys, time
from playwright.sync_api import sync_playwright
tl = json.load(open('timeline.json'))
FPS = 30
os.makedirs('szenen', exist_ok=True)
nur = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto('' + (Path(__file__).resolve().parent / 'anim.html').as_uri() + ''); pg.evaluate('tl => init(tl)', tl)
    for name, d in tl.items():
        if nur and name not in nur: continue
        t0 = time.time(); n = round(d['dauer'] * FPS)
        tmp, ziel = f'szenen/{name}.tmp.mp4', f'szenen/{name}.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-i', f'audio/szene_{name}.wav', '-map', '0:v', '-map', '1:a',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                               '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', '-t', f'{n / FPS:.3f}', tmp], stdin=subprocess.PIPE)
        for i in range(0, n, 15):
            k = min(15, n - i)
            for du in pg.evaluate(f'frames("{name}", {i / FPS}, {k}, {FPS})'):
                ff.stdin.write(base64.b64decode(du.split(',', 1)[1]))
        ff.stdin.close()
        if ff.wait() == 0:
            os.replace(tmp, ziel); print(name, n, 'Bilder', round(time.time() - t0), 's', flush=True)
        else:
            print(name, 'FEHLER', flush=True)
    b.close()
