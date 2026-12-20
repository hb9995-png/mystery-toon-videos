"""법블레스유 글자 전용 렌더러 (2026-12-20 사용자 결정: 그림·아이콘·프로필 그림 없음)
python3 type_cards.py episode.json out.mp4   — episode.json 의 "pages" 형식은 cards.py 와 같다.
화면은 글자, 단색·그라데이션 배경, 강조 색·밑줄·형광 박스, 글자 상자(말풍선)뿐이다.
첫 장은 0초부터 글자가 전부 보이고, 다음 장부터 한 줄씩 올라온다.
"""
import json, sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw
from cards import f, FB, FR, FK, W, H, NAVY, GOLD, CREAM, INK, MUTE, DISC, wrap
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
PEN = (255, 224, 102); L = 80; TW = W - 2 * L
_m = ImageDraw.Draw(Image.new('RGB', (8, 8)))

def grad(a, b):
    t = np.linspace(0, 1, H)[:, None, None]
    return Image.fromarray(np.repeat((np.array(a) * (1 - t) + np.array(b) * t), W, 1).astype('uint8')).convert('RGB')

def text(s, font, col, maxw=TW, center=False, pen=False, lh=1.34):
    ls = wrap(_m, s, font, maxw); h = int(font.size * lh)
    im = Image.new('RGBA', (W, h * len(ls) + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(ls):
        tw = d.textlength(l, font=font); x = (W - tw) / 2 if center else L
        if pen: d.rectangle([x - 10, i * h + font.size * .82, x + tw + 10, i * h + font.size * 1.24], fill=PEN)
        d.text((x, i * h), l, font=font, fill=col)
    return im

def box(s, font, col, fill, side='left', maxw=700):
    """글자 상자. side: left/right/full"""
    if side == 'full': maxw = TW - 80
    ls = wrap(_m, s, font, maxw); h = int(font.size * 1.36)
    bw = TW if side == 'full' else max(_m.textlength(l, font=font) for l in ls) + 80
    im = Image.new('RGBA', (W, h * len(ls) + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = W - L - bw if side == 'right' else L
    d.rounded_rectangle([x, 0, x + bw, h * len(ls) + 52], 32, fill=fill)
    for i, l in enumerate(ls): d.text((x + 40, 20 + i * h), l, font=font, fill=col)
    return im

def build(p, first):
    """(배경, [(그림층, 아래 여백)])"""
    t = p['type']; B = []
    if t == 'chat':
        bg = grad((24, 30, 52), (44, 60, 98)); s = 104
        while _m.textlength(p['head'], font=f(FK, s)) > TW: s -= 2
        B.append((text(p['head'], f(FK, s), PEN, center=True), 70))
        if p.get('note'): B.append((text(p['note'], f(FB, 48), (200, 210, 230), center=True), 60))
        prev = None
        for m in p['msgs']:
            me = m['from'] == 'me'
            if not me and prev != 'them': B.append((text(p['who'], f(FB, 44), (200, 210, 230)), 4))
            B.append((box(m['text'], f(FB, 66), INK, (255, 236, 130) if me else (255, 255, 255), 'right' if me else 'left', 720), 44)); prev = m['from']
    elif t == 'question':
        bg = grad(NAVY, (50, 34, 78))
        B.append((text(p['q'], f(FK, 122), PEN, center=True), 80))
        for k in 'ab': B.append((box(p[k], f(FB, 56), CREAM, (62, 74, 116), 'full'), 30))
        B.append((text(p['hint'], f(FB, 54), (255, 255, 255), center=True), 0))
    else:
        bg = grad(CREAM, (240, 230, 206))
        lab = {'verdict': '판결', 'todo': '할 일', 'cta': '정리'}[t]
        B.append((box(lab, f(FK, 50), PEN, NAVY), 40))
        B.append((text(p['title'], f(FK, 84), INK, pen=True), 50))
        num = t == 'todo'
        for i, s in enumerate(p.get('body') or p.get('items') or p['lines']):
            B.append((text((f'{i+1}. ' if num else '') + s, f(FB, 58), INK), 34))
        if p.get('law'): B.append((box('근거: ' + p['law'], f(FB, 42), (90, 80, 60), (228, 218, 192), 'full'), 0))
        if t == 'cta':
            B.append((text('당신이라면? 댓글로 알려 주세요', f(FB, 54), (190, 60, 50)), 50))
            B.append((text('※ 이해를 돕기 위한 가상 사례입니다.\n' + DISC, f(FR, 36), MUTE), 0))
    return bg, B

def main(epf, out):
    ep = json.load(open(epf, encoding='utf-8')); tmp = f"/tmp/law_{ep['ep']}"; os.makedirs(tmp, exist_ok=True)
    P = ep['pages']; T = sum(p['dur'] for p in P)
    subprocess.run([sys.executable, f'{HERE}/bgm2.py', f'{tmp}/bgm.wav', str(T + 1), str(ep['seed']), 'law'], check=True)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', f'{tmp}/bgm.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
        '-af', f'afade=t=out:st={T-1.5:.2f}:d=1.5', '-t', f'{T:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for k, p in enumerate(P):
        bg, B = build(p, k == 0); hh = sum(b.height + g for b, g in B)
        assert hh < 1400, f'장 {k}: 글이 너무 길다 {hh}'
        y = 200 + (1400 - hh) // 2; pos = []
        for b, g in B: pos.append(y); y += b.height + g
        gap = min(.22, .9 / len(B)); n = round(p['dur'] * FPS)
        for i in range(n):
            t = i / FPS; im = bg.copy()
            for j, (b, _) in enumerate(B):
                e = 1 if k == 0 else min(1, max(0, (t - j * gap) / .25)); e = 1 - (1 - e) ** 3
                if e <= 0: continue
                lay = b; x0 = 0; y0 = pos[j] + int((1 - e) * 60)
                if j == 0 and p['type'] in ('chat', 'question'):   # 큰 글씨 천천히 확대
                    z = 1 + .035 * t / p['dur']; lay = b.resize((int(W * z), int(b.height * z)), Image.BICUBIC)
                    x0 = -(lay.width - W) // 2; y0 -= (lay.height - b.height) // 2
                a = lay.getchannel('A')
                if e < 1: a = a.point(lambda v: int(v * e))
                im.paste(lay.convert('RGB'), (x0, y0), a)
            if i == 0 and k == 0: im.save(f'{tmp}/first.png')
            ff.stdin.write(im.tobytes())
        im.save(f'{tmp}/{k:02d}.png')
    ff.stdin.close(); assert ff.wait() == 0
    print(out, round(T, 2), 's')

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
