"""카딜로 신차견적 카드뉴스 렌더러
사용: python3 tools/cards.py tools/episodes/ep01.json /tmp/card_ep01

에피소드 JSON = 카드(dict) 리스트. 카드 종류:
  hook    {type:"hook", title:"줄1\\n줄2", sub?:"작은 설명"}
  info    {type:"info", kicker?:"작은 제목", num?:"01", title:"제목", body:"본문\\n본문", note?:"아래 회색 박스"}
  big     {type:"big", kicker?:"...", value:"1,400만 원", label:"한 줄 설명", foot?:"보조"}
  table   {type:"table", title?:"...", head:["항목","A","B"], rows:[["..","..",".."]], note?:"...", mark:0}
          mark = 강조할 행 번호(0부터). 열이 2개면 head 길이 2.
  compare {type:"compare", title:"...", left:{h:"할부", items:["..",".."]},
           right:{h:"리스", items:["..",".."]}, foot?:"..."}
  check   {type:"check", title:"...", items:[["제목","설명"], ...]}   (2~4개)
  cta     {type:"cta", title:"...", sub:"...", button:"...", foot:"..."}

브랜드 규칙: 딥틸(#0B5E53) + 오렌지(#D9480F). 첫 장(hook)에는 계정명·번호를 넣지 않는다.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
HERE = os.path.dirname(os.path.abspath(__file__))
TEAL = (11, 94, 83); TEAL_SOFT = (223, 239, 235); TEAL_DARK = (7, 68, 60)
ORANGE = (217, 72, 15); ORANGE_SOFT = (252, 233, 223)
BG = (238, 242, 240); INK = (15, 28, 26); MUTED = (91, 109, 105); LINE = (218, 227, 224)
OK = (23, 128, 63); WHITE = (255, 255, 255)
BRAND = "카딜로 신차견적"


def _first(paths):
    for p in paths:
        if os.path.exists(p):
            try:
                ImageFont.truetype(p, 10, index=0)
                return p
            except Exception:
                continue
    return paths[-1]


DISPLAY = _first([
    os.path.join(HERE, "fonts", "Jua.ttf"),
    "/usr/share/fonts/truetype/nanum/NanumExtraBold.ttf",
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
])
BODY_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
]
BOLD_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
]
BODY = _first(BODY_CANDIDATES)
BOLD = _first(BOLD_CANDIDATES)
_cache = {}


_SUB = {"\u00b7": "/", "\u2022": "/", "\u2219": "/", "\u2260": " vs ", "\u00d7": "x", "\u2192": ">"}


def disp(text):
    """디스플레이 폰트(Jua)에 없는 기호를 안전한 문자로 바꾼다."""
    return "".join(_SUB.get(ch, ch) for ch in text)


def f(path, size):
    key = (path, size)
    if key not in _cache:
        last = None
        for idx in ([1, 0] if path.endswith(".ttc") else [0]):
            try:
                _cache[key] = ImageFont.truetype(path, size, index=idx)
                break
            except Exception as e:
                last = e
        if key not in _cache:
            _cache[key] = ImageFont.truetype(BODY, size, index=0)
    return _cache[key]


def wrap(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for ch in para:
            if d.textlength(cur + ch, font=font) <= maxw or not cur:
                cur += ch
            else:
                # 단어 단위로 끊을 수 있으면 끊는다
                cut = cur.rfind(" ")
                if cut > 0 and len(para) > len(cur):
                    lines.append(cur[:cut])
                    cur = cur[cut + 1:] + ch
                else:
                    lines.append(cur)
                    cur = ch
        lines.append(cur)
    return lines


def layout(d, text, path, size, maxw, maxh, gap=12, min_size=26, step=4):
    """주어진 상자에 들어가는 (font, lines, line_height)를 찾는다."""
    while size >= min_size:
        fo = f(path, size)
        lines = wrap(d, text, fo, maxw)
        h = len(lines) * (size + gap) - gap
        if h <= maxh:
            return fo, lines, size + gap
        size -= step
    fo = f(path, min_size)
    return fo, wrap(d, text, fo, maxw), min_size + gap


def draw_lines(d, x, y, lines, fo, fill, lh, center=False):
    for line in lines:
        if center:
            d.text((x - d.textlength(line, font=fo) / 2, y), line, font=fo, fill=fill)
        else:
            d.text((x, y), line, font=fo, fill=fill)
        y += lh
    return y


def centered(d, y, text, path, size, fill, maxw=W - 160, gap=12, min_size=30, maxh=None):
    maxh = maxh if maxh is not None else (H - y - 160)
    fo, lines, lh = layout(d, text, path, size, maxw, maxh, gap, min_size)
    total = len(lines) * lh - gap
    return draw_lines(d, W / 2, y - total / 2 if False else y, lines, fo, fill, lh, center=True)


def footer(d, i, n, dark=False, label=BRAND):
    c = (150, 170, 165) if dark else MUTED
    d.text((72, H - 96), label, font=f(BOLD, 32), fill=(TEAL_SOFT if dark else TEAL))
    t = f"{i}/{n}"
    d.text((W - 72 - d.textlength(t, font=f(BOLD, 32)), H - 96), t, font=f(BOLD, 32), fill=c)


def kicker_pill(d, x, y, text, fill=ORANGE, ink=WHITE, size=36, pad=28):
    fo = f(BOLD, size)
    tw = d.textlength(text, font=fo)
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + size + 26], (size + 26) / 2, fill=fill)
    d.text((x + pad, y + 11), text, font=fo, fill=ink)
    return y + size + 26


# ---------------- 카드 ----------------
def hook(s, i, n):
    im = Image.new("RGB", (W, H), TEAL_DARK); d = ImageDraw.Draw(im)
    for k in range(0, H, 120):
        d.line([(0, k), (W, k)], fill=(9, 78, 70), width=2)
    d.rectangle([0, 0, W, 16], fill=ORANGE)
    title = disp(s["title"])
    sub = s.get("sub")
    maxh = H - 520 if sub else H - 420
    fo, lines, lh = layout(d, title, DISPLAY, 132, W - 200, maxh, gap=34, min_size=64)
    total = len(lines) * lh
    y = (H - total) / 2 - 40
    for line in lines:
        d.text(((W - d.textlength(line, font=fo)) / 2, y), line, font=fo, fill=WHITE)
        y += lh
    if sub:
        d.line([(W / 2 - 70, y + 44), (W / 2 + 70, y + 44)], fill=ORANGE, width=8)
        centered(d, y + 86, sub, BODY, 44, TEAL_SOFT, W - 240, 14, 32)
    return im


def info(s, i, n):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=TEAL)
    # 1) 높이를 먼저 잰다 (제목 + 본문 상자를 카드 안에서 세로 가운데 정렬)
    kick_h = 66 + 40 if s.get("kicker") else 0
    num_h = 114 if s.get("num") else 0
    tfo, tl, tlh = layout(d, s["title"], DISPLAY, 82, W - 144, 300, gap=16, min_size=52)
    title_h = len(tl) * tlh
    bfo, bl, blh = layout(d, s["body"], BODY, 54, W - 200, 720, gap=22, min_size=32)
    body_h = len(bl) * blh - 22
    nfo = nl = nlh = None
    note_h = 0
    if s.get("note"):
        nfo, nl, nlh = layout(d, s["note"], BODY, 34, W - 220, 160, gap=10, min_size=26)
        note_h = len(nl) * nlh + 44
    box_h = max(340, body_h + note_h + 112)
    box_h = min(box_h, H - 260)
    total = kick_h + num_h + title_h + 60 + 34 + box_h
    top = 96
    # 2) 그린다
    y = top
    if s.get("kicker"):
        kicker_pill(d, 72, y, s["kicker"], TEAL, WHITE); y += kick_h
    if s.get("num"):
        d.text((66, y - 16), s["num"], font=f(DISPLAY, 120), fill=TEAL_SOFT); y += num_h
    draw_lines(d, 72, y, tl, tfo, INK, tlh); y += title_h
    d.rounded_rectangle([72, y + 22, 232, y + 34], 6, fill=ORANGE)
    box_top = y + 60
    d.rounded_rectangle([56, box_top, W - 56, box_top + box_h], 40, fill=WHITE, outline=LINE, width=3)
    inner_top = box_top + 56
    inner_bottom = box_top + box_h - 44
    if nfo:
        draw_lines(d, 96, inner_bottom - len(nl) * nlh, nl, nfo, MUTED, nlh)
        inner_bottom -= len(nl) * nlh + 30
        d.line([(96, inner_bottom + 16), (W - 96, inner_bottom + 16)], fill=LINE, width=2)
    ty = inner_top + max(0, (inner_bottom - inner_top - body_h) / 2)
    draw_lines(d, 98, ty, bl, bfo, INK, blh)
    footer(d, i, n)
    return im


def big(s, i, n):
    im = Image.new("RGB", (W, H), TEAL); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=ORANGE)
    y = 130
    if s.get("kicker"):
        fo = f(BOLD, 44)
        d.text(((W - d.textlength(s["kicker"], font=fo)) / 2, y), s["kicker"], font=fo, fill=TEAL_SOFT)
    # 값은 한 줄에 담는 것을 우선한다(금액이 '원'에서 끊기지 않도록).
    fo = lines = lh = None
    for size in range(170, 84, -6):
        cand = f(DISPLAY, size)
        if d.textlength(s["value"], font=cand) <= W - 120:
            fo, lines, lh = cand, [s["value"]], size + 24
            break
    if fo is None:
        fo, lines, lh = layout(d, s["value"], DISPLAY, 88, W - 160, 420, gap=24, min_size=64)
    yy = 400 - (len(lines) * lh) / 2
    for line in lines:
        d.text(((W - d.textlength(line, font=fo)) / 2, yy), line, font=fo, fill=WHITE)
        yy += lh
    d.line([(W / 2 - 80, yy + 30), (W / 2 + 80, yy + 30)], fill=ORANGE, width=8)
    centered(d, yy + 74, s["label"], BOLD, 54, WHITE, W - 220, 16, 38)
    if s.get("foot"):
        centered(d, H - 330, s["foot"], BODY, 36, TEAL_SOFT, W - 240, 12, 28)
    footer(d, i, n, True)
    return im


def table(s, i, n):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=TEAL)
    y = 90
    if s.get("title"):
        fo, lines, lh = layout(d, s["title"], DISPLAY, 74, W - 144, 260, gap=14, min_size=46)
        y = draw_lines(d, 72, y, lines, fo, INK, lh) + 30
    head = s.get("head") or []
    rows = s["rows"]
    ncol = max([len(head)] + [len(r) for r in rows])
    x0, x1 = 56, W - 56
    colw = (x1 - x0) / ncol
    rh = min(150, int((H - y - 260) / max(1, len(rows) + (1 if head else 0))))
    if head:
        for j, htxt in enumerate(head):
            fo = f(BOLD, 38)
            d.text((x0 + colw * j + (colw - d.textlength(htxt, font=fo)) / 2, y + 22), htxt, font=fo, fill=MUTED)
        y += 80
        d.line([(x0, y - 8), (x1, y - 8)], fill=TEAL, width=4)
    for k, row in enumerate(rows):
        emph = s.get("mark") is not None and k == s.get("mark")
        if emph:
            d.rounded_rectangle([x0 - 12, y - 6, x1 + 12, y + rh - 22], 26, fill=ORANGE_SOFT)
        for j, cell in enumerate(row):
            first = j == 0
            fo, cl, clh = layout(d, str(cell), BOLD if first or emph else BODY, 44 if first else 40,
                                 colw - 36, rh - 40, gap=6, min_size=26)
            total = len(cl) * clh - 6
            ty = y + (rh - 22 - total) / 2 - 4
            if first:
                draw_lines(d, x0 + 18, ty, cl, fo, INK, clh)
            else:
                for line in cl:
                    d.text((x0 + colw * j + (colw - d.textlength(line, font=fo)) / 2, ty), line,
                           font=fo, fill=ORANGE if emph else INK)
                    ty += clh
        if not emph:
            d.line([(x0, y + rh - 22), (x1, y + rh - 22)], fill=LINE, width=2)
        y += rh
    if s.get("note"):
        fo, nl, nlh = layout(d, s["note"], BODY, 32, W - 200, 150, gap=10, min_size=24)
        draw_lines(d, 72, H - 190, nl, fo, MUTED, nlh)
    footer(d, i, n)
    return im


def compare(s, i, n):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=TEAL)
    y = 90
    fo, lines, lh = layout(d, s["title"], DISPLAY, 74, W - 144, 240, gap=14, min_size=46)
    y = draw_lines(d, 72, y, lines, fo, INK, lh) + 36
    bw = (W - 56 * 2 - 28) / 2
    cols = [s["left"], s["right"]]
    # 내용 높이를 재서 상자 높이를 정한다(남는 공간은 위아래로 나눠 가운데 정렬)
    measured = []
    for box in cols:
        items = []
        hsum = 0
        for it in box["items"]:
            item_fo, il, ilh = layout(d, it, BODY, 44, bw - 84, 300, gap=10, min_size=26)
            items.append((item_fo, il, ilh))
            hsum += len(il) * ilh + 26
        measured.append((items, hsum))
    ch = max(m[1] for m in measured)
    bh = min(126 + ch + 40, H - y - 190 - (60 if s.get("foot") else 0))
    area = H - y - 190 - (60 if s.get("foot") else 0)
    top = y + max(0, min(40, (area - bh) / 2))
    for side, (x, fill_, ink) in enumerate([(56, WHITE, INK), (56 + bw + 28, TEAL, WHITE)]):
        box = cols[side]
        d.rounded_rectangle([x, top, x + bw, top + bh], 34, fill=fill_, outline=LINE if side == 0 else None, width=3)
        hf = f(BOLD, 48)
        d.text((x + (bw - d.textlength(box["h"], font=hf)) / 2, top + 34), box["h"], font=hf,
               fill=TEAL if side == 0 else ORANGE_SOFT)
        d.line([(x + 40, top + 118), (x + bw - 40, top + 118)], fill=LINE if side == 0 else (14, 110, 98), width=3)
        items, hsum = measured[side]
        yy = top + 150 + max(0, (bh - 150 - hsum) / 2)
        for item_fo, il, ilh in items:
            d.ellipse([x + 34, yy + 12, x + 48, yy + 26], fill=ORANGE if side == 1 else TEAL)
            yy = draw_lines(d, x + 62, yy, il, item_fo, ink, ilh) + 26
    if s.get("foot"):
        centered(d, top + bh + 40, s["foot"], BODY, 34, MUTED, W - 200, 10, 26)
    footer(d, i, n)
    return im


def check(s, i, n):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=TEAL)
    y = 90
    fo, lines, lh = layout(d, s["title"], DISPLAY, 76, W - 144, 260, gap=14, min_size=46)
    y = draw_lines(d, 72, y, lines, fo, INK, lh) + 34
    items = s["items"]
    gap = 22
    avail = H - y - 180
    hh = int((avail - gap * (len(items) - 1)) / len(items))
    for k, (h, b) in enumerate(items):
        top = y + k * (hh + gap)
        d.rounded_rectangle([56, top, W - 56, top + hh], 30, fill=WHITE, outline=LINE, width=3)
        d.ellipse([88, top + hh / 2 - 30, 148, top + hh / 2 + 30], fill=TEAL)
        d.text((104, top + hh / 2 - 26), str(k + 1), font=f(BOLD, 40), fill=WHITE)
        hfo, hl, hlh = layout(d, h, BOLD, 46, W - 300, 120, gap=8, min_size=30)
        bfo, bl, blh = layout(d, b, BODY, 36, W - 300, hh - 90 - len(hl) * hlh, gap=8, min_size=24)
        ty = top + (hh - (len(hl) * hlh + 8 + len(bl) * blh - 8)) / 2
        ty = draw_lines(d, 186, ty, hl, hfo, INK, hlh)
        draw_lines(d, 186, ty + 8, bl, bfo, MUTED, blh)
    footer(d, i, n)
    return im


def cta(s, i, n):
    im = Image.new("RGB", (W, H), TEAL); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 16], fill=ORANGE)
    fo, lines, lh = layout(d, s["title"], DISPLAY, 92, W - 200, 400, gap=22, min_size=56)
    th = len(lines) * lh
    sub_fo, sub_l, sub_lh = (None, [], 0)
    if s.get("sub"):
        sub_fo, sub_l, sub_lh = layout(d, s["sub"], BODY, 44, W - 260, 260, gap=14, min_size=32)
    block = th + (40 + len(sub_l) * sub_lh if sub_l else 0) + 70 + 130 + (70 + 46 if s.get("foot") else 0)
    y = max(180, (H - 60 - block) / 2)
    for line in lines:
        d.text(((W - d.textlength(line, font=fo)) / 2, y), line, font=fo, fill=WHITE)
        y += lh
    if sub_l:
        y = draw_lines(d, W / 2, y + 40, sub_l, sub_fo, TEAL_SOFT, sub_lh, center=True)
    bt = s.get("button", "cardealor.com")
    bf = f(DISPLAY, 54)
    bw_ = d.textlength(bt, font=bf)
    by = y + 70
    d.rounded_rectangle([(W - bw_) / 2 - 62, by, (W + bw_) / 2 + 62, by + 130], 65, fill=ORANGE)
    d.text(((W - bw_) / 2, by + 30), bt, font=bf, fill=WHITE)
    if s.get("foot"):
        fo2, fl, flh = layout(d, s["foot"], BODY, 34, W - 240, 120, gap=12, min_size=26)
        draw_lines(d, W / 2, by + 186, fl, fo2, (170, 195, 190), flh, center=True)
    footer(d, i, n, True)
    return im


CARDS = dict(hook=hook, info=info, big=big, table=table, compare=compare, check=check, cta=cta)


def main():
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for i, card in enumerate(data, 1):
        kind = card["type"]
        if kind not in CARDS:
            raise SystemExit(f"unknown card type: {kind}")
        im = CARDS[kind](card, i, len(data))
        im.convert("RGB").save(f"{out}/{i:02d}.jpg", quality=93)
    print("done", len(data), "->", out)


if __name__ == "__main__":
    main()
