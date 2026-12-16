"""법블레스유(law.bless.you) 생활법률 카드뉴스 릴스 렌더러
python3 cards.py episode.json out.mp4
episode.json:
{"ep":1, "seed":11, "tag":"알바", "cover":{"q":"표지 질문(훅, 2~3줄)", "sub":"작은 부제"},
 "cards":[{"title":"소제목", "body":["짧은 문장", "..."], "law":"근거: 법 조문(선택)"}, ... 4~6장],
 "summary":["한 줄 정리", ...]}
- 1080x1920 세로, 장마다 정해진 시간 노출, 음성 없음, 오리지널 배경음악(bgm2.py law)
- 마지막 장에 '일반 정보이며 법률 자문이 아님 + 대한법률구조공단 132' 안내가 자동으로 들어간다

[사연 → 판결 형식, 2026-11-24~] episode.json 에 "pages" 가 있으면 이 형식으로 그린다.
{"ep":32, "seed":352, "tag":"중고거래", "pages":[
  {"type":"chat", "head":"첫 장 큰 글씨(15자 안팎 한 줄)", "who":"대화 상대 이름", "app":"문자|채팅",
   "msgs":[{"from":"them","text":"상대가 한 말"}, {"from":"me","text":"내가 한 말"}], "note":"(선택) 상황 설명 한 줄", "dur":3.0},
  {"type":"question", "q":"이거 법적으로\n누가 이길까?", "a":"보기 A", "b":"보기 B"},
  {"type":"verdict", "title":"판결 소제목", "body":["..."], "law":"근거 조문"},
  {"type":"todo", "title":"이럴 땐 이렇게", "items":["할 일 1", "할 일 2", "할 일 3"]},
  {"type":"cta", "lines":["한 줄 결론", "..."]}]}
- dur 를 안 쓰면 글 양에 따라 3~5초. 첫 장은 최소 2.8초.
[12/1 훅·짧게 규칙] "fast":true 면 첫 장 최소 2.8초를 적용하지 않는다(dur 로 첫 장 1.5~2초, 나머지 2~3초 지정).
  첫 장(page 0) chat 에는 계정명을 그리지 않는다. question 의 "hint" 로 '정답은 다음 장' 문구, cta 의 "title"·"items" 로 할 일 장을 겸한다.
"""
import json, sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FR = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
FK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
f = lambda p, s: ImageFont.truetype(p, s, index=1)
W, H = 1080, 1920
NAVY = (22, 34, 62); GOLD = (232, 190, 92); CREAM = (250, 246, 236); INK = (28, 30, 38); MUTE = (120, 120, 130)
DISC = '※ 일반적인 법률 정보이며 개별 사안에 대한 법률 자문이 아닙니다. 구체적인 사안은 변호사 또는 대한법률구조공단(국번 없이 132)에 상담하세요.'

def wrap(d, text, font, maxw):
    out = []
    for para in text.split('\n'):
        cur = ''
        for word in para.split(' '):
            t = (cur + ' ' + word).strip()
            if d.textlength(t, font=font) <= maxw: cur = t; continue
            if cur: out.append(cur)
            cur = ''
            for ch in word:
                if d.textlength(cur + ch, font=font) > maxw and cur: out.append(cur); cur = ch
                else: cur += ch
        out.append(cur)
    return out

def frame(page, total, tag):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 170], fill=NAVY)
    d.text((60, 52), '법블레스유', font=f(FK, 54), fill=GOLD)
    t = f'#{tag}'; tw = d.textlength(t, font=f(FB, 36)); d.text((W - 60 - tw, 64), t, font=f(FB, 36), fill=(200, 208, 225))
    d.rectangle([0, H - 120, W, H], fill=NAVY)
    for i in range(total):
        x = W / 2 - (total - 1) * 22 + i * 44
        d.ellipse([x - 9, H - 69, x + 9, H - 51], fill=GOLD if i == page else (80, 92, 120))
    return im, d

def cover(ep, total):
    im, d = frame(0, total, ep['tag'])
    d.rectangle([60, 330, 80, 1100], fill=GOLD)
    y = 360
    for l in wrap(d, ep['cover']['q'], f(FK, 96), W - 200)[:5]:
        d.text((120, y), l, font=f(FK, 96), fill=INK); y += 132
    y += 40
    for l in wrap(d, ep['cover']['sub'], f(FB, 48), W - 200):
        d.text((120, y), l, font=f(FB, 48), fill=MUTE); y += 68
    d.text((120, 1560), '끝까지 보면 대처법까지 →', font=f(FB, 44), fill=NAVY)
    return im

def card(ep, c, page, total):
    im, d = frame(page, total, ep['tag'])
    lay = Image.new('RGB', (W, 1700), CREAM); g = ImageDraw.Draw(lay)
    g.text((70, 0), c.get('label', f'{page:02d}'), font=f(FK, 64), fill=GOLD)
    y = 100
    for l in wrap(g, c['title'], f(FK, 78), W - 140):
        g.text((70, y), l, font=f(FK, 78), fill=INK); y += 104
    g.rectangle([70, y + 20, 230, y + 30], fill=GOLD); y += 90
    for para in c['body']:
        g.ellipse([74, y + 28, 90, y + 44], fill=NAVY)
        for l in wrap(g, para, f(FR, 56), W - 180): g.text((110, y), l, font=f(FR, 56), fill=INK); y += 80
        y += 36
    if c.get('law'):
        ls = wrap(g, c['law'], f(FB, 40), W - 200); bh = len(ls) * 58 + 50; y += 30
        g.rounded_rectangle([70, y, W - 70, y + bh], 24, fill=(234, 228, 212)); yy = y + 25
        for l in ls: g.text((100, yy), l, font=f(FB, 40), fill=(90, 80, 60)); yy += 58
        y += bh
    top = 170 + max(60, (H - 120 - 170 - y) // 2 - 40)
    im.paste(lay.crop((0, 0, W, y)), (0, top))
    return im, y

def summary(ep, page, total):
    im, d = frame(page, total, ep['tag'])
    d.text((70, 280), '3줄 요약', font=f(FK, 80), fill=INK)
    y = 440
    for i, s in enumerate(ep['summary']):
        d.rounded_rectangle([70, y, 150, y + 80], 18, fill=NAVY); d.text((96, y + 6), str(i + 1), font=f(FK, 56), fill=GOLD)
        for l in wrap(d, s, f(FB, 52), W - 260): d.text((180, y + 6), l, font=f(FB, 52), fill=INK); y += 76
        y += 50
    y = max(y + 40, 1240)
    d.text((70, y), '저장해두고 필요할 때 꺼내 보세요', font=f(FB, 44), fill=NAVY); y += 110
    for l in wrap(d, DISC, f(FR, 34), W - 140): d.text((70, y), l, font=f(FR, 34), fill=MUTE); y += 50
    return im

CHATBG = (186, 206, 224); ME = (255, 236, 130); THEM = (255, 255, 255)

def bubble(d, x_right, y, text, mine, font, maxw=640):
    ls = wrap(d, text, font, maxw); lh = int(font.size * 1.32)
    tw = max(d.textlength(l, font=font) for l in ls); bw = tw + 72; bh = len(ls) * lh + 48
    x0 = x_right - bw if mine else 150
    d.rounded_rectangle([x0, y, x0 + bw, y + bh], 34, fill=ME if mine else THEM)
    yy = y + 20
    for l in ls: d.text((x0 + 32, yy), l, font=font, fill=INK); yy += lh
    return y + bh

def chat_page(ep, p, page, total):
    im = Image.new('RGB', (W, H), CHATBG); d = ImageDraw.Draw(im)
    # 큰 글씨 한 줄(첫 장 훅)
    d.rectangle([0, 0, W, 330], fill=(20, 22, 30))
    hf = f(FK, 84)
    while d.textlength(p['head'], font=hf) > W - 100 and hf.size > 56: hf = f(FK, hf.size - 4)
    hw = d.textlength(p['head'], font=hf); d.text(((W - hw) / 2, 165 - hf.size * 0.62), p['head'], font=hf, fill=(255, 255, 255))
    # 메신저 상단 바
    d.rectangle([0, 330, W, 450], fill=(160, 184, 206))
    d.text((50, 352), '‹', font=f(FB, 64), fill=INK)
    d.text((110, 362), p['who'], font=f(FB, 50), fill=INK)
    app = p.get('app', '채팅'); aw = d.textlength(app, font=f(FR, 34)); d.text((W - 60 - aw, 374), app, font=f(FR, 34), fill=(70, 80, 95))
    lay = Image.new('RGB', (W, 1500), CHATBG); g = ImageDraw.Draw(lay)
    y = 0; mf = f(FR, 60)
    if p.get('note'):
        nf = f(FB, 46); nl = wrap(g, p['note'], nf, W - 220); nh = len(nl) * 64 + 44
        g.rounded_rectangle([70, y, W - 70, y + nh], 30, fill=(110, 130, 155)); yy = y + 22
        for l in nl: tw = g.textlength(l, font=nf); g.text(((W - tw) / 2, yy), l, font=nf, fill=(255, 255, 255)); yy += 64
        y += nh + 56
    prev = None
    for m in p['msgs']:
        mine = m['from'] == 'me'
        if not mine and prev != 'them':
            g.ellipse([40, y, 130, y + 90], fill=(140, 150, 165))
            g.text((150, y - 4), p['who'], font=f(FR, 38), fill=(60, 70, 85)); y += 54
        y = bubble(g, W - 50, y, m['text'], mine, mf, 680) + 34; prev = m['from']
    top = 450 + max(70, (H - 120 - 450 - y) // 2 - 60)
    im.paste(lay.crop((0, 0, W, y)), (0, top))
    if page > 0: d.text((60, H - 90), '법블레스유', font=f(FB, 34), fill=(90, 104, 125))
    for i in range(total):
        x = W / 2 - (total - 1) * 22 + i * 44
        d.ellipse([x - 9, H - 69, x + 9, H - 51], fill=NAVY if i == page else (140, 156, 178))
    return im, y

def question_page(ep, p, page, total):
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    y = 520
    for l in p['q'].split('\n'):
        tw = d.textlength(l, font=f(FK, 110)); d.text(((W - tw) / 2, y), l, font=f(FK, 110), fill=GOLD); y += 150
    y += 80
    for k, key in enumerate(['a', 'b']):
        d.rounded_rectangle([110, y, W - 110, y + 130], 30, fill=(40, 56, 92))
        d.text((150, y + 30), 'AB'[k], font=f(FK, 60), fill=GOLD)
        d.text((240, y + 34), p[key], font=f(FB, 54), fill=CREAM); y += 170
    t = p.get('hint', '댓글로 먼저 골라 보세요 ↓'); tw = d.textlength(t, font=f(FB, 46)); d.text(((W - tw) / 2, y + 60), t, font=f(FB, 46), fill=(200, 208, 225))
    for i in range(total):
        x = W / 2 - (total - 1) * 22 + i * 44
        d.ellipse([x - 9, H - 69, x + 9, H - 51], fill=GOLD if i == page else (80, 92, 120))
    return im

def cta_page(ep, p, page, total):
    im, d = frame(page, total, ep['tag'])
    d.text((70, 300), p.get('title', '정리하면'), font=f(FK, 80), fill=INK)
    y = 450
    for i, s in enumerate(p.get('items') or p['lines']):
        d.rounded_rectangle([70, y, 150, y + 80], 18, fill=NAVY); d.text((96, y + 6), str(i + 1), font=f(FK, 56), fill=GOLD)
        for l in wrap(d, s, f(FB, 52), W - 260): d.text((180, y + 6), l, font=f(FB, 52), fill=INK); y += 76
        y += 50
    y = max(y + 30, 1150)
    d.text((70, y), '당신이라면 어떻게 하겠어요? 댓글로', font=f(FB, 46), fill=NAVY); y += 90
    d.text((70, y), '비슷한 일 겪는 친구에게 보내 주세요', font=f(FB, 42), fill=NAVY); y += 110
    d.text((70, y), '※ 이해를 돕기 위한 가상 사례입니다.', font=f(FR, 34), fill=MUTE); y += 54
    for l in wrap(d, DISC, f(FR, 34), W - 140): d.text((70, y), l, font=f(FR, 34), fill=MUTE); y += 50
    return im

def story(ep, tmp):
    P = ep['pages']; total = len(P); pages = []
    for i, p in enumerate(P):
        t = p['type']
        if t == 'chat':
            im, _ = chat_page(ep, p, i, total)
            chars = len(p.get('note', '')) + sum(len(m['text']) for m in p['msgs'])
        elif t == 'question':
            im = question_page(ep, p, i, total); chars = 0
        elif t in ('verdict', 'todo'):
            c = {'title': p['title'], 'body': p.get('body') or p['items'], 'law': p.get('law', ''), 'label': p.get('label', '판결' if t == 'verdict' else '이렇게')}
            im, _ = card(ep, c, i, total)
            chars = len(c['title']) + sum(len(b) for b in c['body']) + len(c['law'])
        else:
            im = cta_page(ep, p, i, total); chars = sum(len(x) for x in p['lines']) + 40
        dur = p.get('dur') or min(5.0, max(3.0, 1.8 + chars * 0.03))
        if i == 0 and not ep.get('fast'): dur = max(dur, 2.8)
        if t == 'question': dur = p.get('dur', 2.6)
        pages.append((im, dur))
    return pages

# ---- [2026-12-14 노출 실험] 내레이션 이야기형 장면(1080x1350). tools/story.py 가 이 그림을 영상으로 합친다 ----
SW, SH = 1080, 1350

def _phone(c):
    im = Image.new('RGB', (SW, SH), (226, 232, 240)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([130, 50, 950, 1310], 70, fill=(24, 26, 34))
    d.rounded_rectangle([150, 70, 930, 1290], 56, fill=CHATBG)
    d.rounded_rectangle([150, 70, 930, 220], 56, fill=(160, 184, 206)); d.rectangle([150, 160, 930, 220], fill=(160, 184, 206))
    d.text((190, 118), '‹', font=f(FB, 56), fill=INK); d.text((240, 122), c['who'], font=f(FB, 46), fill=INK)
    app = c.get('app', '문자'); aw = d.textlength(app, font=f(FR, 32)); d.text((890 - aw, 134), app, font=f(FR, 32), fill=(70, 80, 95))
    y = 330; mf = f(FR, 60)
    if c.get('time'):
        tf = f(FR, 30); tw = d.textlength(c['time'], font=tf); d.text((540 - tw / 2, y), c['time'], font=tf, fill=(80, 92, 110)); y += 70
    for m in c['msgs']:
        mine = m['from'] == 'me'; ls = wrap(d, m['text'], mf, 600); lh = 80
        bw = max(d.textlength(l, font=mf) for l in ls) + 64; bh = len(ls) * lh + 40
        x0 = 900 - bw if mine else 180
        d.rounded_rectangle([x0, y, x0 + bw, y + bh], 30, fill=ME if mine else THEM)
        yy = y + 18
        for l in ls: d.text((x0 + 32, yy), l, font=mf, fill=INK); yy += lh
        y += bh + 34
    return im

def _house(d, cx, by, s=1.0, wall=(240, 228, 206), roof=(150, 70, 60)):
    w, h = 420 * s, 300 * s
    d.polygon([(cx - w / 2 - 40 * s, by - h), (cx, by - h - 220 * s), (cx + w / 2 + 40 * s, by - h)], fill=roof)
    d.rectangle([cx - w / 2, by - h, cx + w / 2, by], fill=wall, outline=INK, width=6)
    d.rectangle([cx - 50 * s, by - 170 * s, cx + 50 * s, by], fill=(120, 84, 60), outline=INK, width=5)
    for k in (-1, 1): d.rectangle([cx + k * 140 * s - 50 * s, by - 230 * s, cx + k * 140 * s + 50 * s, by - 140 * s], fill=(200, 226, 245), outline=INK, width=5)

def _chipc(d, cx, y, s, size=48, fill=NAVY, col=(255, 255, 255)):
    ft = f(FB, size); tw = d.textlength(s, font=ft)
    d.rounded_rectangle([cx - tw / 2 - 34, y, cx + tw / 2 + 34, y + size + 36], (size + 36) // 2, fill=fill)
    d.text((cx - tw / 2, y + 12), s, font=ft, fill=col)

def _pic(c):
    k = c['kind']; bg = {'night': (34, 40, 66)}.get(c.get('bg'), (244, 238, 224))
    im = Image.new('RGB', (SW, SH), bg); d = ImageDraw.Draw(im)
    def ctext(cx, y, t, ft, col): d.text((cx - d.textlength(t, font=ft) / 2, y), t, font=ft, fill=col)
    if k == 'calendar':
        d.rounded_rectangle([210, 260, 870, 1060], 40, fill=(255, 255, 255), outline=INK, width=8)
        d.rounded_rectangle([210, 260, 870, 420], 40, fill=(210, 60, 60)); d.rectangle([210, 380, 870, 420], fill=(210, 60, 60))
        for x in (330, 750): d.rounded_rectangle([x - 18, 220, x + 18, 310], 14, fill=INK)
        t = c.get('big', ''); ft = f(FK, 150); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 540), t, font=ft, fill=INK)
        t = c.get('small', ''); ft = f(FB, 56); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 800), t, font=ft, fill=MUTE)
        t = c.get('top', ''); ft = f(FB, 54); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 296), t, font=ft, fill=(255, 255, 255))
    elif k == 'movein':
        _house(d, 540, 1000, 1.25)
        for i, (x, y) in enumerate([(170, 1010), (860, 1030)]):
            d.rectangle([x - 90, y - 140, x + 90, y], fill=(200, 160, 110), outline=INK, width=5); d.line([x - 90, y - 100, x + 90, y - 100], fill=INK, width=4)
        d.rounded_rectangle([620, 120, 1010, 420], 20, fill=(255, 255, 255), outline=INK, width=6)
        d.text((660, 150), '전입신고', font=f(FK, 60), fill=INK)
        for j in range(3): d.line([660, 260 + j * 40, 960, 260 + j * 40], fill=(190, 190, 190), width=8)
        d.ellipse([820, 300, 980, 460], outline=(210, 50, 50), width=10); d.text((850, 345), '완료', font=f(FK, 52), fill=(210, 50, 50))
    elif k == 'sold':
        _house(d, 540, 1080, 1.2)
        d.rectangle([780, 600, 800, 1080], fill=(110, 80, 50))
        d.rounded_rectangle([640, 470, 1010, 640], 20, fill=(210, 50, 50), outline=INK, width=6)
        d.text((675, 505), '매매 완료', font=f(FK, 70), fill=(255, 255, 255))
        d.text((90, 140), '?', font=f(FK, 260), fill=(180, 170, 150))
    elif k == 'money':
        d.rounded_rectangle([220, 380, 860, 900], 30, fill=(250, 250, 245), outline=INK, width=8)
        d.polygon([(220, 400), (540, 680), (860, 400)], fill=(236, 232, 220), outline=INK)
        d.line([(220, 400), (540, 680), (860, 400)], fill=INK, width=8)
        t = c.get('big', '보증금'); ft = f(FK, 110); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 720), t, font=ft, fill=INK)
        for x, y in [(170, 260), (900, 300), (880, 1000)]: d.text((x, y), '?', font=f(FK, 150), fill=(210, 60, 60))
    elif k == 'boxes':
        for x, y, s in [(330, 1080, 1.3), (720, 1080, 1.1), (520, 760, 1.0)]:
            w, h = 300 * s, 240 * s
            d.rectangle([x - w / 2, y - h, x + w / 2, y], fill=(205, 165, 112), outline=INK, width=6)
            d.rectangle([x - 30, y - h, x + 30, y - h + 90 * s], fill=(235, 220, 170))
        t = c.get('big', ''); ft = f(FK, 80); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 250), t, font=ft, fill=INK)
    elif k == 'call':
        d.rounded_rectangle([290, 120, 790, 1240], 60, fill=(24, 26, 34)); d.rounded_rectangle([310, 140, 770, 1220], 46, fill=(40, 64, 96))
        t = c.get('big', '법률 상담'); ft = f(FB, 62); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 380), t, font=ft, fill=(255, 255, 255))
        t = c.get('small', '통화 중'); ft = f(FR, 44); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 480), t, font=ft, fill=(190, 205, 225))
        d.ellipse([440, 980, 640, 1180], fill=(220, 60, 60))
        for r in (60, 110, 160): d.arc([800 - r, 200 - r, 800 + r, 200 + r], 300, 30, fill=(120, 140, 170), width=10)
    elif k == 'cafe':
        d.rectangle([0, 0, SW, 700], fill=(236, 226, 208))
        d.rounded_rectangle([140, 110, 940, 470], 24, fill=(52, 60, 58), outline=INK, width=6)
        d.text((190, 140), 'MENU', font=f(FK, 64), fill=(240, 230, 200))
        for j, (a, b) in enumerate([('아메리카노', '3,000'), ('라떼', '3,500'), ('에이드', '4,000')]):
            d.text((190, 240 + j * 70, ), a, font=f(FB, 48), fill=(240, 240, 235)); tw = d.textlength(b, font=f(FB, 48)); d.text((890 - tw, 240 + j * 70), b, font=f(FB, 48), fill=(240, 240, 235))
        d.rectangle([0, 820, SW, SH], fill=(150, 104, 70)); d.rectangle([0, 800, SW, 840], fill=(110, 76, 50))
        for x, h in [(300, 230), (560, 260), (800, 200)]:
            d.polygon([(x - 70, 800 - h), (x + 70, 800 - h), (x + 55, 800), (x - 55, 800)], fill=(255, 255, 255), outline=INK)
            d.rectangle([x - 78, 800 - h - 30, x + 78, 800 - h], fill=(70, 50, 40)); d.rectangle([x - 62, 800 - h * .6, x + 62, 800 - h * .35], fill=(150, 104, 70))
        t = c.get('big', ''); ft = f(FK, 76); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 1000), t, font=ft, fill=(255, 255, 255))
        t = c.get('small', ''); ft = f(FB, 50); tw = d.textlength(t, font=ft); d.text((540 - tw / 2, 1110), t, font=ft, fill=(245, 230, 210))
    elif k == 'bill':
        d.rounded_rectangle([150, 150, 930, 1230], 20, fill=(255, 255, 255), outline=INK, width=7)
        d.rectangle([150, 150, 930, 290], fill=(70, 110, 150)); ctext(540, 176, c.get('top', '관리비 고지서'), f(FK, 68), (255, 255, 255))
        y = 340
        for a, b, hot in c['rows']:
            if hot: d.rounded_rectangle([172, y - 14, 908, y + 92], 18, fill=(255, 236, 150), outline=(210, 50, 50), width=8)
            ft = f(FK if hot else FB, 54 if hot else 48); col = INK if hot else MUTE
            d.text((200, y), a, font=ft, fill=col); d.text((880 - d.textlength(b, font=ft), y), b, font=ft, fill=col); y += 140
    elif k == 'apartment':
        im.paste((190, 216, 236), [0, 0, SW, SH]); d.rectangle([0, 1180, SW, SH], fill=(150, 170, 120))
        d.rectangle([170, 230, 910, 1180], fill=(240, 232, 214), outline=INK, width=8); d.rectangle([170, 190, 910, 240], fill=(120, 96, 80), outline=INK, width=6)
        for r in range(6):
            for x in (215, 345, 690, 800): d.rectangle([x, 290 + r * 140, x + 70, 370 + r * 140], fill=(255, 232, 150) if (r * 3 + x) % 4 == 0 else (150, 186, 212), outline=INK, width=4)
        d.rectangle([460, 270, 630, 1180], fill=(90, 100, 116), outline=INK, width=6)
        for x in (505, 585): d.line([x, 276, x, 700], fill=(40, 46, 56), width=6)
        d.rectangle([475, 700, 615, 930], fill=(214, 220, 228), outline=INK, width=6); d.line([545, 700, 545, 930], fill=INK, width=5)
        d.polygon([(545, 600), (505, 660), (585, 660)], fill=GOLD)
        _chipc(d, 540, 1220, c.get('big', ''), 50)
    elif k == 'calc':
        for q, (t, sz, col) in enumerate(c['lines']): ctext(540, 250 + q * 190, t, f(FK, sz), col if isinstance(col, str) else tuple(col))
        d.rectangle([200, 830, 880, 842], fill=INK); ctext(540, 890, c['big'], f(FK, 180), (206, 44, 52))
    elif k == 'truck':
        im.paste((250, 214, 170), [0, 0, SW, 900]); d.rectangle([0, 900, SW, SH], fill=(96, 100, 108))
        for x in range(40, SW, 260): d.rectangle([x, 1150, x + 140, 1172], fill=(240, 240, 235))
        d.rounded_rectangle([90, 420, 700, 930], 16, fill=(250, 250, 246), outline=INK, width=8); ctext(395, 600, c.get('big', '이사'), f(FK, 130), NAVY)
        d.polygon([(700, 560), (880, 560), (980, 740), (980, 930), (700, 930)], fill=(70, 130, 170), outline=INK); d.polygon([(740, 600), (860, 600), (930, 740), (740, 740)], fill=(214, 234, 246), outline=INK)
        for x in (250, 830): d.ellipse([x - 85, 850, x + 85, 1020], fill=(34, 36, 42)); d.ellipse([x - 36, 899, x + 36, 971], fill=(190, 194, 200))
    elif k == 'paper':
        d.polygon([(230, 230), (830, 170), (900, 1090), (300, 1150)], fill=(255, 255, 255), outline=INK, width=8)
        ctext(560, 290, c['big'], f(FK, 84), INK)
        for j in range(5): d.line([330 + j * 7, 480 + j * 85, 820 + j * 7, 450 + j * 85], fill=(196, 200, 206), width=14)
        d.ellipse([650, 870, 850, 1070], outline=(210, 50, 50), width=12); ctext(750, 925, '확인', f(FK, 68), (210, 50, 50))
    elif k == 'doorsale':
        im.paste((238, 226, 206), [0, 0, SW, SH]); d.rectangle([0, 1130, SW, SH], fill=(176, 136, 98)); d.line([0, 1130, SW, 1130], fill=INK, width=6)
        d.rectangle([470, 190, 990, 1130], fill=(112, 78, 56), outline=INK, width=8); d.rectangle([510, 230, 950, 1130], fill=(150, 186, 212), outline=INK, width=6)
        d.rectangle([610, 640, 850, 1130], fill=(40, 52, 84), outline=INK, width=6); d.polygon([(690, 640), (770, 640), (730, 760)], fill=(255, 255, 255)); d.polygon([(718, 660), (742, 660), (748, 780), (730, 810), (712, 780)], fill=(200, 50, 50))
        d.ellipse([640, 420, 820, 630], fill=(246, 214, 186), outline=INK, width=6); d.chord([632, 400, 828, 590], 180, 360, fill=(36, 34, 40))
        for x in (694, 766): d.arc([x - 18, 515, x + 18, 545], 190, 350, fill=INK, width=6)
        d.chord([690, 555, 770, 612], 0, 180, fill=(190, 60, 60), outline=INK, width=4)
        d.rounded_rectangle([810, 850, 1010, 1120], 18, fill=(205, 165, 112), outline=INK, width=6); ctext(910, 940, c.get('box', '매트'), f(FK, 62), INK)
        d.pieslice([70, 800, 390, 1460], 180, 360, fill=(206, 120, 120), outline=INK, width=6); d.ellipse([140, 580, 330, 800], fill=(246, 214, 186), outline=INK, width=6)
        d.ellipse([112, 530, 350, 730], fill=(170, 168, 172), outline=INK, width=6); d.ellipse([180, 480, 290, 570], fill=(170, 168, 172), outline=INK, width=6)
        d.rounded_rectangle([40, 130, 450, 400], 40, fill=(255, 255, 255), outline=INK, width=6); d.polygon([(440, 300), (600, 440), (440, 360)], fill=(255, 255, 255)); d.line([(448, 300), (600, 440), (446, 362)], fill=INK, width=6)
        for q, l in enumerate(c.get('say_b', '').split('\n')): ctext(245, 185 + q * 80, l, f(FB, 56), INK)
    elif k == 'receipt':
        im.paste((214, 226, 222), [0, 0, SW, SH])
        pts = [(220, 130), (860, 130), (860, 1180)] + [(860 - j * 40, 1180 + (40 if j % 2 else 0)) for j in range(1, 16)] + [(220, 1180)]
        d.polygon(pts, fill=(255, 255, 255), outline=INK); d.line(pts + [pts[0]], fill=INK, width=6)
        ctext(540, 180, '카드 매출전표', f(FK, 64), INK); d.line([260, 300, 820, 300], fill=MUTE, width=4)
        y = 350
        for a, b in c['rows']:
            ft = f(FB, 50); d.text((265, y), a, font=ft, fill=MUTE); d.text((815 - d.textlength(b, font=ft), y), b, font=ft, fill=INK); y += 100
        d.line([260, y + 10, 820, y + 10], fill=MUTE, width=4); ctext(540, y + 50, '합계', f(FB, 50), MUTE); ctext(540, y + 120, c['big'], f(FK, 108), (206, 44, 52))
        ctext(540, y + 300, c.get('small', ''), f(FB, 50), INK)
    elif k == 'openbox':
        im.paste((240, 230, 212), [0, 0, SW, SH]); d.rectangle([0, 900, SW, SH], fill=(200, 168, 128)); d.line([0, 900, SW, 900], fill=INK, width=6)
        for x in range(0, SW, 270): d.line([x, 900, x - 120, SH], fill=(176, 144, 106), width=5)
        d.rounded_rectangle([330, 420, 450, 900], 50, fill=(120, 150, 140), outline=INK, width=6); d.rounded_rectangle([450, 360, 590, 900], 56, fill=(134, 166, 154), outline=INK, width=6); d.arc([478, 384, 562, 468], 0, 320, fill=INK, width=6)
        d.polygon([(590, 520), (760, 440), (800, 700), (590, 860)], fill=(226, 238, 246), outline=INK)
        d.polygon([(200, 700), (330, 560), (400, 700)], fill=(222, 184, 130), outline=INK); d.polygon([(880, 700), (1010, 600), (880, 820)], fill=(222, 184, 130), outline=INK)
        d.rectangle([200, 700, 880, 1170], fill=(205, 165, 112), outline=INK, width=8); d.polygon([(200, 700), (70, 800), (200, 860)], fill=(222, 184, 130), outline=INK)
        ctext(540, 800, c.get('big', ''), f(FK, 100), INK); d.rounded_rectangle([300, 970, 780, 1100], 14, fill=(206, 44, 52)); ctext(540, 990, c.get('sticker', ''), f(FK, 62), (255, 255, 255))
        _chipc(d, 540, 130, c.get('small', ''), 54)
    elif k == 'question':
        im = Image.new('RGB', (SW, SH), NAVY); d = ImageDraw.Draw(im); y = 380
        for l in c['q'].split('\n'):
            ft = f(FK, 118); tw = d.textlength(l, font=ft); d.text((540 - tw / 2, y), l, font=ft, fill=GOLD); y += 160
        if c.get('hint'): _chipc(d, 540, y + 120, c['hint'], 48, (40, 56, 92), CREAM)
    elif k == 'verdict':
        im = Image.new('RGB', (SW, SH), CREAM); d = ImageDraw.Draw(im)
        _chipc(d, 540, 70, c.get('label', '판결'), 54, NAVY, GOLD); y = 230
        for l in c['title']:
            ft = f(FK, 92); tw = d.textlength(l, font=ft); d.text((540 - tw / 2, y), l, font=ft, fill=INK); y += 124
        y += 30; d.rectangle([460, y, 620, y + 10], fill=GOLD); y += 60
        for l in c['body']:
            ft = f(FB, 54); tw = d.textlength(l, font=ft); d.text((540 - tw / 2, y), l, font=ft, fill=NAVY); y += 80
        y += 40; ft = f(FB, 40); ls = wrap(d, c['law'], ft, 860)
        d.rounded_rectangle([80, y, 1000, y + len(ls) * 58 + 44], 24, fill=(234, 228, 212)); y += 22
        for l in ls: tw = d.textlength(l, font=ft); d.text((540 - tw / 2, y), l, font=ft, fill=(90, 80, 60)); y += 58
    if c.get('label') and k not in ('verdict',): _chipc(d, 540, 40, c['label'], 44)
    return im

def story_scene(c):
    return _phone(c) if c['type'] == 'chat' else _pic(c)

def main(epf, out):
    ep = json.load(open(epf, encoding='utf-8'))
    tmp = f"/tmp/law_{ep['ep']}"; os.makedirs(tmp, exist_ok=True)
    if 'pages' in ep:
        return render(ep, story(ep, tmp), tmp, out)
    total = len(ep['cards']) + 2
    pages = [(cover(ep, total), 3.2)]
    for i, c in enumerate(ep['cards']):
        im, _ = card(ep, c, i + 1, total)
        chars = len(c['title']) + sum(len(b) for b in c['body']) + len(c.get('law', ''))
        pages.append((im, min(6.5, max(3.8, 2.0 + chars * 0.035))))
    pages.append((summary(ep, total - 1, total), 5.5))
    return render(ep, pages, tmp, out)

def render(ep, pages, tmp, out):
    lst = ''
    for k, (im, dur) in enumerate(pages):
        p = f'{tmp}/{k:02d}.png'; im.save(p); lst += f"file '{p}'\nduration {dur:.2f}\n"
    lst += f"file '{tmp}/{len(pages)-1:02d}.png'\n"; open(f'{tmp}/list.txt', 'w').write(lst)
    T = sum(p[1] for p in pages)
    subprocess.run(['python3', os.path.join(HERE, 'bgm2.py'), f'{tmp}/bgm.wav', str(T + 1), str(ep.get('seed', ep['ep'])), 'law'], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-i', f'{tmp}/bgm.wav',
        '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k',
        '-af', f'afade=t=out:st={T-1.5:.2f}:d=1.5', '-t', f'{T:.2f}', '-movflags', '+faststart', out], check=True)
    print(out, round(T, 1), 's')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
