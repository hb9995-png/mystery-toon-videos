"""법블레스유 내레이션 이야기형 릴스 (2026-12-14~18 노출 실험)
python3 story.py episodes/epNN.json <wav폴더> out.mp4
episode.json: {"ep":68, "seed":748, "tag":"전세", "hook":"0초 질문(15자 안팎)",
  "cuts":[{"type":"chat"|"pic", "sub":"내레이션 문장(자막)", ...cards.story_scene 인자}, ...]}
- <wav폴더>/NN.wav (컷 번호 순 내레이션). 없으면 무음으로 dur(기본 3.5초).
- 컷 길이 = 내레이션 + 0.45초, 3~5초. 장면은 천천히 확대·이동, 음악(bgm2.py law)은 내레이션 아래로 낮춘다.
- 마지막 컷 아래에 가상 사례·법률 정보 안내를 작게 넣는다. 첫 화면엔 계정명을 넣지 않는다."""
import json, sys, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cards import story_scene, f, wrap, FB, FK, FR, NAVY, GOLD, CREAM, INK, MUTE

W, H, FPS = 1080, 1920, 30
IW, IH, IY = 1080, 1350, 210
RED = (206, 44, 52)

def text_c(d, cx, y, s, ft, col): d.text((cx - d.textlength(s, font=ft) / 2, y), s, font=ft, fill=col)

def frame_base(sp, c, k, last):
    fr = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(fr)
    if k == 0:
        ft = f(FK, 104)
        while d.textlength(sp['hook'], font=ft) > 1020: ft = f(FK, ft.size - 4)
        text_c(d, W / 2, (IY - ft.size) / 2 - 18, sp['hook'], ft, RED)
    else:
        d.text((48, 72), '법블레스유', font=f(FK, 50), fill=NAVY)
        t = '#' + sp['tag']; ft = f(FB, 38); d.text((W - 48 - d.textlength(t, font=ft), 80), t, font=ft, fill=MUTE)
    ft = f(FB, 58); lines = wrap(d, c['sub'], ft, 980)[:2]
    y = IY + IH + 48 + (0 if len(lines) == 2 else 44)
    for q, ln in enumerate(lines): text_c(d, W / 2, y + q * 86, ln, ft, INK)
    if last:
        for q, ln in enumerate(['※ 이해를 돕기 위한 가상 사례 · 일반 법률 정보이며 법률 자문이 아닙니다', '구체적인 사안은 변호사 또는 대한법률구조공단(132)에 상담하세요']):
            text_c(d, W / 2, H - 120 + q * 44, ln, f(FR, 30), MUTE)
    return fr

def main():
    sp = json.load(open(sys.argv[1], encoding='utf-8')); vdir = sys.argv[2]; out = sys.argv[3]
    tmp = f"/tmp/law_{sp['ep']}"; os.makedirs(tmp + '/cuts', exist_ok=True)
    SR = 44100; voice = []; durs = []
    for i, c in enumerate(sp['cuts']):
        p = f'{vdir}/{i:02d}.wav'
        if os.path.exists(p):
            w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32767; sr = w.getframerate()
            if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        else: a = np.zeros(int(SR * c.get('dur', 3.5)))
        d = min(5.0, max(3.0, len(a) / SR + 0.45)); durs.append(d); voice.append((a, d))
    total = sum(durs)
    v = np.zeros(int(SR * (total + .2))); t = 0
    for a, d in voice:
        i = int((t + .1) * SR); L = min(len(a), len(v) - i, int((d - .12) * SR)); v[i:i + L] += a[:L]; t += d
    subprocess.run(['python3', os.path.join(HERE, 'bgm2.py'), f'{tmp}/bgm.wav', str(total + 1), str(sp.get('seed', sp['ep'])), 'law'], check=True)
    b = wave.open(f'{tmp}/bgm.wav'); nc = b.getnchannels()
    bg = np.frombuffer(b.readframes(b.getnframes()), np.int16).reshape(-1, nc).astype(np.float64) / 32767
    if nc == 1: bg = np.repeat(bg, 2, axis=1)
    bg = bg[:len(v)]
    if len(bg) < len(v): bg = np.pad(bg, ((0, len(v) - len(bg)), (0, 0)))
    bg /= max(1e-6, np.abs(bg).max())
    has_voice = np.abs(v).max() > 0
    env = np.convolve((np.abs(v) > .02).astype(float), np.ones(int(SR * .4)) / (SR * .4), 'same') if has_voice else np.zeros(len(v))
    duck = 0.32 - 0.22 * np.clip(env * 3, 0, 1)
    mix = bg * duck[:, None] + (v[:, None] * 0.95 if has_voice else 0)
    fade = np.ones(len(v)); n2 = int(SR * 1.0); fade[-n2:] = np.linspace(1, 0, n2); mix *= fade[:, None]
    mix /= max(1.0, np.abs(mix).max() / 0.97)
    w = wave.open(f'{tmp}/mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{tmp}/mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    n_cut = len(sp['cuts'])
    for k, (c, d) in enumerate(zip(sp['cuts'], durs)):
        sc = story_scene(c).convert('RGB'); sc.save(f'{tmp}/cuts/{k:02d}.png')
        base = frame_base(sp, c, k, k == n_cut - 1); base.save(f'{tmp}/cuts/f{k:02d}.png')
        n = int(round(d * FPS)); z0, z1 = (1.0, 1.06) if k % 2 == 0 else (1.06, 1.0); dx = (-1) ** k * 0.5
        for j in range(n):
            u = j / max(1, n - 1); z = z0 + (z1 - z0) * u
            cw, ch = IW / z, IH / z; ox = (IW - cw) / 2 * (1 + dx * (u - .5)); oy = (IH - ch) / 2
            fr = base.copy(); fr.paste(sc.resize((IW, IH), Image.BILINEAR, box=(ox, oy, ox + cw, oy + ch)), (0, IY))
            if j == 0 and k < 3: fr.save(f'{tmp}/cuts/full{k:02d}.png')
            pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    json.dump({'durs': durs, 'total': total, 'voice': bool(has_voice)}, open(f'{tmp}/info.json', 'w'))
    print(out, round(total, 2), 'voice', bool(has_voice))

if __name__ == '__main__': main()
