"""동네성적표 이야기형 릴스(2026-12-14 노출 실험): python3 story.py episodes/epNN.json build/vNN out.mp4
에피소드 json 의 cuts[] 를 장면으로 그리고, 내레이션 wav(줄 번호 순)와 배경음악을 합쳐 1080x1920 영상으로 만든다."""
import json, sys, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carousel import map_img, rounded, shadow_card, fit
from render import F, FB, FBo, FM, PAPER, INK, RED, MUTED, LINE, stamp, text_c

W, H, FPS = 1080, 1920, 30
IW, IH, IY = 1080, 1350, 210          # 장면 그림 영역
NAVY = (31, 42, 68); BLUE = (52, 104, 196)

def chip(d, x, y, s, size=34, fill=INK, col=PAPER):
    f = F(FBo, size); tw = d.textlength(s, font=f)
    d.rounded_rectangle((x, y, x + tw + 44, y + size + 30), (size + 30) // 2, fill=fill)
    d.text((x + 22, y + 9), s, font=f, fill=col)

def scene_map(sp, c):
    m = {'ep': sp['ep'], 'adm_nm': c['adm_nm'], 'mapkey': c['key'], 'pins': c.get('pins', [])}
    im = map_img(m, IW, IH, focus=c.get('focus', False)).convert('RGBA'); d = ImageDraw.Draw(im)
    if c.get('label'): chip(d, 40, 40, c['label'], 40)
    if c.get('note'): chip(d, 40, 120, c['note'], 36, RED)
    if c.get('stamp'): im.alpha_composite(stamp(c['stamp'], 300), (IW - 340, IH - 360))
    return im

def scene_two(sp, c):
    im = Image.new('RGBA', (IW, IH), PAPER + (255,)); d = ImageDraw.Draw(im)
    for k, s in enumerate(c['sides']):
        x0 = 30 + k * 525
        m = {'ep': sp['ep'], 'adm_nm': s['adm_nm'], 'mapkey': s['key'], 'pins': s.get('pins', [])}
        mp = rounded(map_img(m, 495, 1050), 28); im.alpha_composite(mp, (x0, 200)); d = ImageDraw.Draw(im)
        text_c(d, x0 + 247, 60, s['who'], F(FB, 80), tuple(s['color']))
        text_c(d, x0 + 247, 1275, s['sub'], fit(d, s['sub'], FBo, 40, 480), INK)
    return im

def scene_line(sp, c):
    st = c.get('stations', sp['stations']); im = Image.new('RGBA', (IW, IH), PAPER + (255,)); d = ImageDraw.Draw(im)
    if c.get('title'): d.text((60, 40), c['title'], font=fit(d, c['title'], FB, 78, 960), fill=INK)
    x = 330; y0 = 210; gap = (IH - y0 - 90) / (len(st) - 1)
    d.line((x, y0, x, y0 + gap * (len(st) - 1)), fill=(214, 46, 60), width=22)
    hl = c.get('hl', {})
    for i, s in enumerate(st):
        y = y0 + gap * i; col = tuple(hl[s]) if s in hl else None
        r = 34 if col else 22
        d.ellipse((x - r, y - r, x + r, y + r), fill=col or PAPER, outline=(214, 46, 60) if not col else INK, width=8)
        d.text((x + 70, y - 40), s, font=F(FB if col else FBo, 66 if col else 54), fill=INK if col or not hl else MUTED)
    for a, b, lab, col in c.get('br', []):
        ya, yb = y0 + gap * a, y0 + gap * b; bx = 200
        d.line((bx, ya, bx, yb), fill=tuple(col), width=10)
        d.line((bx, ya, bx + 60, ya), fill=tuple(col), width=10); d.line((bx, yb, bx + 60, yb), fill=tuple(col), width=10)
        f = F(FB, 54); lines = lab.split('\n'); ym = (ya + yb) / 2 - 40 * len(lines)
        for q, ln in enumerate(lines):
            tw = d.textlength(ln, font=f); d.text((bx - 30 - tw, ym + q * 76), ln, font=f, fill=tuple(col))
    for q, ln in enumerate(c.get('memo', [])):
        d.text((620, IH / 2 - 60 * len(c['memo']) + q * 130), ln, font=fit(d, ln, FB, 96, 420), fill=RED if q == len(c['memo']) - 1 else INK)
    if c.get('badge'):
        chip(d, IW - 60 - d.textlength(c['badge'], font=F(FBo, 44)) - 44, 230, c['badge'], 44, RED)
    return im

def scene_news(sp, c):
    im = Image.new('RGBA', (IW, IH), NAVY + (255,)); d = ImageDraw.Draw(im)
    shadow_card(im, (60, 120, 1020, 1230), r=28, outline=INK, ow=3); d = ImageDraw.Draw(im)
    d.text((110, 160), c['kicker'], font=F(FBo, 38), fill=RED)
    y = 230
    for ln in c['head']:
        d.text((110, y), ln, font=fit(d, ln, FB, 84, 860), fill=INK); y += 112
    d.line((110, y + 20, 970, y + 20), fill=LINE, width=3); y += 60
    for ln in c['body']:
        d.text((110, y), ln, font=fit(d, ln, FBo, c.get('bs', 52), 860), fill=INK if not ln.startswith('·') else MUTED); y += int(c.get('bs', 52) * 1.58)
    if c.get('src'): d.text((110, 1160), c['src'], font=F(FM, 28), fill=MUTED)
    if c.get('stamp'): im.alpha_composite(stamp(c['stamp'], 320), (IW - 400, 820))
    return im

def scene_night(sp, c):
    """첫 장면: 밤, 지도 위 두 핀 사이 갈등."""
    im = scene_two(sp, c)
    dark = Image.new('RGBA', im.size, (10, 14, 30, 120)); im.alpha_composite(dark)
    d = ImageDraw.Draw(im); im.alpha_composite(stamp('?', 330), (IW // 2 - 165, c.get('qy', 480)))
    return im

def scene_cal(sp, c):
    """금요일 달력: start~end 사이 금요일을 모두 적고 개수를 크게 보여 준다."""
    import datetime as dt
    im = Image.new('RGBA', (IW, IH), PAPER + (255,)); d = ImageDraw.Draw(im)
    x = dt.date.fromisoformat(c.get('start', '2026-12-18')); e = dt.date.fromisoformat(c.get('end', '2027-04-30')); fr = []
    while x <= e: fr.append(x); x += dt.timedelta(7)
    text_c(d, IW / 2, 60, c.get('title', f'금요일 {len(fr)}번'), F(FB, 110), RED)
    text_c(d, IW / 2, 205, f'{fr[0].month}월 {fr[0].day}일부터 {fr[-1].month}월 {fr[-1].day}일까지', F(FBo, 44), MUTED)
    cw, ch = 236, 182
    for i, f in enumerate(fr):
        x0 = 50 + (i % 4) * (cw + 12); y0 = 300 + (i // 4) * (ch + 14)
        d.rounded_rectangle((x0, y0, x0 + cw, y0 + ch), 24, fill=(255, 255, 255), outline=LINE, width=3)
        text_c(d, x0 + cw / 2, y0 + 22, f'{f.month}/{f.day}', F(FB, 64), INK)
        text_c(d, x0 + cw / 2, y0 + 112, '금', F(FBo, 40), RED)
    return im

SCENES = dict(cal=scene_cal, map=scene_map, two=scene_two, line=scene_line, news=scene_news, night=scene_night)

def wrap(d, s, f, maxw):
    out = []; cur = ''
    for w in s.split(' '):
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

def balance(d, s, f, maxw):
    """2줄 자막의 두 줄 길이를 비슷하게 나눈다(끝 단어 하나만 남지 않게). 문장부호 뒤를 먼저 고른다."""
    if d.textlength(s, font=f) <= maxw: return [s]
    ws = s.split(' '); best = None
    for i in range(1, len(ws)):
        a, b = ' '.join(ws[:i]), ' '.join(ws[i:]); la, lb = d.textlength(a, font=f), d.textlength(b, font=f)
        if max(la, lb) > maxw: continue
        sc = abs(la - lb) - (350 if a[-1] in '.,?!' else 0)
        if best is None or sc < best[0]: best = (sc, [a, b])
    return best[1] if best else wrap(d, s, f, maxw)[:2]

def frame_base(sp, c, k):
    fr = Image.new('RGBA', (W, H), PAPER + (255,)); d = ImageDraw.Draw(fr)
    if k == 0:   # 0초 훅 질문(페이드인 없음)
        f = fit(d, sp['hook'], FB, 104, 1020); text_c(d, W / 2, (IY - f.size) / 2 - 14, sp['hook'], f, RED)
    else:
        chip(d, 40, 62, sp['tag'], 36)
    # 자막(그림 아래, 2줄 이하)
    f = F(FB, 58); lines = balance(d, c['sub'], f, 980)
    y = IY + IH + 60 + (0 if len(lines) == 2 else 44)
    for q, ln in enumerate(lines): text_c(d, W / 2, y + q * 86, ln, f, INK)
    return fr

def main():
    sp = json.load(open(sys.argv[1])); vdir = sys.argv[2]; out = sys.argv[3]
    tmp = f"build/story{sp['ep']}"; os.makedirs(tmp, exist_ok=True)
    SR = 44100; voice = []; durs = []
    for i, c in enumerate(sp['cuts']):
        p = f"{vdir}/{c['line']:02d}.wav"
        if os.path.exists(p):
            w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32767; sr = w.getframerate()
            if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        else: a = np.zeros(int(SR * c.get('dur', 3.5)))
        d = min(5.0, max(3.0, len(a) / SR + 0.3)); durs.append(d); voice.append((a, d))
    total = sum(durs)
    v = np.zeros(int(SR * (total + .2))); t = 0
    for a, d in voice:
        i = int((t + .12) * SR); L = min(len(a), len(v) - i); v[i:i + L] += a[:L]; t += d
    subprocess.run(['python3', 'bgm.py', f'{tmp}/bgm.wav', str(total + 1), str(sp['ep'])], check=True)
    b = wave.open(f'{tmp}/bgm.wav'); bg = np.frombuffer(b.readframes(b.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32767
    bg = bg[:len(v)]
    if len(bg) < len(v): bg = np.pad(bg, ((0, len(v) - len(bg)), (0, 0)))
    has_voice = np.abs(v).max() > 0
    env = np.convolve((np.abs(v) > .02).astype(float), np.ones(int(SR * .4)) / (SR * .4), 'same') if has_voice else np.zeros(len(v))
    duck = 0.30 - 0.18 * np.clip(env * 3, 0, 1)        # 내레이션 아래로 음악을 낮춘다
    mix = bg * duck[:, None] + (v[:, None] * 0.95 if has_voice else 0)
    fade = np.ones(len(v)); n2 = int(SR * 1.2); fade[-n2:] = np.linspace(1, 0, n2); mix *= fade[:, None]
    mix /= max(1.0, np.abs(mix).max() / 0.97)
    w = wave.open(f'{tmp}/mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    # 영상: 장면마다 천천히 확대·이동(2초 넘게 멈춘 화면 없음)
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{tmp}/mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    os.makedirs(f'{tmp}/cuts', exist_ok=True)
    for k, (c, d) in enumerate(zip(sp['cuts'], durs)):
        sc = SCENES[c['type']](sp, c).convert('RGB'); sc.save(f'{tmp}/cuts/{k:02d}.jpg', quality=90)
        base = frame_base(sp, c, k).convert('RGB')
        n = int(round(d * FPS)); z0, z1 = (1.0, 1.07) if k % 2 == 0 else (1.07, 1.0)
        dx = (-1) ** k * 0.5
        for j in range(n):
            u = j / max(1, n - 1); z = z0 + (z1 - z0) * u
            cw, ch = IW / z, IH / z; ox = (IW - cw) / 2 * (1 + dx * (u - .5)); oy = (IH - ch) / 2
            crop = sc.resize((IW, IH), Image.BILINEAR, box=(ox, oy, ox + cw, oy + ch))
            fr = base.copy(); fr.paste(crop, (0, IY))
            if c.get('who'): chip(ImageDraw.Draw(fr), 40, IY + IH - 35, c['who'], 40, RED)
            pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    json.dump({'durs': durs, 'total': total, 'voice': bool(has_voice)}, open(f'{tmp}/info.json', 'w'))
    print(out, round(total, 2), 'voice', has_voice)

if __name__ == '__main__': main()
