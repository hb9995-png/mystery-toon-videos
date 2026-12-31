"""예비부부툰 추가 소품 (dogs.py 는 고치지 않는다). from extra import * 로 쓴다."""
from kit import *


def tears(x, y, s=1.0):
    """char(x, y, s) 의 눈 아래로 흐르는 눈물. x, y 는 char 에 넣은 값 그대로."""
    out = ''
    for k in (-1, 1):
        ex = x + k * 48 * s; ey = y + 26 * s
        out += (f'<path d="M{ex - 12 * s} {ey} q {-6 * s} {60 * s} {4 * s} {120 * s} h {16 * s} q {-4 * s} {-60 * s} {8 * s} {-120 * s} z" '
                f'fill="#A9DEFF" stroke="{INK}" stroke-width="3.5" opacity=".95"/>')
    return out


def phone(x, y, w=300, h=520, screen='#DCE9F6', inner=''):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * .12}" fill="#3A3542" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x + 16}" y="{y + 40}" width="{w - 32}" height="{h - 80}" rx="18" fill="{screen}"/>' + inner)


def paper(x, y, w, h, title='', rows=(), size=40, rot=0, title_col=None):
    """견적서·명단 같은 종이. rows: [(왼쪽 글, 오른쪽 글, 색)]"""
    s = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    if title:
        s += T(x + w / 2, y + 66, title, size + 8, 'j', title_col or INK)
        s += f'<path d="M{x + 30} {y + 92} H {x + w - 30}" stroke="#E3D6D6" stroke-width="4"/>'
    for i, (a, b, c) in enumerate(rows):
        yy = y + 150 + i * size * 1.45
        s += T(x + 36, yy, a, size, 'g', c or INK, 'start') + T(x + w - 36, yy, b, size, 'g', c or INK, 'end')
    return s + '</g>'


def chandelier(x, y, s=1.0):
    out = f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="4">'
    out += '<path d="M0 -200 V -40" />'
    out += '<path d="M-120 0 Q 0 60 120 0" fill="none"/><path d="M-70 -30 Q 0 10 70 -30" fill="none"/>'
    for dx in (-120, -60, 0, 60, 120):
        dy = 0 if abs(dx) == 120 else 22 - abs(dx) * .1
        out += f'<rect x="{dx - 9}" y="{dy - 30}" width="18" height="30" fill="#FFF8DA"/><path d="M{dx} {dy - 30} q -9 -16 0 -30 q 9 14 0 30" fill="#FFD36A"/>'
        out += f'<path d="M{dx} {dy} v 26" /><circle cx="{dx}" cy="{dy + 34}" r="8" fill="#CFE9FF"/>'
    return out + '</g>'


def notebook(x, y, w=300, h=220, title='', rot=-6):
    s = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#F6E3A8" stroke="{INK}" stroke-width="5"/>'
    s += f'<rect x="{x + 22}" y="{y + 22}" width="{w - 44}" height="{h - 44}" rx="8" fill="#FFFBEA" stroke="{INK}" stroke-width="3"/>'
    if title: s += T(x + w / 2, y + h / 2 + 18, title, 46, 'j', '#8A5A3A')
    return s + '</g>'


def chicken_box(x, y, w=360):
    h = w * .5
    s = f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#F2C66B"/>'
    for i in range(4):
        cx = x + w * (.2 + .2 * i); cy = y + 10
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="{w * .12}" ry="{w * .09}" fill="#C9772E" transform="rotate({(-1) ** i * 18} {cx} {cy})"/>'
        s += f'<path d="M{cx + w * .08} {cy - w * .03} l {w * .07} {-w * .07}" stroke-width="10" stroke="#FFF3D9"/>'
    s += '</g>'
    return s + T(x + w / 2, y + h * .72, '치킨', w * .16, 'j', '#8A4A1E')


def vs_badge(x, y, r=78):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ROSE}" stroke="{INK}" stroke-width="6"/>'
            + T(x, y + r * .36, 'VS', r * .95, 'j', '#fff'))


def page_bg(col=BG):
    return f'<rect width="1080" height="1350" fill="{col}"/>'


def fridge(x, y, w=260, h=460, col='#E8EEF3'):
    """양문형 냉장고."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{col}"/>'
            f'<path d="M{x + w / 2} {y + 10} V {y + h - 10}" /><rect x="{x + w / 2 - 26}" y="{y + h * .3}" width="10" height="{h * .25}" rx="5" fill="#B9C3CC"/>'
            f'<rect x="{x + w / 2 + 16}" y="{y + h * .3}" width="10" height="{h * .25}" rx="5" fill="#B9C3CC"/></g>')


def washer(x, y, w=240, col='#F3F5F7'):
    """드럼 세탁기."""
    return (f'<g stroke="{INK}" stroke-width="5"><rect x="{x}" y="{y}" width="{w}" height="{w * 1.15}" rx="20" fill="{col}"/>'
            f'<path d="M{x} {y + w * .22} H {x + w}"/><circle cx="{x + w / 2}" cy="{y + w * .7}" r="{w * .3}" fill="#BFE3F5"/>'
            f'<circle cx="{x + w * .8}" cy="{y + w * .11}" r="{w * .05}" fill="{ROSE}"/></g>')


def tape(x, y, length=420):
    """줄자: (x, y) 에 몸통, 오른쪽으로 길이만큼 테이프."""
    s = f'<g stroke="{INK}" stroke-width="5"><rect x="{x}" y="{y - 14}" width="{length}" height="28" fill="#FFD84D"/>'
    for i in range(1, int(length / 30)):
        s += f'<path d="M{x + i * 30} {y - 14} v {14 if i % 2 else 22}" stroke-width="3"/>'
    return s + f'<rect x="{x - 90}" y="{y - 60}" width="110" height="120" rx="26" fill="{ROSE}"/><circle cx="{x - 35}" cy="{y}" r="22" fill="#fff"/></g>'


def calendar(x, y, w=300, mark=(), title=''):
    """달력 한 장. mark: 동그라미 칠 칸 번호(0~27)."""
    s = f'<g stroke="{INK}" stroke-width="5"><rect x="{x}" y="{y}" width="{w}" height="{w}" rx="18" fill="#fff"/><path d="M{x} {y + w * .22} H {x + w}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{w * .22}" rx="18" fill="{ROSE}"/></g>' + T(x + w / 2, y + w * .16, title, w * .12, 'j', '#fff')
    cw = w / 7
    for i in range(28):
        cx = x + cw * (i % 7) + cw / 2; cy = y + w * .22 + cw * .7 + (i // 7) * cw * .95
        s += f'<circle cx="{cx}" cy="{cy}" r="{cw * .12}" fill="#D9CCCC"/>'
        if i in mark: s += f'<circle cx="{cx}" cy="{cy}" r="{cw * .38}" fill="none" stroke="{ROSE}" stroke-width="5"/>'
    return s


def box(x, y, w=200, h=150, label=''):
    """택배 상자."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#D9A86C"/>'
            f'<path d="M{x + w / 2 - 20} {y} v {h * .35} h 40 v {-h * .35}" fill="#C8955A"/></g>' + (T(x + w / 2, y + h * .78, label, h * .2, 'j', '#6A4A2A') if label else ''))


def door(x, y, w=230, h=520):
    """현관문."""
    return (f'<g stroke="{INK}" stroke-width="6"><rect x="{x - 20}" y="{y - 20}" width="{w + 40}" height="{h + 20}" fill="#C7A47A"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8C6A4E"/><circle cx="{x + w - 30}" cy="{y + h * .55}" r="12" fill="#FFD36A"/></g>')


def mic(x, y, s=1.0):
    """손 마이크. (x, y) 가 머리 중심."""
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-20)" stroke="{INK}" stroke-width="5">'
            f'<rect x="-14" y="20" width="28" height="120" rx="12" fill="#3A3542"/>'
            f'<circle cx="0" cy="0" r="34" fill="#C9CED6"/><path d="M-24 -10 H 24 M -28 6 H 28" stroke-width="3"/></g>')


def note(x, y, s=1.0, col='#E06C7A'):
    """음표 하나."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="4">'
            f'<ellipse cx="0" cy="0" rx="22" ry="16" fill="{col}" transform="rotate(-20)"/>'
            f'<path d="M18 -6 V -80 q 26 10 30 36" fill="none" stroke-width="6"/></g>')


def curtain(x, y, w=420, h=640, opened=False, col='#F4C6D0'):
    """피팅룸 커튼. opened=True 면 양옆으로 젖혀진 모양."""
    s = f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="{x - 20}" y="{y - 24}" width="{w + 40}" height="24" rx="10" fill="#C9A26A"/>'
    if opened:
        for sx, d in ((x, 1), (x + w, -1)):
            s += f'<path d="M{sx} {y} q {d * 90} {h * .45} {d * 30} {h} h {d * 60} q {d * 10} {-h * .6} {d * 50} {-h} z" fill="{col}"/>'
    else:
        n = 6; cw = w / n
        for i in range(n):
            s += f'<path d="M{x + i * cw} {y} q {cw * .5} {h * .5} 0 {h} h {cw} q {-cw * .5} {-h * .5} 0 {-h} z" fill="{col}"/>'
    return s + '</g>'


def mirror(x, y, w=260, h=520):
    """전신 거울."""
    return (f'<g stroke="{INK}" stroke-width="6"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w / 2}" fill="#E7C98A"/>'
            f'<rect x="{x + 18}" y="{y + 18}" width="{w - 36}" height="{h - 36}" rx="{w / 2 - 18}" fill="#DDEFF7"/></g>'
            f'<path d="M{x + w * .3} {y + h * .2} l {w * .25} {-w * .12} M {x + w * .3} {y + h * .3} l {w * .35} {-w * .17}" stroke="#fff" stroke-width="8" stroke-linecap="round"/>')


def dress_rack(x, y, w=520, n=5):
    """드레스 걸린 행거."""
    s = f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><path d="M{x} {y} H {x + w}" stroke-width="8"/>'
    s += f'<path d="M{x + 10} {y} V {y + 420} M {x + w - 10} {y} V {y + 420}" stroke-width="7"/>'
    gap = (w - 60) / max(1, n - 1)
    for i in range(n):
        cx = x + 30 + i * gap
        s += f'<path d="M{cx} {y} v 18"/><path d="M{cx - 22} {y + 20} h 44 l 34 260 h -112 z" fill="#FFFFFF"/>'
        s += f'<path d="M{cx - 22} {y + 70} h 44" stroke="#E7D7DA" stroke-width="4"/>'
    return s + '</g>'


def sofa(x, y, w=520, col='#B7C4D9'):
    """2인용 소파. (x, y) 는 등받이 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="6" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="170" rx="40" fill="{col}"/>'
            f'<rect x="{x - 30}" y="{y + 90}" width="{w + 60}" height="140" rx="40" fill="{col}"/>'
            f'<rect x="{x + 30}" y="{y + 110}" width="{w / 2 - 40}" height="70" rx="24" fill="#fff" fill-opacity=".35"/>'
            f'<rect x="{x + w / 2 + 10}" y="{y + 110}" width="{w / 2 - 40}" height="70" rx="24" fill="#fff" fill-opacity=".35"/>'
            f'<rect x="{x}" y="{y + 230}" width="26" height="40" fill="#8C6A4E"/><rect x="{x + w - 26}" y="{y + 230}" width="26" height="40" fill="#8C6A4E"/></g>')


def plant(x, y, s=1.0):
    """화분. (x, y) 는 화분 아래 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M0 -120 q -70 -40 -60 -130 q 50 30 60 130 z M0 -120 q 70 -50 70 -150 q -60 20 -70 150 z M0 -120 q -10 -80 10 -170 q 30 80 -10 170 z" fill="#7FC58F"/>'
            f'<path d="M-60 -120 h 120 l -20 120 h -80 z" fill="#E59A6B"/></g>')


def lamp(x, y, warm=True):
    """천장 펜던트 조명. (x, y) 는 갓 위 가운데."""
    glow = '#FFE6A3' if warm else '#F4FAFF'
    return (f'<circle cx="{x}" cy="{y + 110}" r="170" fill="{glow}" fill-opacity=".55"/>'
            f'<g stroke="{INK}" stroke-width="5"><path d="M{x} {y - 200} V {y}"/><path d="M{x - 80} {y + 80} L {x - 30} {y} H {x + 30} L {x + 80} {y + 80} Z" fill="{"#F5B860" if warm else "#DCE6F2"}"/>'
            f'<circle cx="{x}" cy="{y + 92}" r="18" fill="{glow}"/></g>')


def camera(x, y, s=1.0, tripod=True):
    """삼각대 위 카메라. (x, y) 는 카메라 몸체 가운데."""
    t = ''
    if tripod:
        t = (f'<path d="M0 60 L -90 380 M0 60 L 90 380 M0 60 L 0 380" stroke-width="8" fill="none"/>')
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">' + t +
            f'<rect x="-110" y="-70" width="220" height="140" rx="22" fill="#4A4652"/>'
            f'<rect x="-60" y="-96" width="70" height="30" rx="8" fill="#4A4652"/>'
            f'<circle cx="0" cy="0" r="52" fill="#2E2B35"/><circle cx="0" cy="0" r="32" fill="#7FA9D9"/>'
            f'<circle cx="-10" cy="-10" r="9" fill="#fff" stroke="none"/><circle cx="78" cy="-44" r="10" fill="#FFD36A"/></g>')


def frame(x, y, w=260, h=200, inner='', col='#C99A6B'):
    """벽 액자. inner 는 액자 안 그림."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x + 18}" y="{y + 18}" width="{w - 36}" height="{h - 36}" fill="#FFF8EE" stroke="{INK}" stroke-width="3"/>' + inner)


def friend(kind, x, y, s=1.0, mood='happy', arms=(8, -8), flip=False):
    """신부 친구들(조연). kind: 'f1' 크림 푸들·민트 니트, 'f2' 회색 푸들·노란 티. char() 와 같은 좌표계."""
    if kind == 'f1':
        h = poodle_head(mood, col='#F4E3C3', ear='#E2C99C')
        b = body(180, 160, '#9ED9C6', None, legcol='#7FBFAB', arm_l=arms[0], arm_r=arms[1], paw='#F4E3C3',
                 over=f'<path d="M-50 2 Q 0 40 50 2" fill="none" stroke-width="4"/>')
    else:
        h = poodle_head(mood, col='#A7A3AE', ear='#8A8592')
        b = body(180, 160, '#FFD86A', None, legcol='#E9BE4A', arm_l=arms[0], arm_r=arms[1], paw='#A7A3AE',
                 over=f'<circle cx="0" cy="80" r="22" fill="#FF9FB0" stroke-width="3"/>')
    fx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({fx} {s})">'
            f'<g transform="translate(0 105)">{b}</g><g transform="scale(1.2)">{h}</g></g>')


def invite_card(x, y, w=300, rot=0):
    """청첩장 한 장: 봉투 위 카드 (x, y 는 왼쪽 위)."""
    h = w * .7
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#FFF8F0"/>'
            f'<path d="M{x} {y} L {x + w / 2} {y + h * .55} L {x + w} {y}" fill="#F6E3E6"/>'
            f'<circle cx="{x + w / 2}" cy="{y + h * .55}" r="{w * .07}" fill="{ROSE}"/></g>')


def cafe_table(y=880, x0=110, x1=970):
    """식당 긴 탁자 + 접시·컵."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="56" rx="18" fill="#E9C9A4"/>'
         f'<rect x="{x0 + 50}" y="{y + 56}" width="28" height="120" fill="#C9A07A"/><rect x="{x1 - 78}" y="{y + 56}" width="28" height="120" fill="#C9A07A"/>')
    for cx in range(x0 + 120, x1 - 60, 230):
        s += f'<ellipse cx="{cx}" cy="{y + 6}" rx="70" ry="18" fill="#fff"/>'
        s += f'<rect x="{cx + 80}" y="{y - 56}" width="40" height="58" rx="8" fill="#CDEBF7"/>'
    return s + '</g>'


def memo_card(x, y, w=260, h=180, lines=(), rot=-4):
    """작은 메모 쪽지(줄글)."""
    s = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFF7B8" stroke="{INK}" stroke-width="5"/>'
    for i, t in enumerate(lines):
        s += T(x + 24, y + 54 + i * 46, t, 36, 'g', INK, 'start')
    return s + '</g>'


def cart(x, y, s=1.0, full=True):
    """장보기 카트. (x, y) 는 바구니 왼쪽 위. full=True 면 물건이 쌓여 있다."""
    w, h = 360 * s, 220 * s
    st = ''
    if full:
        cols = ['#F08A6A', '#9CCB7E', '#F2C66B', '#96B4EE', '#C59BE6', '#FFB3C1']
        for i in range(6):
            bx = x + 20 * s + (i % 3) * 110 * s; by = y - 70 * s - (i // 3) * 80 * s
            st += f'<rect x="{bx}" y="{by}" width="{100 * s}" height="{90 * s}" rx="{10 * s}" fill="{cols[i]}" stroke="{INK}" stroke-width="4"/>'
    return (st + f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round" fill="none">'
            f'<path d="M{x} {y} H {x + w} L {x + w - 30 * s} {y + h} H {x + 30 * s} Z" fill="#DDE6EE"/>'
            + ''.join(f'<path d="M{x + w * k / 5} {y} L {x + 30 * s + (w - 60 * s) * k / 5} {y + h}" stroke-width="3"/>' for k in range(1, 5))
            + f'<path d="M{x + w} {y} l {50 * s} {-60 * s} h {40 * s}" stroke-width="8"/>'
            f'<path d="M{x + 40 * s} {y + h} V {y + h + 60 * s} H {x + w - 40 * s} V {y + h}" stroke-width="6"/></g>'
            f'<circle cx="{x + 60 * s}" cy="{y + h + 80 * s}" r="{20 * s}" fill="#3A3542"/><circle cx="{x + w - 60 * s}" cy="{y + h + 80 * s}" r="{20 * s}" fill="#3A3542"/>')


def towels(x, y, cols=('#FFB3C1', '#96B4EE', '#9CCB7E', '#F2C66B', '#C59BE6'), w=240):
    """개어 놓은 수건 더미. (x, y) 는 맨 아래 수건 왼쪽 아래."""
    s = ''
    for i, c in enumerate(cols):
        yy = y - (i + 1) * 54
        s += f'<rect x="{x + (i % 2) * 10}" y="{yy}" width="{w}" height="54" rx="20" fill="{c}" stroke="{INK}" stroke-width="4"/>'
    return s


def pan(x, y, s=1.0, rot=0):
    """프라이팬. (x, y) 는 팬 가운데."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5">'
            f'<rect x="80" y="-14" width="170" height="28" rx="14" fill="#6B4A3A"/>'
            f'<circle cx="0" cy="0" r="95" fill="#4A4552"/><circle cx="0" cy="0" r="70" fill="#5E5868" stroke-width="3"/></g>')


def receipt(x, y, w=200, h=600):
    """길게 늘어진 영수증. (x, y) 는 위 가운데."""
    s = f'<path d="M{x - w / 2} {y} H {x + w / 2} V {y + h} ' + ''.join(f'l {-w / 10} 20 l {-w / 10} -20 ' for _ in range(5)) + f'Z" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    for i in range(int((h - 60) / 46)):
        yy = y + 50 + i * 46
        s += f'<path d="M{x - w / 2 + 24} {yy} h {w * .45}" stroke="#C9BDBD" stroke-width="6" stroke-linecap="round"/><path d="M{x + w / 2 - 24} {yy} h {-w * .2}" stroke="#C9BDBD" stroke-width="6" stroke-linecap="round"/>'
    return s


def lake(y=760, col='#9CCBE8'):
    """호수 물결 배경. y 는 수면."""
    s = f'<rect x="70" y="{y}" width="940" height="600" fill="{col}"/>'
    for i in range(5):
        yy = y + 50 + i * 70
        for k in range(4):
            xx = 120 + k * 240 + (i % 2) * 110
            s += f'<path d="M{xx} {yy} q 30 -18 60 0 t 60 0" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>'
    return s


def dock(x0, x1, y):
    """나무 선착장(물가 데크)."""
    s = f'<g stroke="{INK}" stroke-width="5"><rect x="{x0}" y="{y}" width="{x1 - x0}" height="60" fill="#C9A07A"/>'
    for xx in range(int(x0) + 80, int(x1), 160):
        s += f'<rect x="{xx}" y="{y + 60}" width="26" height="200" fill="#A9825E"/>'
    return s + '</g>'


def rod(x, y, dx=300, dy=-260, line=380):
    """낚싯대: (x, y) 손잡이에서 (x+dx, y+dy) 끝, 거기서 줄이 line 만큼 아래로."""
    ex, ey = x + dx, y + dy
    return (f'<path d="M{x} {y} L {ex} {ey}" stroke="#6A4A2A" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{ex} {ey} V {ey + line}" stroke="#555" stroke-width="2.5"/>'
            f'<circle cx="{ex}" cy="{ey + line}" r="12" fill="{ROSE}" stroke="{INK}" stroke-width="3"/>')


def fish(x, y, s=1.0, col='#F2A65A', rot=0):
    """물고기 한 마리. (x, y) 가운데."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M70 0 L 120 -40 L 120 40 Z" fill="{col}"/><ellipse cx="0" cy="0" rx="85" ry="48" fill="{col}"/>'
            f'<circle cx="-45" cy="-10" r="9" fill="{INK}"/><path d="M-10 -40 q 20 40 0 80" fill="none" stroke-width="3"/></g>')


def window(x, y, w=380, h=420, curtain_=False, sun=True):
    """창문. 햇빛 들어오는 창 (커튼 없이)."""
    s = ''
    if sun:
        s += f'<path d="M{x} {y + h} L {x - 120} {y + h + 500} L {x + w + 260} {y + h + 500} L {x + w} {y + h} Z" fill="#FFF2B8" opacity=".55"/>'
    s += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#CFE9FF" stroke="{INK}" stroke-width="6"/>'
          f'<path d="M{x + w / 2} {y} V {y + h} M {x} {y + h / 2} H {x + w}" stroke="{INK}" stroke-width="5"/>')
    if sun:
        s += f'<circle cx="{x + w * .72}" cy="{y + h * .28}" r="48" fill="#FFD36A" stroke="{INK}" stroke-width="4"/>'
    return s


def ring(x, y, s=1.0, gem=True, rot=0):
    """반지 한 개. (x, y) 가운데."""
    out = (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
           f'<ellipse cx="0" cy="0" rx="60" ry="48" fill="none" stroke="#E8C46A" stroke-width="18"/>'
           f'<ellipse cx="0" cy="0" rx="60" ry="48" fill="none" stroke-width="3"/><ellipse cx="0" cy="0" rx="42" ry="30" fill="none" stroke-width="3"/>')
    if gem:
        out += '<path d="M-22 -50 L 0 -78 L 22 -50 L 0 -36 Z" fill="#DDF3FF"/><path d="M-22 -50 H 22" stroke-width="3"/>'
    return out + '</g>'


def ring_box(x, y, s=1.0, rings=True):
    """뚜껑 열린 반지 상자. (x, y) 는 상자 아래 가운데."""
    out = (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="6" stroke-linejoin="round">'
           f'<path d="M-130 -150 L -110 -290 H 110 L 130 -150 Z" fill="{ROSE}"/>'
           f'<rect x="-140" y="-150" width="280" height="150" rx="18" fill="{ROSE}"/>'
           f'<rect x="-110" y="-140" width="220" height="80" rx="30" fill="#FFF0F3"/></g>')
    if rings:
        out += ring(x - 48 * s, y - 120 * s, .55 * s, True) + ring(x + 48 * s, y - 120 * s, .55 * s, False)
    return out


def showcase(y=760, x0=90, x1=990):
    """보석 진열장: 유리 위에 반지들."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="320" fill="#E9DDF5"/>'
         f'<rect x="{x0}" y="{y - 140}" width="{x1 - x0}" height="140" fill="#EAF7FF" opacity=".85"/>'
         f'<path d="M{x0} {y - 140} H {x1}" stroke-width="5"/></g>')
    for i, cx in enumerate(range(x0 + 90, x1 - 40, 150)):
        s += ring(cx, y - 60, .5, i % 2 == 0)
    return s


def clerk(x, y, s=1.0, mood='happy', arms=(8, -8), flip=False):
    """매장 직원(조연): 회갈색 푸들, 남색 조끼 + 이름표."""
    h = poodle_head(mood, col='#D8C2A8', ear='#BFA283')
    b = body(180, 160, '#FFFFFF', None, legcol='#4A5578', arm_l=arms[0], arm_r=arms[1], paw='#D8C2A8',
             over=f'<path d="M-90 20 L -40 160 H 40 L 90 20" fill="#4A5578"/><rect x="34" y="50" width="40" height="24" rx="6" fill="#FFD86A" stroke-width="3"/>')
    fx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({fx} {s})">'
            f'<g transform="translate(0 105)">{b}</g><g transform="scale(1.2)">{h}</g></g>')


def food_box(x, y, w=200, h=110, col='#F07B5A', lid='#9CCB7E'):
    """반찬통 하나. (x, y) 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y + 26}" width="{w}" height="{h - 26}" rx="14" fill="#F6FBFF"/>'
            f'<rect x="{x + 12}" y="{y + 40}" width="{w - 24}" height="{h - 60}" rx="10" fill="{col}" stroke-width="3"/>'
            f'<rect x="{x - 8}" y="{y}" width="{w + 16}" height="34" rx="12" fill="{lid}"/></g>')


def food_stack(x, y, n=3):
    """반찬통 탑. (x, y) 는 맨 아래 통의 왼쪽 아래."""
    cols = [('#F07B5A', '#9CCB7E'), ('#F2C66B', '#96B4EE'), ('#9CCB7E', '#FFB3C1'), ('#C0392B', '#F2C66B')]
    return ''.join(food_box(x + (i % 2) * 10, y - 110 * (i + 1), 200, 110, *cols[i % 4]) for i in range(n))


def suitcase(x, y, w=200, h=280, col='#96B4EE', open_=False):
    """여행 가방. (x, y) 왼쪽 위."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<path d="M{x + w * .35} {y} v -40 h {w * .3} v 40" fill="none" stroke-width="8"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{col}"/>'
         f'<path d="M{x + w * .3} {y + 20} V {y + h - 20} M {x + w * .7} {y + 20} V {y + h - 20}" stroke-width="4"/>'
         f'<circle cx="{x + 30}" cy="{y + h + 14}" r="14" fill="#555"/><circle cx="{x + w - 30}" cy="{y + h + 14}" r="14" fill="#555"/></g>')
    return s


def palm(x, y, s=1.0):
    """야자수. (x, y) 밑동."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-18 0 Q -30 -200 20 -400 L 44 -396 Q 0 -200 18 0 Z" fill="#C9A07A"/>'
            + ''.join(f'<path transform="translate(32 -400) rotate({a})" d="M0 0 Q 90 -60 190 10 Q 90 -20 0 0 Z" fill="#7CBF6A"/>' for a in (-170, -120, -60, -10, 30, 200))
            + '</g>')


def sea(y=760, col='#8FD3E8', sand='#F6E2B3'):
    """바다와 모래사장. 패널 안 70~1010."""
    return (f'<rect x="70" y="{y}" width="940" height="160" fill="{col}"/>'
            + ''.join(f'<path d="M{x} {y + 50} q 30 -20 60 0" fill="none" stroke="#fff" stroke-width="6"/>' for x in (130, 380, 640, 880))
            + f'<rect x="70" y="{y + 160}" width="940" height="500" fill="{sand}"/><path d="M70 {y + 160} H 1010" stroke="{INK}" stroke-width="5"/>')


def plane(x, y, s=1.0):
    """비행기. (x, y) 가운데, 오른쪽으로 날아감."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-20 0 L -80 -90 H -40 L 40 0 Z" fill="#B9C9E8"/><path d="M-20 0 L -80 90 H -40 L 40 0 Z" fill="#B9C9E8"/>'
            f'<path d="M-160 -26 H 140 Q 190 0 140 26 H -160 L -190 -60 H -150 Z" fill="#fff"/>'
            f'<path d="M120 -10 h 20" stroke-width="4"/>'
            + ''.join(f'<circle cx="{cx}" cy="-4" r="7" fill="#96B4EE" stroke-width="3"/>' for cx in (-90, -50, -10, 30, 70)) + '</g>')


def tailor(x, y, s=1.0, mood='happy', arms=(8, -8), flip=False):
    """양복점 재단사(조연): 밤색 푸들, 회색 셔츠 + 버건디 조끼 + 목에 건 줄자."""
    h = poodle_head(mood, col='#8E6A55', ear='#6F5040')
    b = body(180, 160, '#D9DCE3', None, legcol='#5A4A52', arm_l=arms[0], arm_r=arms[1], paw='#8E6A55',
             over=(f'<path d="M-90 20 L -40 160 H 40 L 90 20" fill="#8C3B4A"/>'
                   f'<path d="M-40 -2 Q -46 80 -30 150 M 40 -2 Q 46 80 30 150" fill="none" stroke="#F2C66B" stroke-width="14"/>'
                   f'<path d="M-40 -2 Q -46 80 -30 150 M 40 -2 Q 46 80 30 150" fill="none" stroke-width="2"/>'))
    fx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({fx} {s})">'
            f'<g transform="translate(0 105)">{b}</g><g transform="scale(1.2)">{h}</g></g>')


def sparkle(x, y, s=1.0, col='#FFD86A'):
    """반짝이 별."""
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 Q 6 -6 40 0 Q 6 6 0 40 Q -6 6 -40 0 Q -6 -6 0 -40 Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')


def suit_rack(x, y, w=520, cols=('#3B4A7A', '#555A66', '#2F3550', '#7A6B5A', '#3B4A7A')):
    """정장 걸린 행거."""
    n = len(cols)
    s = f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><path d="M{x} {y} H {x + w}" stroke-width="8"/>'
    s += f'<path d="M{x + 10} {y} V {y + 420} M {x + w - 10} {y} V {y + 420}" stroke-width="7"/>'
    gap = (w - 80) / max(1, n - 1)
    for i, c in enumerate(cols):
        cx = x + 40 + i * gap
        s += (f'<path d="M{cx} {y} v 18"/><path d="M{cx - 40} {y + 30} L {cx} {y + 20} L {cx + 40} {y + 30} L {cx + 44} {y + 220} H {cx - 44} Z" fill="{c}"/>'
              f'<path d="M{cx - 14} {y + 24} L {cx} {y + 90} L {cx + 14} {y + 24}" fill="#fff"/>')
    return s + '</g>'


def letter(x, y, w=360, h=260, rot=-5, title='첫 편지'):
    """접힌 자국 있는 손편지. (x, y) 왼쪽 위."""
    s = (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFF8EE"/>'
         f'<path d="M{x} {y + h / 2} H {x + w}" stroke="#E7D7DA" stroke-width="4"/>')
    for i in range(3):
        s += f'<path d="M{x + 40} {y + 120 + i * 44} H {x + w - 40}" stroke="#D9C9C9" stroke-width="4"/>'
    return s + T(x + w / 2, y + 80, title, 46, 'g', ROSE) + '</g>'


def scarf(x, y, s=1.0, col='#E06C7A', stripe='#fff'):
    """char(x, y, s) 목에 두른 목도리. x, y, s 는 char 에 넣은 값 그대로."""
    ny = y + 98 * s
    return (f'<g stroke="{INK}" stroke-width="{4.5}" stroke-linejoin="round">'
            f'<rect x="{x - 80 * s}" y="{ny - 22 * s}" width="{160 * s}" height="{44 * s}" rx="{20 * s}" fill="{col}"/>'
            f'<path d="M{x + 30 * s} {ny + 10 * s} l {10 * s} {110 * s} h {40 * s} l {-4 * s} {-112 * s} z" fill="{col}"/>'
            f'<path d="M{x + 38 * s} {ny + 70 * s} h {36 * s} M {x + 40 * s} {ny + 92 * s} h {36 * s}" stroke="{stripe}" stroke-width="{6 * s}"/></g>')


def scarf_folded(x, y, w=200, col='#E06C7A', stripe='#fff'):
    """개어 놓은 목도리. (x, y) 왼쪽 위."""
    h = w * .45
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{col}"/>'
            f'<path d="M{x + w * .25} {y + 6} V {y + h - 6} M {x + w * .75} {y + 6} V {y + h - 6}" stroke="{stripe}" stroke-width="7"/>'
            + ''.join(f'<path d="M{x + 14 + i * (w - 28) / 5} {y + h} v 22" stroke-width="4"/>' for i in range(6)) + '</g>')


def gift_box(x, y, w=160, h=130, col='#96B4EE', ribbon='#FFD86A'):
    """리본 묶은 선물 상자. (x, y) 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{col}"/>'
            f'<rect x="{x + w / 2 - 14}" y="{y}" width="28" height="{h}" fill="{ribbon}"/>'
            f'<path d="M{x + w / 2} {y} c -50 -50 -70 0 0 0 c 50 -50 70 0 0 0" fill="{ribbon}"/></g>')


def xmas_tree(x, y, s=1.0):
    """크리스마스 나무. (x, y) 는 밑동 가운데."""
    s_ = (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
          f'<rect x="-26" y="-60" width="52" height="60" fill="#9A6B45"/>'
          f'<path d="M-170 -60 L 0 -230 L 170 -60 Z M -140 -180 L 0 -340 L 140 -180 Z M -100 -290 L 0 -430 L 100 -290 Z" fill="#6DB37E"/>'
          f'<path d="M0 -480 l 14 30 32 4 -24 22 6 32 -28 -16 -28 16 6 -32 -24 -22 32 -4 z" fill="#FFD86A"/>')
    for cx, cy, c in ((-80, -90, '#E06C7A'), (60, -110, '#96B4EE'), (-40, -210, '#FFD86A'), (70, -220, '#E06C7A'), (-20, -320, '#96B4EE'), (30, -380, '#E06C7A')):
        s_ += f'<circle cx="{cx}" cy="{cy}" r="16" fill="{c}" stroke-width="3"/>'
    return s_ + '</g>'


def snow(n, area, seed=1):
    import random
    r = random.Random(seed); x0, y0, x1, y1 = area
    return ''.join(f'<circle cx="{r.uniform(x0, x1)}" cy="{r.uniform(y0, y1)}" r="{r.uniform(6, 13)}" fill="#fff" opacity=".9"/>' for _ in range(n))


def arcade(x, y, s=1.0, col='#7C6BD6'):
    """오락실 게임기. (x, y) 는 바닥 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-110 0 V -420 L -90 -470 H 90 L 110 -420 V 0 Z" fill="{col}"/>'
            f'<rect x="-90" y="-440" width="180" height="50" rx="10" fill="#FFD86A"/>'
            f'<rect x="-80" y="-370" width="160" height="130" rx="12" fill="#2E2A3A"/>'
            f'<rect x="-50" y="-330" width="20" height="20" fill="#8FE38F" stroke="none"/><rect x="10" y="-300" width="20" height="20" fill="#FF8FA3" stroke="none"/>'
            f'<rect x="-20" y="-345" width="20" height="20" fill="#96B4EE" stroke="none"/>'
            f'<path d="M-110 -230 H 110 L 130 -180 H -130 Z" fill="#B9AEEA"/>'
            f'<path d="M-60 -205 V -235" stroke-width="6"/><circle cx="-60" cy="-240" r="12" fill="#E06C7A"/>'
            f'<circle cx="30" cy="-205" r="11" fill="#FFD86A"/><circle cx="66" cy="-205" r="11" fill="#8FD3C1"/></g>')


def pixel_note(x, y, s=1.0, col='#7C6BD6'):
    """네모난 8비트 음표."""
    p = 10
    cells = [(0, 4), (1, 4), (0, 5), (1, 5), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 0), (4, 1)]
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + ''.join(f'<rect x="{cx * p}" y="{cy * p}" width="{p}" height="{p}" fill="{col}" stroke="{INK}" stroke-width="2"/>' for cx, cy in cells) + '</g>')


def storm(x, y, s=1.0):
    """먹구름 + 번개(싸운 분위기)."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-120 20 Q -150 -40 -80 -50 Q -60 -110 10 -90 Q 70 -130 100 -60 Q 160 -50 130 20 Z" fill="#8C8899"/>'
            f'<path d="M-10 20 L -40 90 H -5 L -25 150 L 40 60 H 5 L 25 20 Z" fill="#FFD86A"/></g>')


def cabbage(x, y, s=1.0, rot=0, salted=False):
    """배추 한 통(눕힌 모양). (x, y) 는 가운데."""
    leaf = '#C9E59A' if not salted else '#D8E8A8'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-110 0 Q -110 -55 -20 -60 Q 90 -62 120 -20 Q 130 0 120 20 Q 90 62 -20 60 Q -110 55 -110 0 Z" fill="#FFF6DA"/>'
            f'<path d="M10 -60 Q 90 -62 120 -20 Q 130 0 120 20 Q 90 62 10 60 Q 40 0 10 -60 Z" fill="{leaf}"/>'
            f'<path d="M-90 0 H 20 M -70 -25 Q -20 -20 20 -35 M -70 25 Q -20 20 20 35" fill="none" stroke-width="3"/></g>')


def basin(x, y, w=360, col='#E06C7A', fill=None):
    """큰 대야. (x, y) 는 바닥 가운데. fill='kimchi' 면 빨간 김치 속이 담긴다."""
    h = w * .32
    s = f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
    if fill == 'kimchi':
        s += f'<ellipse cx="{x}" cy="{y - h}" rx="{w * .46}" ry="{h * .42}" fill="#D9442E"/>'
        s += ''.join(f'<circle cx="{x + dx * w}" cy="{y - h - 6 + dy}" r="7" fill="#9CCB7E" stroke-width="2"/>' for dx, dy in ((-.2, 4), (.05, -8), (.25, 6), (-.05, 10)))
    s += (f'<path d="M{x - w / 2} {y - h} L {x - w * .38} {y} H {x + w * .38} L {x + w / 2} {y - h} Z" fill="{col}"/>'
          f'<ellipse cx="{x}" cy="{y - h}" rx="{w / 2}" ry="{h * .22}" fill="none" stroke-width="7"/></g>')
    return s


def kimchi_tub(x, y, w=220, h=160, label='', col='#E8F1F7', lid='#E06C7A', size=34):
    """김치통. (x, y) 는 왼쪽 위."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x}" y="{y + 26}" width="{w}" height="{h - 26}" rx="16" fill="{col}"/>'
         f'<rect x="{x + 10}" y="{y + h * .45}" width="{w - 20}" height="{h * .45}" rx="10" fill="#D9442E" opacity=".85" stroke="none"/>'
         f'<rect x="{x - 8}" y="{y}" width="{w + 16}" height="38" rx="12" fill="{lid}"/></g>')
    if label:
        s += (f'<rect x="{x + w * .12}" y="{y + 52}" width="{w * .76}" height="{size + 22}" rx="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
              + T(x + w / 2, y + 52 + size + 4, label, size, 'g'))
    return s


def red_smudge(x, y, s=1.0):
    """얼굴·옷에 묻은 고춧가루."""
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#D9442E" opacity=".9">'
            f'<ellipse cx="0" cy="0" rx="22" ry="12" transform="rotate(-20)"/><circle cx="30" cy="10" r="7"/><circle cx="-26" cy="14" r="5"/></g>')


def chat_box(x, y, w, h, title, msgs, size=42):
    """카톡 화면. msgs: ('r', 글) 내 말 / ('l', 글, 이름) 상대 / ('s', 글) 가운데 회색 안내."""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#3A3542" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="{x + 20}" y="{y + 26}" width="{w - 40}" height="{h - 52}" rx="26" fill="#BACEE0"/>'
         f'<rect x="{x + 20}" y="{y + 26}" width="{w - 40}" height="80" rx="26" fill="#A9BFD3"/>' + T(x + w / 2, y + 82, title, 40, 'j'))
    cy = y + 140
    for m in msgs:
        kind, t = m[0], m[1]
        if kind == 's':
            tw = len(t) * size * .8 + 50
            s += f'<rect x="{x + w / 2 - tw / 2}" y="{cy}" width="{tw}" height="{size * .9 + 14}" rx="{(size * .9 + 14) / 2}" fill="#8EA3B7"/>'
            s += T(x + w / 2, cy + size * .9 - 2, t, size * .72, 'g', '#fff'); cy += size * .9 + 40; continue
        lines = t.split('\n'); bh = len(lines) * size * 1.25 + 30
        bw = min(max(len(l) for l in lines) * size * .9 + 50, w - 160)
        if kind == 'r':
            bx = x + w - 44 - bw; fill = '#FFE36A'
        else:
            s += T(x + 132, cy + 30, m[2], 32, 'j', '#4E4A5A', 'start'); cy += 42
            s += f'<circle cx="{x + 82}" cy="{cy + 10}" r="34" fill="#F6E2B3" stroke="{INK}" stroke-width="3"/>'
            bx = x + 130; fill = '#fff'
        s += f'<rect x="{bx}" y="{cy}" width="{bw}" height="{bh}" rx="26" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
        s += T(bx + bw / 2, cy + size + 6, lines, size, 'g', INK, lh=1.25)
        cy += bh + 30
    return s


def flower(x, y, s=1.0, col='#FFB3C1', rot=0, stem=0, dried=False):
    """꽃 한 송이(위에서 본 모양). stem>0 이면 아래로 줄기. dried=True 면 바랜 색."""
    if dried:
        col = '#D9A48F'
    st = (f'<path d="M0 0 V {stem}" stroke="{"#9C9A6A" if dried else "#6FAE6A"}" stroke-width="7"/>'
          f'<path d="M0 {stem * .55} q 26 -20 40 -6 q -20 18 -40 6 z" fill="{"#B7B48A" if dried else "#9CCB7E"}" stroke-width="3"/>') if stem else ''
    petals = ''.join(f'<ellipse cx="0" cy="-22" rx="16" ry="24" fill="{col}" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round">'
            + st + petals + f'<circle r="13" fill="#FFE08A"/></g>')


def bouquet(x, y, s=1.0, missing=False):
    """신부 부케. (x, y) 는 꽃 묶음 가운데. missing=True 면 가운데 한 송이가 빠진 자리."""
    out = (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
           f'<path d="M-30 30 L -14 150 H 14 L 30 30 Z" fill="#9CCB7E"/>'
           f'<path d="M-36 70 H 36 L 28 100 H -28 Z" fill="#FFF8F0"/><path d="M0 85 l -30 40 M 0 85 l 30 40" stroke="#FFF8F0" stroke-width="9"/>'
           f'<path d="M0 85 l -30 40 M 0 85 l 30 40" fill="none" stroke-width="3"/></g>')
    spots = [(-52, -8, '#FFB3C1'), (52, -8, '#FFFFFF'), (-26, -48, '#FFFFFF'), (26, -48, '#FFB3C1'), (-40, 34, '#FFD0D6'), (40, 34, '#FFD0D6'), (0, 10, '#E06C7A')]
    for dx, dy, c in spots:
        if missing and (dx, dy) == (0, 10):
            out += f'<circle cx="{x}" cy="{y + 10 * s}" r="{20 * s}" fill="#6FAE6A" stroke="{INK}" stroke-width="4"/>'
            continue
        out += flower(x + dx * s, y + dy * s, s * .95, c)
    return out


def drawer_chest(x, y, w=300, h=380, n=3, col='#E8C99A', open_top=False, crooked=False, inner=''):
    """서랍장. (x, y) 왼쪽 위. open_top=True 면 맨 위 칸이 앞으로 빠져 있고 inner 를 그 안에 그린다.
    crooked=True 면 한 칸이 삐뚤게 들어가 있다."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{col}"/>'
         f'<rect x="{x + 16}" y="{y + h}" width="26" height="24" fill="#9A6B45"/><rect x="{x + w - 42}" y="{y + h}" width="26" height="24" fill="#9A6B45"/>')
    dh = (h - 30) / n
    for i in range(n):
        dy = y + 15 + i * dh
        if i == 0 and open_top:
            s += (f'<rect x="{x + 14}" y="{dy}" width="{w - 28}" height="{dh - 10}" fill="#7A5A3A"/>'
                  f'<rect x="{x - 20}" y="{dy + 30}" width="{w + 40}" height="{dh - 10}" rx="8" fill="#F3DDB5"/>'
                  f'<rect x="{x - 4}" y="{dy + 30}" width="{w + 8}" height="22" fill="#D9B88A"/>' + inner
                  + f'<circle cx="{x + w / 2}" cy="{dy + 30 + dh * .62}" r="10" fill="#9A6B45"/>')
            continue
        rot = f' transform="rotate({-4 if (crooked and i == 1) else 0} {x + w / 2} {dy + dh / 2})"'
        s += (f'<g{rot}><rect x="{x + 14}" y="{dy}" width="{w - 28}" height="{dh - 10}" rx="8" fill="#F3DDB5"/>'
              f'<circle cx="{x + w / 2}" cy="{dy + dh / 2 - 5}" r="10" fill="#9A6B45"/></g>')
    return s + '</g>'


def screws(x, y, n=4, s=1.0):
    """바닥에 놓인 나사들. (x, y) 첫 나사 머리."""
    out = ''
    for i in range(n):
        cx = x + i * 46 * s; r = (i * 37) % 60 - 30
        out += (f'<g transform="translate({cx} {y}) rotate({r}) scale({s})" stroke="{INK}" stroke-width="3">'
                f'<rect x="-5" y="0" width="10" height="44" fill="#C8CCD4"/><path d="M-5 10 h10 M -5 20 h10 M -5 30 h10" stroke-width="2"/>'
                f'<ellipse cx="0" cy="0" rx="14" ry="7" fill="#DDE1E8"/></g>')
    return out


def manual(x, y, w=240, h=170, rot=0, title='조립 설명서', flip=False):
    """조립 설명서. flip=True 면 거꾸로(글씨가 뒤집힘)."""
    t = T(x + w / 2, y + 56, title, 34, 'j', '#4E4A5A')
    pic = (f'<rect x="{x + 30}" y="{y + 82}" width="{w * .3}" height="{h * .4}" fill="none" stroke="#9A9A9A" stroke-width="4"/>'
           f'<path d="M{x + w * .55} {y + 90} l 40 30 M {x + w * .55} {y + 130} h 60" stroke="#9A9A9A" stroke-width="4"/>')
    flipt = f' rotate(180 {x + w / 2} {y + h / 2})' if flip else ''
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2}){flipt}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="{INK}" stroke-width="5"/>' + t + pic + '</g>')


def screwdriver(x, y, s=1.0, rot=-30, col='#E2574C'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round">'
            f'<rect x="-6" y="-120" width="12" height="90" fill="#C8CCD4"/><rect x="-18" y="-34" width="36" height="90" rx="14" fill="{col}"/></g>')


def board(x, y, w=260, h=40, rot=0, col='#E8C99A'):
    """조립 전 판자."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" stroke="{INK}" stroke-width="5" transform="rotate({rot} {x + w / 2} {y + h / 2})"/>'


def ribbon_mess(x, y, s=1.0, col='#E06C7A'):
    """엉킨 리본 뭉치."""
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round">'
            f'<path d="M-90 0 c 40 -80 80 60 30 40 c -60 -30 40 -100 70 -30 c 30 60 -80 60 -60 0 c 20 -60 120 -40 90 30"/></g>')


def doorlock(x, y, w=150, h=300, state=None):
    """현관 도어락 (x, y 는 왼쪽 위). state: None·'no'(빨간 X)·'ok'(초록 체크)."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#3A3F4B"/>'
         f'<rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h * .2}" rx="8" fill="{ {"no": "#FFD6D6", "ok": "#D8F5D0"}.get(state, "#CFE3F2") }"/>')
    kw = (w - 32) / 3; kh = (h * .68 - 20) / 4
    for r in range(4):
        for c in range(3):
            s += f'<rect x="{x + 16 + c * kw + 4}" y="{y + h * .28 + r * kh + 4}" width="{kw - 8}" height="{kh - 8}" rx="6" fill="#5C6372" stroke-width="2"/>'
    s += '</g>'
    sx, sy = x + w / 2, y + 16 + h * .1
    if state == 'no':
        s += f'<path d="M{sx - 18} {sy - 18} L {sx + 18} {sy + 18} M {sx + 18} {sy - 18} L {sx - 18} {sy + 18}" stroke="#D93B3B" stroke-width="8" stroke-linecap="round"/>'
    elif state == 'ok':
        s += f'<path d="M{sx - 20} {sy} L {sx - 4} {sy + 16} L {sx + 22} {sy - 16}" fill="none" stroke="#3E9C55" stroke-width="8" stroke-linecap="round"/>'
    return s


def snowman(x, y, s=1.0, scarf_col='#E06C7A', mood='happy'):
    """작은 눈사람. (x, y) 는 밑동 가운데."""
    mouth = 'M-14 -118 q 14 12 28 0' if mood == 'happy' else 'M-10 -114 h 20'
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<circle cx="0" cy="-60" r="60" fill="#fff"/><circle cx="0" cy="-150" r="44" fill="#fff"/>'
            f'<circle cx="-15" cy="-158" r="5" fill="{INK}"/><circle cx="15" cy="-158" r="5" fill="{INK}"/>'
            f'<path d="M0 -146 l 26 6 -26 6 z" fill="#F2A65A" stroke-width="3"/>'
            f'<path d="{mouth}" fill="none" stroke-width="4"/>'
            f'<rect x="-46" y="-112" width="92" height="20" rx="10" fill="{scarf_col}"/>'
            f'<path d="M22 -100 l 6 44 h 18 l -4 -44 z" fill="{scarf_col}"/>'
            f'<circle cx="0" cy="-74" r="6" fill="{INK}"/><circle cx="0" cy="-48" r="6" fill="{INK}"/></g>')


def freezer_open(x, y, w=320, h=420, inner=''):
    """문이 열린 냉동실(정면). (x, y) 왼쪽 위. inner 는 안쪽 칸에 그릴 것."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#E8EEF3"/>'
            f'<rect x="{x + 22}" y="{y + 22}" width="{w - 44}" height="{h - 44}" rx="10" fill="#CFEFFF"/>'
            f'<path d="M{x + 22} {y + h * .62} H {x + w - 22}" stroke="#9CC7DE" stroke-width="6"/>'
            f'<path d="M{x + w} {y + 10} L {x + w + 110} {y + 50} V {y + h - 50} L {x + w} {y + h - 10} Z" fill="#DDE5EC"/></g>'
            + inner
            + ''.join(f'<path d="M{x + 40 + i * 60} {y + 34} v 18" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for i in range(int((w - 60) / 60))))


def icebox(x, y, w=280, h=180, col='#5FB0E0'):
    """아이스박스(뚜껑 닫힘). (x, y) 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y + 40}" width="{w}" height="{h - 40}" rx="16" fill="#fff"/>'
            f'<rect x="{x - 8}" y="{y}" width="{w + 16}" height="52" rx="14" fill="{col}"/>'
            f'<path d="M{x + w * .3} {y} q {w * .2} -60 {w * .4} 0" fill="none" stroke-width="8"/></g>')


def drink(x, y, s=1.0, col='#F7C8D2', top='#fff'):
    """테이크아웃 컵 음료. (x, y) 는 컵 바닥 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-44 -150 L -34 0 H 34 L 44 -150 Z" fill="{col}"/>'
            f'<rect x="-52" y="-176" width="104" height="28" rx="10" fill="{top}"/>'
            f'<path d="M10 -176 L 26 -240" stroke-width="8"/></g>')


def cake_slice(x, y, s=1.0, col='#FFD0D6'):
    """접시 위 조각 케이크. (x, y) 는 접시 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<ellipse cx="0" cy="0" rx="80" ry="20" fill="#fff"/>'
            f'<path d="M-50 -6 L -50 -70 L 50 -96 L 50 -6 Z" fill="#FFF3D6"/><path d="M-50 -70 L 50 -96 L 50 -78 L -50 -50 Z" fill="{col}"/>'
            f'<circle cx="20" cy="-104" r="13" fill="#E2574C"/></g>')


def brows(x, y, s=1.0, thick=True, flip=False):
    """신랑(char('groom', x, y, s)) 얼굴 위에 얹는 눈썹. thick=True 면 진하게 그린 일자 눈썹."""
    out = ''
    for k in (-1, 1):
        ex = x + k * 48 * s; ey = y - 50 * s
        if thick:
            out += (f'<path d="M{ex - 34 * s} {ey + 4 * s} Q {ex} {ey - 14 * s} {ex + 34 * s} {ey + 2 * s}" '
                    f'stroke="#2A2020" stroke-width="{20 * s}" stroke-linecap="round" fill="none"/>')
        else:
            out += (f'<path d="M{ex - 22 * s} {ey + 2 * s} Q {ex} {ey - 8 * s} {ex + 22 * s} {ey}" '
                    f'stroke="#8A5A32" stroke-width="{7 * s}" stroke-linecap="round" fill="none"/>')
    return out


def brush(x, y, s=1.0, rot=-30, col='#E06C7A'):
    """메이크업 브러시. (x, y) 는 손잡이 끝."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="-10" y="-150" width="20" height="150" rx="8" fill="{col}"/><rect x="-14" y="-185" width="28" height="38" rx="4" fill="#D9D9D9"/>'
            f'<path d="M-14 -185 Q -22 -230 0 -250 Q 22 -230 14 -185 Z" fill="#F4E3C3"/></g>')


def heel(x, y, s=1.0, col='#FFFFFF', flip=False):
    """하이힐 한 짝(옆모습). (x, y) 는 밑창 앞코 아래."""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({f * s} {s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M0 0 Q -10 -34 30 -40 Q 80 -48 120 -90 L 150 -110 Q 166 -104 162 -80 L 150 0 H 136 L 140 -62 Q 100 -30 60 -14 Q 30 0 0 0 Z" fill="{col}"/>'
            f'<path d="M30 -40 Q 70 -60 120 -90" fill="none" stroke-width="3"/>'
            f'<circle cx="92" cy="-62" r="9" fill="#FFD86A"/></g>')


def sneaker(x, y, s=1.0, col='#FFFFFF', deco=False, flip=False):
    """운동화 한 짝(옆모습). (x, y) 는 밑창 앞코 아래. deco=True 면 진주·리본 장식."""
    f = -1 if flip else 1
    out = (f'<g transform="translate({x} {y}) scale({f * s} {s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
           f'<path d="M0 0 Q -8 -40 30 -50 L 80 -64 Q 96 -110 130 -112 L 176 -108 Q 186 -60 184 -20 L 184 0 Z" fill="{col}"/>'
           f'<rect x="-6" y="-14" width="196" height="18" rx="9" fill="#F2EEE8"/>'
           f'<path d="M92 -86 l 28 10 M 98 -72 l 28 10 M 86 -100 l 26 8" stroke-width="4"/>')
    if deco:
        for i, (px, py) in enumerate(((40, -36), (62, -44), (150, -40), (164, -60), (140, -70))):
            out += f'<circle cx="{px}" cy="{py}" r="8" fill="#FFF8E8" stroke-width="3"/>'
        out += f'<path d="M150 -110 c -30 -30 -46 6 0 0 c 30 -30 46 6 0 0" fill="#FFB3C1" stroke-width="4"/>'
    return out + '</g>'


def shoe_box(x, y, w=260, h=150, col='#FFFFFF', lid='#FFB3C1', open_=False):
    """신발 상자. (x, y) 왼쪽 위. open_=True 면 뚜껑이 뒤로 기대어 있다."""
    s = f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
    if open_:
        s += f'<path d="M{x + 10} {y} L {x + 40} {y - 110} H {x + w + 20} L {x + w - 10} {y} Z" fill="{lid}"/>'
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}"/>'
    else:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}"/><rect x="{x - 8}" y="{y - 10}" width="{w + 16}" height="40" rx="8" fill="{lid}"/>'
    return s + '</g>'


def envelope(x, y, w=220, h=140, label='', col='#FFFFFF', rot=0, size=30, open_=False):
    """축의금 봉투. (x, y) 왼쪽 위. label 이 있으면 가운데에 세로 대신 가로로 적는다."""
    s = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}"/>'
    if open_:
        s += f'<path d="M{x} {y} L {x + w / 2} {y - h * .45} L {x + w} {y}" fill="{col}"/>'
    else:
        s += f'<path d="M{x} {y} L {x + w / 2} {y + h * .45} L {x + w} {y}" fill="none"/>'
    s += '</g>'
    if label:
        s += f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">' + T(x + w / 2, y + h * .82, label, size, 'j', ROSE) + '</g>'
    return s


def envelope_pile(x, y, n=7, seed=3):
    """바닥에 쌓인 봉투 더미. (x, y) 대략 중심."""
    import random
    r = random.Random(seed); s = ''
    for i in range(n):
        s += envelope(x - 200 + r.randint(0, 260), y - 40 + r.randint(0, 70), 170, 105,
                      col=r.choice(['#FFFFFF', '#FFF7E8', '#FDF1F3']), rot=r.randint(-25, 25))
    return s


def ladle(x, y, s=1.0, rot=0):
    """국자. (x, y) 는 손잡이 쥐는 곳, 위로 뻗는다."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="-8" y="-120" width="16" height="150" rx="8" fill="#C9CED6"/><path d="M-42 -160 H 42 Q 40 -112 0 -110 Q -40 -112 -42 -160 Z" fill="#DDE3EA"/></g>')


def apron(x, y, s=1.0, col='#FFD86A'):
    """char(x, y, s) 몸 앞에 두르는 앞치마. x, y, s 는 char 에 넣은 값 그대로."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-34 143 H 34 L 44 180 Q 70 200 66 258 H -66 Q -70 200 -44 180 Z" fill="{col}"/>'
            f'<rect x="-26" y="200" width="52" height="34" rx="8" fill="#fff"/></g>')


def stew_pot(x, y, s=1.0, col='#E2574C'):
    """김 나는 찜 냄비. (x, y) 는 밑바닥 가운데."""
    food = ''.join(f'<ellipse cx="{a}" cy="{b}" rx="30" ry="18" fill="{c}"/>' for a, b, c in
                   ((-70, -128, '#9A5B34'), (-10, -138, '#F2A65A'), (50, -130, '#9A5B34'), (90, -122, '#9CCB7E'), (-30, -118, '#8A4E2B'), (25, -116, '#F2A65A')))
    steam = ''.join(f'<path d="M{a} -180 q -18 -24 0 -46 t 0 -46" fill="none" stroke="#C9B8A8" stroke-width="7" stroke-linecap="round"/>' for a in (-60, 0, 60))
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">{steam}'
            f'<rect x="-178" y="-96" width="50" height="30" rx="12" fill="{col}"/><rect x="128" y="-96" width="50" height="30" rx="12" fill="{col}"/>'
            f'<ellipse cx="0" cy="-122" rx="140" ry="36" fill="#6E3B22"/>{food}'
            f'<path d="M-140 -122 Q 0 -60 140 -122 V -30 Q 140 0 110 0 H -110 Q -140 0 -140 -30 Z" fill="{col}"/></g>')


def office_front(y0=70, y1=900, sign='민원실'):
    """관공서 건물 앞: 벽, 간판, 유리문 두 짝. 패널 안쪽(70~1010)에 깐다."""
    s = f'<rect x="70" y="{y0}" width="940" height="{y1 - y0}" fill="#E6E1D8"/>'
    s += f'<g stroke="{INK}" stroke-width="5"><rect x="330" y="{y0 + 40}" width="420" height="100" rx="16" fill="#4E6A8C"/>'
    s += f'<rect x="380" y="{y0 + 180}" width="320" height="{y1 - y0 - 180}" fill="#BFDCEB"/>'
    s += f'<path d="M540 {y0 + 180} V {y1}"/><path d="M400 {y0 + 230} l 60 -30 M570 {y0 + 230} l 60 -30" stroke="#fff" stroke-width="6"/>'
    s += f'<rect x="505" y="{y0 + 420}" width="14" height="70" rx="6" fill="#9AA4AE"/><rect x="561" y="{y0 + 420}" width="14" height="70" rx="6" fill="#9AA4AE"/></g>'
    return s + T(540, y0 + 108, sign, 54, 'j', '#fff')


def taped_box(x, y, w=300, h=220, label='열지 마!'):
    """테이프를 겹겹이 감은 상자. (x, y) 왼쪽 위."""
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#D9A86C"/>'
         f'<rect x="{x + w / 2 - 24}" y="{y}" width="48" height="{h}" fill="#E8D9B8" opacity=".95"/>')
    for i, r in enumerate((-18, 14, -6)):
        s += f'<rect x="{x - 10}" y="{y + h * (.22 + i * .2)}" width="{w + 20}" height="34" fill="#E8D9B8" transform="rotate({r * .5} {x + w / 2} {y + h * (.22 + i * .2) + 17})"/>'
    if label:
        s += f'<rect x="{x + w * .18}" y="{y + h * .74}" width="{w * .64}" height="{h * .22}" rx="10" fill="#fff"/>'
    return s + '</g>' + (T(x + w / 2, y + h * .91, label, h * .16, 'j', '#B53A3A') if label else '')


def ticket(x, y, w=220, h=100, rot=0, label='영화표', col='#FFD0D6'):
    """영화표 한 장. (x, y) 가운데."""
    return (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{INK}" stroke-width="4">'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{col}"/>'
            f'<path d="M{w / 2 - 50} {-h / 2} V {h / 2}" stroke-dasharray="8 8"/></g>'
            + f'<g transform="translate({x} {y}) rotate({rot})">' + T(-25, 12, label, h * .32, 'j', INK) + '</g>')


def open_box(x, y, w=380, h=230, inner=''):
    """뚜껑이 열린 상자. inner 는 상자 위로 비어져 나온 물건(상자 앞면이 그 아래를 가림)."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M{x} {y} L {x - 60} {y - 90} L {x + 40} {y - 70} L {x + 50} {y} Z" fill="#C8955A"/>'
            f'<path d="M{x + w} {y} L {x + w + 60} {y - 90} L {x + w - 40} {y - 70} L {x + w - 50} {y} Z" fill="#C8955A"/>'
            f'<rect x="{x}" y="{y - 20}" width="{w}" height="30" fill="#8C6A4E"/></g>' + inner
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#D9A86C" stroke="{INK}" stroke-width="5"/>')


def beanie(x, y, s=1.0, col='#E06C7A', band='#F7C8D2', rot=0, worn=False):
    """방울 털모자. (x, y) 는 모자 아래 가운데. worn=True 면 보풀 난 낡은 모자."""
    g = (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<path d="M-100 -40 C -100 -150 100 -150 100 -40 Z" fill="{col}"/>'
         f'<path d="M-50 -120 V -50 M 0 -132 V -50 M 50 -120 V -50" stroke-width="3" opacity=".5" fill="none"/>'
         f'<rect x="-112" y="-48" width="224" height="52" rx="18" fill="{band}"/>'
         f'<circle cx="0" cy="-150" r="30" fill="{band}"/>')
    if worn:
        for px, py in ((-60, -80), (30, -100), (70, -64), (-20, -60), (-80, -20), (60, -20), (10, -158)):
            g += f'<circle cx="{px}" cy="{py}" r="6" fill="#fff" stroke-width="2.5"/>'
    return g + '</g>'


def tree_with(x, y, s=1.0, topper=''):
    """꼭대기 별 대신 topper 를 단 크리스마스 나무. topper 는 (x, y - 430*s) 근처에 그린 svg."""
    return xmas_tree(x, y, s) + topper


def pillow(x, y, w=300, h=170, col='#FFFFFF', rot=0, label=''):
    """푹신한 베개. (x, y) 가운데."""
    hw, hh = w / 2, h / 2
    g = (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
         f'<path d="M{-hw} {-hh + 20} Q {-hw + 10} {-hh - 6} {-hw + 40} {-hh} Q 0 {-hh + 18} {hw - 40} {-hh} '
         f'Q {hw - 10} {-hh - 6} {hw} {-hh + 20} Q {hw - 14} 0 {hw} {hh - 20} Q {hw - 10} {hh + 6} {hw - 40} {hh} '
         f'Q 0 {hh - 18} {-hw + 40} {hh} Q {-hw + 10} {hh + 6} {-hw} {hh - 20} Q {-hw + 14} 0 {-hw} {-hh + 20} Z" fill="{col}"/>'
         f'<path d="M{-hw + 50} {-hh + 40} Q 0 {-hh + 56} {hw - 50} {-hh + 40}" fill="none" stroke-width="3" opacity=".4"/></g>')
    return g + (T(x, y + 14, label, h * .22, 'j', '#B05A6E') if label else '')


def suitcase_bulge(x, y, w=320, h=240, col='#96B4EE'):
    """터질 듯 부푼 캐리어. (x, y) 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M{x + w * .35} {y - 10} v -40 h {w * .3} v 40" fill="none" stroke-width="8"/>'
            f'<path d="M{x + 20} {y} Q {x + w / 2} {y - 50} {x + w - 20} {y} Q {x + w + 30} {y + h / 2} {x + w - 20} {y + h} '
            f'L {x + 20} {y + h} Q {x - 30} {y + h / 2} {x + 20} {y} Z" fill="{col}"/>'
            f'<path d="M{x - 6} {y + h * .45} Q {x + w / 2} {y + h * .38} {x + w + 6} {y + h * .45}" fill="none" stroke-width="4" stroke-dasharray="10 8"/>'
            f'<circle cx="{x + 40}" cy="{y + h + 14}" r="14" fill="#555"/><circle cx="{x + w - 40}" cy="{y + h + 14}" r="14" fill="#555"/></g>')


def lock_icon(x, y, s=1.0, col='#E06C7A'):
    """자물쇠 아이콘. x, y 는 몸통 가운데."""
    return (f'<path d="M{x - 26 * s} {y - 20 * s} v {-22 * s} a {26 * s} {26 * s} 0 0 1 {52 * s} 0 v {22 * s}" fill="none" stroke="{INK}" stroke-width="{8 * s}"/>'
            f'<rect x="{x - 40 * s}" y="{y - 22 * s}" width="{80 * s}" height="{64 * s}" rx="{10 * s}" fill="{col}" stroke="{INK}" stroke-width="{5 * s}"/>'
            f'<circle cx="{x}" cy="{y + 6 * s}" r="{8 * s}" fill="{INK}"/>')


def locked_phone(x, y, w=300, h=520, label='절대 금지'):
    """잠긴 앨범이 뜬 휴대폰."""
    cx = x + w / 2
    inner = (lock_icon(cx, y + h * .42, w / 300 * 1.3)
             + T(cx, y + h * .68, label, w * .14, 'j', ROSE)
             + T(cx, y + h * .80, '비밀번호 입력', w * .09, 'g', '#7A6262'))
    return phone(x, y, w, h, '#F3EEF6', inner)


def photo_grid(x, y, w, h, cols=4, rows=3, seed=5):
    """작은 사진 썸네일 격자(웃는 얼굴 동그라미)."""
    import random
    r = random.Random(seed); out = ''
    gw = w / cols; gh = h / rows
    for i in range(rows):
        for j in range(cols):
            px = x + j * gw + 6; py = y + i * gh + 6
            bg = r.choice(['#FFD0D6', '#CFE3F7', '#FFF0B8', '#D8F0CF', '#EADCF7'])
            out += f'<rect x="{px}" y="{py}" width="{gw - 12}" height="{gh - 12}" rx="8" fill="{bg}" stroke="{INK}" stroke-width="3"/>'
            fx = px + (gw - 12) / 2; fy = py + (gh - 12) * .5; fr = min(gw, gh) * .22
            out += (f'<circle cx="{fx}" cy="{fy}" r="{fr}" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>'
                    f'<path d="M{fx - fr * .45} {fy + fr * .2} q {fr * .45} {fr * .45} {fr * .9} 0" fill="none" stroke="{INK}" stroke-width="3"/>')
    return out


def projector_screen(x, y, w=700, h=440, inner='', title=''):
    """식장 스크린. inner 는 화면 안 그림."""
    s = (f'<rect x="{x - 20}" y="{y - 30}" width="{w + 40}" height="30" rx="12" fill="#8A8494" stroke="{INK}" stroke-width="5"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFDF8" stroke="{INK}" stroke-width="6"/>' + inner)
    if title:
        s += f'<rect x="{x + 30}" y="{y + h - 90}" width="{w - 60}" height="70" rx="35" fill="#fff" stroke="{INK}" stroke-width="4"/>'
        s += T(x + w / 2, y + h - 42, title, 40, 'j', ROSE)
    return s


def succulent(x, y, s=1.0, droopy=False, col='#F7C8D2'):
    """작은 다육이 화분. (x, y) 는 화분 아래 가운데. droopy=True 면 시들한 모습."""
    leaf = '#A9C98F' if droopy else '#7FC58F'
    if droopy:
        leaves = ('M0 -110 q -60 0 -80 40 q 40 0 80 -40 z M0 -110 q 60 0 80 40 q -40 0 -80 -40 z'
                  ' M0 -110 q -20 -50 -60 -60 q 10 40 60 60 z M0 -110 q 20 -50 60 -60 q -10 40 -60 60 z')
    else:
        leaves = ('M0 -110 q -70 -20 -80 -70 q 50 0 80 70 z M0 -110 q 70 -20 80 -70 q -50 0 -80 70 z'
                  ' M0 -110 q -30 -60 -10 -120 q 30 50 10 120 z M0 -110 q 30 -60 10 -120 q -30 50 -10 120 z'
                  ' M0 -110 q -60 10 -90 -10 q 40 -30 90 10 z M0 -110 q 60 10 90 -10 q -40 -30 -90 10 z')
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="{leaves}" fill="{leaf}"/>'
            f'<path d="M-70 -110 h 140 l -16 110 h -108 z" fill="{col}"/>'
            f'<path d="M-76 -110 h 152 v -18 h -152 z" fill="{col}"/></g>')


def pot_bottom(x, y, r=150, text='', size=34):
    """뒤집은 화분 밑면. 가운데 물구멍과 손글씨."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F7C8D2" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="{x}" cy="{y}" r="{r - 22}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>'
            f'<circle cx="{x}" cy="{y - r * .55}" r="14" fill="#7A6262" stroke="{INK}" stroke-width="3"/>'
            + (T(x, y + 5, text, size, 'g', '#5A3D3D') if text else ''))


def moving_truck(x, y, s=1.0, col='#96B4EE'):
    """이삿짐 트럭. (x, y) 는 바퀴 아래 왼쪽."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="6" stroke-linejoin="round">'
            f'<rect x="0" y="-330" width="420" height="270" fill="#fff"/>'
            f'<path d="M420 -230 h 110 l 60 90 v 80 h -170 z" fill="{col}"/>'
            f'<path d="M440 -210 h 80 l 40 60 h -120 z" fill="#CFE9FF"/>'
            f'<circle cx="100" cy="-40" r="44" fill="#4E4A5A"/><circle cx="500" cy="-40" r="44" fill="#4E4A5A"/></g>')


def milk_carton(x, y, s=1.0, col='#F7A8BA', label='딸기'):
    """작은 딸기우유 팩(지붕 모양). (x, y) 는 팩 바닥 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-40 0 V -110 L -40 -110 L 0 -150 L 40 -110 V 0 Z" fill="#fff"/>'
            f'<path d="M-40 -110 L 0 -150 L 40 -110 Z" fill="{col}"/>'
            f'<rect x="-40" y="-90" width="80" height="60" fill="{col}"/>'
            f'<circle cx="0" cy="-60" r="14" fill="#E2574C" stroke-width="3"/></g>')


def fridge_open(x, y, w=420, h=560, inner=''):
    """문이 열린 냉장고(정면). (x, y) 왼쪽 위. 선반 2개, inner 는 안쪽 그림."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#E8EEF3"/>'
            f'<rect x="{x + 24}" y="{y + 24}" width="{w - 48}" height="{h - 48}" rx="10" fill="#FFF9E6"/>'
            f'<path d="M{x + 24} {y + h * .38} H {x + w - 24} M{x + 24} {y + h * .7} H {x + w - 24}" stroke="#C9D6E0" stroke-width="7"/>'
            f'<path d="M{x + w} {y + 10} L {x + w + 120} {y + 50} V {y + h - 50} L {x + w} {y + h - 10} Z" fill="#DDE5EC"/></g>'
            + inner)


def paint_roller(x, y, s=1.0, rot=-20, col='#8FD9C4'):
    """페인트 롤러. (x, y) 는 손잡이 끝."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="-12" y="-20" width="24" height="90" rx="10" fill="#E2574C"/>'
            f'<path d="M0 -20 V -110 H 70 V -140" fill="none"/>'
            f'<rect x="-10" y="-190" width="160" height="56" rx="20" fill="{col}"/></g>')


def paint_can(x, y, w=150, h=130, col='#8FD9C4', label=''):
    """페인트 통. (x, y) 는 바닥 가운데."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="10" fill="#DDE5EC"/>'
            f'<ellipse cx="{x}" cy="{y - h}" rx="{w / 2}" ry="18" fill="{col}"/>'
            f'<path d="M{x - w / 2 + 6} {y - h + 30} q 20 30 0 50" fill="{col}"/>'
            f'<rect x="{x - w / 2 + 18}" y="{y - h + 45}" width="{w - 36}" height="{h - 70}" rx="6" fill="#fff"/></g>'
            + (T(x, y - h / 2 + 22, label, 30, 'j', INK) if label else ''))


def swatch_fan(x, y, s=1.0, cols=('#8FD9C4', '#8FD9C4', '#7FCFB8', '#9EE0CD', '#8FD9C4')):
    """색 견본 부채. (x, y) 는 고정 핀."""
    out = f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round">'
    n = len(cols)
    for i, c in enumerate(cols):
        a = -40 + i * (80 / max(1, n - 1))
        out += f'<g transform="rotate({a})"><rect x="-26" y="-240" width="52" height="240" rx="8" fill="#fff"/><rect x="-20" y="-232" width="40" height="150" rx="5" fill="{c}"/></g>'
    return out + f'<circle cx="0" cy="-10" r="12" fill="#C9A07A"/></g>'
