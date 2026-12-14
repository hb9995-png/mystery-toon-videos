"""2026-12-14 노출 실험(w1214): 내레이션 음성 + 자막 + 느린 줌 릴스.
python3 voice_reel.py episodes/epNN.py 그림폴더 out.mp4 seed
에피소드 파일에 HOOK(첫 화면 질문)과 NARR=[(문장, 감정), ...] 가 컷 수만큼 있어야 한다.
음성: voice/tts2.py(Supertonic 3, /home/claude/voice_model) + voice/prosody.py. 모델이 없으면 YEBI_NOVOICE=1 로 목소리 없이 만든다."""
import sys, os, subprocess, glob, tempfile, importlib.util, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/voice')
ep_path, src, out, seed = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
spec = importlib.util.spec_from_file_location('ep', ep_path); ep = importlib.util.module_from_spec(spec)
sys.argv = [ep_path, '/nonexistent']; spec.loader.exec_module(ep)
imgs = sorted(glob.glob(f'{src}/[0-9][0-9].jpg')); assert len(imgs) == len(ep.NARR), (len(imgs), len(ep.NARR))
tmp = tempfile.mkdtemp(prefix='yebi_vr_'); SR = 44100
NOVOICE = os.environ.get('YEBI_NOVOICE') == '1'
SID = int(os.environ.get('YEBI_SID', '1'))
clips = []
for i, (txt, tone) in enumerate(ep.NARR):
    if NOVOICE:
        w = np.zeros(int(SR * min(4.4, max(2.6, len(txt) * .13))))
    else:
        import tts2, prosody
        sp = 1.08; w = tts2.synth(txt, SID, speed=sp, seed=i + 1)
        if len(w) / SR > 4.4:
            sp = min(1.3, sp * len(w) / SR / 4.3); w = tts2.synth(txt, SID, speed=sp, seed=i + 1)
        w = prosody.apply(w, txt, tone)
    clips.append(w)
lead = [.05] + [.2] * (len(clips) - 1)
durs = [round(min(5.0, max(3.0, lead[i] + len(c) / SR + .4)), 2) for i, c in enumerate(clips)]
total = sum(durs)
# 음성 트랙
voice = np.zeros(int(SR * (total + 1))); t = 0
for i, c in enumerate(clips):
    a = int((t + lead[i]) * SR); voice[a:a + len(c)] += c / (np.abs(c).max() + 1e-6) * .9; t += durs[i]
subprocess.run(['python3', f'{HERE}/bgm.py', f'{tmp}/bgm.wav', str(total + 1), seed], check=True)
_, b = wavfile.read(f'{tmp}/bgm.wav'); b = b.astype(np.float64); b = b.mean(1) if b.ndim > 1 else b; b /= np.abs(b).max() + 1e-6
L = len(voice); b = np.pad(b, (0, max(0, L - len(b))))[:L]
mix = voice + b * (.13 if not NOVOICE else .45); mix = mix / (np.abs(mix).max() + 1e-6) * .92
wavfile.write(f'{tmp}/mix.wav', SR, (mix * 32767).astype(np.int16))
# 화면: 위 여백 훅(첫 컷만), 가운데 그림(줌), 아래 여백 자막 2줄 이하
FJ = f'{HERE}/fonts/Jua.ttf'; INK = (58, 46, 46)
def wrap(s, n=16):
    words = s.split(' '); lines = ['']
    for w_ in words:
        if len(lines[-1]) + len(w_) + 1 > n and lines[-1]: lines.append(w_)
        else: lines[-1] = (lines[-1] + ' ' + w_).strip()
    assert len(lines) <= 2, (s, lines); return lines
def centered(d, y, lines, f, fill):
    for k, l in enumerate(lines):
        bw = d.textlength(l, font=f); d.text(((1080 - bw) / 2, y + k * f.size * 1.25), l, font=f, fill=fill)
for i, p in enumerate(imgs):
    im = Image.open(p).convert('RGB'); bgc = im.getpixel((540, 5))
    bg = Image.new('RGB', (1080, 1920), bgc); d = ImageDraw.Draw(bg)
    if i == 0:
        f = ImageFont.truetype(FJ, 92); centered(d, 105, [ep.HOOK], f, (224, 108, 122))
    lines = wrap(ep.NARR[i][0]); f = ImageFont.truetype(FJ, 60)
    h = len(lines) * 75 + 50; y0 = 1650 + (230 - h) // 2
    d.rounded_rectangle((50, y0, 1030, y0 + h), 40, fill=(255, 255, 255), outline=INK, width=5)
    centered(d, y0 + 22, lines, f, INK)
    bg.save(f'{tmp}/bg{i:02d}.png'); im.save(f'{tmp}/pic{i:02d}.png')
    N = int(round(durs[i] * 30)); z = '1.0+0.07*on/{0}'.format(N) if i % 2 == 0 else '1.07-0.07*on/{0}'.format(N)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', f'{tmp}/pic{i:02d}.png', '-i', f'{tmp}/bg{i:02d}.png',
        '-filter_complex', f"[0]scale=2160:2700,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1080x1350:fps=30[p];[1][p]overlay=0:285,format=yuv420p",
        '-frames:v', str(N), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', '30', f'{tmp}/c{i:02d}.mp4'], check=True)
open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{tmp}/c{i:02d}.mp4'\n" for i in range(len(imgs))))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-i', f'{tmp}/mix.wav',
    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-af', f'afade=t=out:st={total-0.8:.2f}:d=0.8', '-t', str(total), '-movflags', '+faststart', out], check=True)
print(json.dumps({'out': out, 'total': round(total, 2), 'durs': durs, 'voice': not NOVOICE}))
