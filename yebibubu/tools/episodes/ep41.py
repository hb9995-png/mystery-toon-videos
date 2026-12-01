import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

TOTAL = 10


def chat_screen(msgs, title='오빠♥', size=46):
    """카톡 화면. msgs: [('r'|'l', 글)] r=나(신부), l=상대"""
    out = ''
    y = 300
    for side, t in msgs:
        lines = t.split('\n'); bh = len(lines) * size * 1.25 + 34; bw = 420
        bx = 700 - bw if side == 'r' else 380
        out += (f'<rect x="{bx}" y="{y}" width="{bw}" height="{bh}" rx="28" fill="{"#FFE36A" if side == "r" else "#fff"}" stroke="{INK}" stroke-width="3"/>'
                + T(bx + bw / 2, y + size + 8, lines, size, lh=1.25))
        y += bh + 30
    return (f'<rect x="330" y="170" width="420" height="860" rx="50" fill="#3A3542" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="352" y="210" width="376" height="790" rx="26" fill="#DCE9F6"/>' + T(540, 262, title, 44, 'j') + out)


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def _unused_rice(cx, y):
    return (f'<g stroke="{INK}" stroke-width="5"><path d="M{cx - 60} {y - 30} Q {cx} {y - 90} {cx + 60} {y - 30} Z" fill="#fff"/>'
            f'<path d="M{cx - 70} {y - 30} H {cx + 70} Q {cx + 70} {y + 30} {cx} {y + 30} Q {cx - 70} {y + 30} {cx - 70} {y - 30} z" fill="#96B4EE"/></g>')


def _unused_fruits(x, y):
    """과일 담은 통."""
    return food_box(x, y, 200, 110, '#FFF0E0', '#FFB3C1') + ''.join(
        f'<circle cx="{x + cx}" cy="{y + 70}" r="20" fill="{c}" stroke="{INK}" stroke-width="3"/>' for cx, c in ((45, '#E2574C'), (100, '#F2A65A'), (155, '#E2574C')))



def shelf(x0=90, x1=990, y=330):
    s = f'<g stroke="{INK}" stroke-width="5">'
    for k in range(3):
        yy = y + k * 170
        s += f'<rect x="{x0}" y="{yy + 120}" width="{x1 - x0}" height="22" fill="#C99A6B"/>'
    return s + '</g>'


pages = {}
# 1 표지
pages[1] = (page_bg('#FFE4E4') + hearts(22, (40, 40, 1040, 1310), '#FFD0D6', 411)
    + f'<rect x="80" y="70" width="230" height="84" rx="42" fill="{ROSE}"/>' + T(195, 128, '카톡 썰', 50, 'j', '#fff')
    + T(80, 265, '크리스마스 선물,', 100, 'j', INK, 'start') + T(80, 395, '오빠랑 겹쳤다', 104, 'j', ROSE, 'start')
    + panel(snow(18, (80, 450, 1000, 700), 41) + floor(980, '#F3E6D6') + xmas_tree(540, 990, .9)
            + gift_box(150, 860, 150, 120, '#96B4EE') + gift_box(790, 860, 150, 120, '#FFB3C1', '#fff')
            + char('bride', 260, 680, .7, 'smug', (8, -8)) + char('groom', 830, 680, .7, 'smug', (8, -8), flip=True), '#EAF2FB', 440, 1110)
    + f'<rect x="70" y="1150" width="940" height="130" rx="65" fill="#fff" stroke="{ROSE}" stroke-width="6"/>' + T(540, 1235, '+ 연말 선물 고르는 팁 정리', 58, 'j', INK))
# 2 몰래 산 목도리
pages[2] = (page_bg() + header(2, TOTAL)
    + panel(shelf() + scarf_folded(140, 360, 180, '#96B4EE') + scarf_folded(760, 360, 180, '#9CCB7E') + scarf_folded(140, 530, 180, '#F2C66B')
            + floor(880, '#E9D6BE') + char('bride', 540, 600, 1.0, 'joy', (8, 130)) + scarf_folded(640, 390, 200, '#E06C7A')
            + hearts(4, (300, 200, 460, 300), '#FFB3C1', 42), '#FFF5E6')
    + caption('오빠 선물로 목도리를\n몰래 사 왔다.'))
# 3 카톡 1
pages[3] = (page_bg() + header(3, TOTAL)
    + panel(chat_screen([('l', '자기 크리스마스\n뭐 갖고 싶어?'), ('r', '나? 아무거나~'), ('l', '아무거나가\n제일 어려워'), ('r', 'ㅋㅋㅋ 오빠는?')]), '#4E4A5A')
    + caption('그날 밤 오빠가\n슬쩍 떠보기 시작했다.'))
# 4 카톡 2
pages[4] = (page_bg() + header(4, TOTAL)
    + panel(chat_screen([('r', '오빠 추위 타?'), ('l', '응 목이\n제일 추워'), ('l', '근데 왜?'), ('r', '아니 그냥~')]), '#4E4A5A')
    + caption('나도 아무렇지 않은 척\n떠봤다.'))
# 5 카톡 3
pages[5] = (page_bg() + header(5, TOTAL)
    + panel(chat_screen([('l', '자기도 추위\n많이 타지?'), ('l', '목 따뜻한 거\n좋아하지?'), ('r', '...?'), ('r', '오빠 혹시?')]), '#4E4A5A')
    + caption('어딘가\n익숙한 질문이었다.'))
# 6 선물 교환
pages[6] = (page_bg() + header(6, TOTAL)
    + panel(snow(10, (80, 150, 1000, 300), 46) + floor(880, '#F3E6D6') + xmas_tree(540, 890, .75)
            + char('bride', 280, 600, .9, 'shock', (8, -8)) + scarf_folded(210, 760, 140, '#E06C7A')
            + char('groom', 830, 600, .9, 'shock', (8, -8), flip=True) + scarf_folded(760, 760, 140, '#E06C7A') + T(540, 260, '어?!', 80, 'j', ROSE)
            + speed(540, 520, '#FFE8EC', 30, 420), '#EAF2FB')
    + caption('크리스마스 날,\n둘 다 목도리를 꺼냈다.'))
# 7 같이 두르기
pages[7] = (page_bg() + header(7, TOTAL)
    + panel(snow(16, (80, 150, 1000, 1000), 47) + floor(900, '#F0F4F8')
            + char('bride', 380, 600, 1.0, 'joy', (8, -8)) + scarf(380, 600, 1.0)
            + char('groom', 700, 600, 1.0, 'joy', (8, -8), flip=True) + scarf(700, 600, 1.0)
            + bubble(330, 190, 420, '커플템\n생겼다!', 54), '#DCE9F6')
    + caption('색까지 똑같아서\n한참 웃었다.'))
# 8 카톡 4
pages[8] = (page_bg() + header(8, TOTAL)
    + panel(chat_screen([('l', '내년엔 같이\n고를까?'), ('r', '좋아 ♥'), ('l', '대신 포장은\n따로 하자'), ('r', 'ㅋㅋㅋ 콜')]), '#4E4A5A')
    + caption('집에 가는 길,\n오빠한테 카톡이 왔다.'))
# 9 정리
items = [('예산은 미리 같이', '서로 부담 없게 정해 두기'), ('평소 말 기억하기', '"추워"도 힌트가 돼요'), ('위시리스트 나누기', '깜짝 선물은 하나만'),
         ('편지 한 줄 더하기', '선물보다 오래 남아요'), ('겹쳐도 웃기', '같은 마음이라는 뜻이에요')]
p9 = page_bg() + header(9, TOTAL) + T(540, 230, '연말 선물 고르는 팁 5가지', 62, 'j')
cols = [ROSE, '#8FD3C1', '#F5B860', '#96B4EE', '#C59BE6']
for i, (a, b) in enumerate(items):
    y = 290 + i * 180
    p9 += f'<rect x="80" y="{y}" width="920" height="156" rx="50" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="160" cy="{y+78}" r="46" fill="{cols[i]}"/>'
    p9 += T(160, y + 98, str(i + 1), 56, 'j', '#fff') + T(240, y + 66, a, 50, 'j', INK, 'start') + T(240, y + 126, b, 44, 'g', '#7A6262', 'start')
p9 += T(540, 1250, '비싼 것보다 마음이 먼저예요', 46, 'g', ROSE)
pages[9] = p9
# 10 마무리
pages[10] = (page_bg('#FFE4E4') + header(10, TOTAL) + hearts(18, (40, 120, 1040, 700), '#FFD0D6', 419)
    + char('bride', 400, 470, 1.15, 'joy', (6, 120)) + scarf(400, 470, 1.15) + char('groom', 690, 460, 1.15, 'joy', (120, -8)) + scarf(690, 460, 1.15)
    + f'<rect x="110" y="820" width="860" height="420" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 930, '선물 겹쳐 본 적 있다면?', 68, 'j') + T(540, 1040, '댓글로 들려주세요', 72, 'j', ROSE) + T(540, 1150, '선물 고민 중인 예비 배우자에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep41')
