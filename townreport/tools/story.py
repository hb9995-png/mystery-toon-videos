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
        mp = rounded(map_img(m, 495, 1010), 28); im.alpha_composite(mp, (x0, 200)); d = ImageDraw.Draw(im)
        text_c(d, x0 + 247, 60, s['who'], F(FB, 80), tuple(s['color']))
        text_c(d, x0 + 247, 1232, s['sub'], fit(d, s['sub'], FBo, 40, 480), INK)
    return im

def scene_line(sp, c):
    st = c.get('stations', sp['stations']); im = Image.new('RGBA', (IW, IH), PAPER + (255,)); d = ImageDraw.Draw(im)
    if c.get('title'): d.text((60, 40), c['title'], font=fit(d, c['title'], FB, 78, 960), fill=INK)
    x = 330; y0 = 210; gap = (IH - y0 - (170 if c.get('notes') else 90)) / (len(st) - 1)
    d.line((x, y0, x, y0 + gap * (len(st) - 1)), fill=(214, 46, 60), width=22)
    hl = c.get('hl', {})
    for i, s in enumerate(st):
        y = y0 + gap * i; col = tuple(hl[s]) if s in hl else None
        r = 34 if col else 22
        d.ellipse((x - r, y - r, x + r, y + r), fill=col or PAPER, outline=(214, 46, 60) if not col else INK, width=8)
        d.text((x + 70, y - 40), s, font=F(FB if col else FBo, 66 if col else 54), fill=INK if col or not hl else MUTED)
    for i, nt in enumerate(c.get('notes', [])):
        d.text((x + 72, y0 + gap * i + 44), nt, font=F(FBo, 50), fill=MUTED)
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

def _art(fn):
    """2배로 그려 줄이는 간단한 삽화 바탕."""
    im = Image.new('RGBA', (IW * 2, IH * 2), PAPER + (255,)); d = ImageDraw.Draw(im)
    fn(im, d); return im.resize((IW, IH), Image.LANCZOS)

def _clock(d, cx, cy, r, h, m=0, face=(255, 255, 255)):
    import math
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=face, outline=INK, width=int(r * .09))
    for i in range(12):
        a = math.radians(i * 30); d.line((cx + r * .78 * math.sin(a), cy - r * .78 * math.cos(a), cx + r * .88 * math.sin(a), cy - r * .88 * math.cos(a)), fill=INK, width=int(r * .05))
    for ang, L, wd, col in (((h % 12 + m / 60) * 30, .48, .1, INK), (m * 6, .72, .06, RED)):
        a = math.radians(ang); d.line((cx, cy, cx + r * L * math.sin(a), cy - r * L * math.cos(a)), fill=col, width=int(r * wd))
    d.ellipse((cx - r * .07, cy - r * .07, cx + r * .07, cy + r * .07), fill=INK)

def _person(d, x, y, s, top, bottom, hair, skin=(244, 206, 178), bun=False, bag=None, back=False, long=False):
    """발끝 (x,y), 키 s 인 사람. back=True 는 뒷모습."""
    hr = s * (.17 if s < 900 else .105); hy = y - s + hr
    for q in (-1, 1):
        d.rounded_rectangle((x + q * s * .07 - s * .04, y - s * .34, x + q * s * .07 + s * .04, y - s * .02), int(s * .03), fill=bottom)
        d.ellipse((x + q * s * .075 - s * .06, y - s * .05, x + q * s * .075 + s * .06, y + s * .01), fill=INK)
    bw = s * (.17 if s < 900 else .14); by0 = hy + hr * .85
    for q in (-1, 1): d.line((x + q * bw * .85, by0 + s * .07, x + q * bw * 1.35, y - s * .36), fill=top, width=int(s * .07)); d.ellipse((x + q * bw * 1.35 - s * .035, y - s * .385, x + q * bw * 1.35 + s * .035, y - s * .315), fill=skin)
    d.rounded_rectangle((x - bw, by0, x + bw, y - s * .27), int(s * .06), fill=top)
    if bag:
        d.rounded_rectangle((x - bw * .86, by0 + s * .05, x + bw * .86, y - s * .31), int(s * .05), fill=bag, outline=INK, width=6)
        d.rounded_rectangle((x - bw * .5, by0 + s * .17, x + bw * .5, y - s * .34), int(s * .03), outline=INK, width=6)
    if bun: d.ellipse((x - hr * .45, hy - hr * 1.55, x + hr * .45, hy - hr * .7), fill=hair)
    if long: d.rounded_rectangle((x - hr * 1.08, hy - hr * .2, x + hr * 1.08, hy + hr * 1.35), int(hr * .4), fill=hair)
    d.ellipse((x - hr * 1.08, hy - hr * 1.1, x + hr * 1.08, hy + hr * 1.02), fill=hair)
    if not back:
        d.ellipse((x - hr * .86, hy - hr * .62, x + hr * .86, hy + hr * .98), fill=skin)
        for q in (-1, 1):
            d.arc((x + q * hr * .4 - hr * .17, hy - hr * .02, x + q * hr * .4 + hr * .17, hy + hr * .3), 190, 350, fill=INK, width=max(5, int(hr * .07)))
            d.ellipse((x + q * hr * .52 - hr * .14, hy + hr * .34, x + q * hr * .52 + hr * .14, hy + hr * .54), fill=(240, 170, 150))
        d.arc((x - hr * .26, hy + hr * .22, x + hr * .26, hy + hr * .62), 20, 160, fill=INK, width=max(5, int(hr * .07)))
    else:
        for q in (-1, 1): d.ellipse((x + q * hr * 1.15 - hr * .3, hy - hr * .1, x + q * hr * 1.15 + hr * .3, hy + hr * .85), fill=hair)

def scene_gate(sp, c):
    """하교 시각, 교문 앞에 혼자 남은 아이."""
    def fn(im, d):
        w, h = im.size; d.rectangle((0, 0, w, h), fill=(255, 214, 150)); d.rectangle((0, 1960, w, h), fill=(214, 196, 168))
        d.rectangle((160, 760, w - 160, 1960), fill=(250, 240, 222), outline=INK, width=10); d.rectangle((160, 760, w - 160, 850), fill=(206, 98, 74), outline=INK, width=10)
        for r in range(3):
            for q in range(5):
                if q == 2: continue
                x = 260 + q * 350; y = 930 + r * 320; d.rectangle((x, y, x + 250, y + 200), fill=(150, 190, 214), outline=INK, width=8); d.line((x + 125, y, x + 125, y + 200), fill=INK, width=8)
        d.rectangle((w / 2 - 200, 1480, w / 2 + 200, 1960), fill=(120, 88, 66), outline=INK, width=10)
        _clock(d, w / 2, 1130, 235, c['hour'])
        for q in (0, 1):
            x = 40 if q == 0 else w - 240; d.rectangle((x, 1560, x + 200, 2260), fill=(176, 150, 128), outline=INK, width=10); d.rectangle((x - 20, 1520, x + 220, 1580), fill=(140, 116, 98), outline=INK, width=8)
        d.ellipse((w / 2 - 260, 2440, w / 2 + 260, 2530), fill=(176, 158, 132))
        _person(d, w / 2, 2490, 800, (244, 244, 250), (70, 90, 140), (58, 42, 38), bag=(250, 196, 40), back=True)
    im = _art(fn); d = ImageDraw.Draw(im)
    for k, (s, col) in enumerate(c['big']):
        x0, x1 = 40 + k * 510, 530 + k * 510; d.rounded_rectangle((x0, 40, x1, 330), 36, fill=tuple(col), outline=INK, width=5)
        text_c(d, (x0 + x1) / 2, 62, s[0], F(FBo, 48), PAPER); text_c(d, (x0 + x1) / 2, 130, s[1], F(FB, 140), PAPER)
    return im

def scene_day(sp, c):
    """하루 시간표: blocks = [시작, 끝, 글, 색]. 색이 없으면 빈 칸(점선)."""
    im = Image.new('RGBA', (IW, IH), PAPER + (255,)); d = ImageDraw.Draw(im)
    d.text((60, 45), c['title'], font=fit(d, c['title'], FB, 84, 960), fill=INK)
    h0, h1 = c['range']; y0, y1 = 210, IH - 150; py = lambda t: y0 + (y1 - y0) * (t - h0) / (h1 - h0)
    for t in range(h0, h1 + 1):
        d.text((60, py(t) - 34), f'{(t - 1) % 12 + 1}시', font=F(FB, 54), fill=INK); d.line((200, py(t), 1020, py(t)), fill=LINE, width=3)
    for a, b, s, col in c['blocks']:
        box = (220, py(a) + 8, 1010, py(b) - 8)
        if col: d.rounded_rectangle(box, 26, fill=tuple(col), outline=INK, width=5)
        else:
            d.rounded_rectangle(box, 26, fill=(255, 226, 220), outline=RED, width=10)
        f = fit(d, s, FB, 100 if b - a > 1 else 66, 740); text_c(d, 615, (py(a) + py(b)) / 2 - f.size * .72, s, f, PAPER if col else RED)
    return im

def scene_grandma(sp, c):
    """현관 앞: 짐을 싸 온 할머니와 손녀."""
    def fn(im, d):
        w, h = im.size; d.rectangle((0, 0, w, h), fill=(246, 226, 200)); d.rectangle((0, 2180, w, h), fill=(206, 170, 130))
        d.rectangle((640, 420, 1560, 2190), fill=(86, 120, 112), outline=INK, width=14); d.rectangle((720, 500, 1480, 2190), fill=(255, 238, 196), outline=INK, width=10)
        for x, y, ww, hh in ((1560, 1830, 480, 480), (1620, 1440, 380, 390), (90, 1950, 430, 400)):
            d.rectangle((x, y, x + ww, y + hh), fill=(214, 168, 112), outline=INK, width=10); d.rectangle((x + ww * .42, y, x + ww * .58, y + hh), fill=(240, 214, 168)); d.rectangle((x, y, x + ww, y + hh), outline=INK, width=10)
        _person(d, 1210, 2440, 1560, (176, 92, 130), (92, 84, 110), (206, 204, 208), bun=True)
        d.rounded_rectangle((1440, 1940, 1800, 2470), 50, fill=(52, 104, 196), outline=INK, width=12); d.line((1530, 1940, 1530, 1790, 1710, 1790, 1710, 1940), fill=INK, width=20)
        for q in range(3): d.line((1520 + q * 100, 2010, 1520 + q * 100, 2400), fill=(34, 74, 150), width=12)
        _person(d, 760, 2480, 860, (250, 196, 40), (70, 90, 140), (58, 42, 38), long=True)
    im = _art(fn); d = ImageDraw.Draw(im)
    if c.get('label'): chip(d, 40, 40, c['label'], 44, RED)
    return im

def scene_phone(sp, c):
    """전화 화면."""
    def fn(im, d):
        w, h = im.size; d.rectangle((0, 0, w, h), fill=NAVY); d.rounded_rectangle((440, 100, w - 440, h - 100), 150, fill=(250, 246, 238), outline=INK, width=24)
        d.ellipse((w / 2 - 330, 640, w / 2 + 330, 1300), fill=(255, 214, 150), outline=INK, width=10)
        hr = 210; x, y = w / 2, 1000
        d.ellipse((x - 100, y - 345, x + 100, y - 150), fill=(206, 204, 208)); d.ellipse((x - hr * 1.08, y - hr * 1.1, x + hr * 1.08, y + hr * 1.02), fill=(206, 204, 208)); d.ellipse((x - hr * .86, y - hr * .62, x + hr * .86, y + hr * .98), fill=(244, 206, 178))
        for q in (-1, 1): d.arc((x + q * 84 - 38, y - 4, x + q * 84 + 38, y + 62), 190, 350, fill=INK, width=14)
        d.arc((x - 55, y + 46, x + 55, y + 130), 20, 160, fill=INK, width=14)
        for q, col in ([(0, (214, 64, 43))] if c.get('oncall') else [(-1, (214, 64, 43)), (1, (46, 150, 96))]): d.ellipse((x + q * 290 - 130, 2060, x + q * 290 + 130, 2320), fill=col)
    im = _art(fn); d = ImageDraw.Draw(im)
    text_c(d, IW / 2, 150, c['name'], F(FB, 92), INK); text_c(d, IW / 2, 700, c['state'], F(FBo, 48), MUTED)
    for k, ln in enumerate(c.get('memo', [])): text_c(d, IW / 2, 790 + k * 92, ln, fit(d, ln, FB, 72, 560), RED)
    if c.get('oncall'): text_c(d, IW / 2, 1062, '끊기', F(FBo, 46), PAPER); return im
    text_c(d, IW / 2 - 145, 1062, '거절', F(FBo, 46), PAPER); text_c(d, IW / 2 + 145, 1062, '받기', F(FBo, 46), PAPER)
    return im

SCENES = dict(gate=scene_gate, day=scene_day, grandma=scene_grandma, phone=scene_phone, cal=scene_cal, map=scene_map, two=scene_two, line=scene_line, news=scene_news, night=scene_night)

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
