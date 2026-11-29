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


def rice_bowl(cx, y):
    return (f'<g stroke="{INK}" stroke-width="5"><path d="M{cx - 60} {y - 30} Q {cx} {y - 90} {cx + 60} {y - 30} Z" fill="#fff"/>'
            f'<path d="M{cx - 70} {y - 30} H {cx + 70} Q {cx + 70} {y + 30} {cx} {y + 30} Q {cx - 70} {y + 30} {cx - 70} {y - 30} z" fill="#96B4EE"/></g>')


def fruits(x, y):
    """과일 담은 통."""
    return food_box(x, y, 200, 110, '#FFF0E0', '#FFB3C1') + ''.join(
        f'<circle cx="{x + cx}" cy="{y + 70}" r="20" fill="{c}" stroke="{INK}" stroke-width="3"/>' for cx, c in ((45, '#E2574C'), (100, '#F2A65A'), (155, '#E2574C')))


pages = {}
# 1 표지
pages[1] = (page_bg('#FFE4E4') + hearts(22, (40, 40, 1040, 1310), '#FFD0D6', 371)
    + f'<rect x="80" y="70" width="230" height="84" rx="42" fill="{ROSE}"/>' + T(195, 128, '카톡 썰', 50, 'j', '#fff')
    + T(80, 265, '우리 엄마가 오빠한테', 92, 'j', INK, 'start') + T(80, 395, '반찬을 보냈다', 100, 'j', ROSE, 'start')
    + panel(floor(980, '#F3E6D6') + food_stack(150, 980, 4)
            + char('groom', 620, 760, .85, 'shock', (8, -8)) + sweat(720, 620) + hearts(4, (380, 520, 500, 640), '#FFB3C1', 9), '#FFF7EE', 440, 1110)
    + f'<rect x="70" y="1150" width="940" height="130" rx="65" fill="#fff" stroke="{ROSE}" stroke-width="6"/>' + T(540, 1235, '+ 고마움 전하는 방법 정리', 58, 'j', INK))
# 2 택배
pages[2] = (page_bg() + header(2, TOTAL)
    + panel(floor(880, '#D9DEE8') + door(140, 360, 220, 520) + box(420, 730, 260, 150, '반찬')
            + char('groom', 800, 600, 1.0, 'blank', (8, -8), flip=True) + T(800, 300, '나한테?', 56, 'g', '#7A8090'), '#EEF1F7')
    + caption('퇴근하고 오니\n오빠 앞으로 상자가 왔다.'))
# 3 카톡 1
pages[3] = (page_bg() + header(3, TOTAL)
    + panel(chat_screen([('l', '집에 상자 왔어'), ('l', '반찬통이\n일곱 개야'), ('r', '앗 우리 엄마다'), ('r', 'ㅋㅋㅋㅋ')]), '#4E4A5A')
    + caption('보낸 사람은\n우리 엄마였다.'))
# 4 반찬 열기
pages[4] = (page_bg() + header(4, TOTAL)
    + panel(floor(860) + char('groom', 540, 560, .85, 'joy', (110, 110)) + f'<rect x="90" y="820" width="900" height="40" rx="10" fill="#C99A6B" stroke="{INK}" stroke-width="5"/>'
            + food_box(110, 710, 180, 110) + food_box(310, 710, 180, 110, '#F2C66B', '#96B4EE') + food_box(780, 710, 180, 110, '#9CCB7E', '#FFB3C1')
            + hearts(6, (300, 160, 800, 280), '#FFB3C1', 12), '#FFF5E6')
    + caption('오빠는 반찬통을\n하나씩 열어 봤다.'))
# 5 카톡 2
pages[5] = (page_bg() + header(5, TOTAL)
    + panel(chat_screen([('l', '어머님께\n뭐라고 하지?'), ('l', '감사합니다만\n하면 짧지?'), ('r', '사진 보내 드려'), ('r', '먹는 사진!')]), '#4E4A5A')
    + caption('오빠는 답장 한 줄을\n한참 고민했다.'))
# 6 인증샷
pages[6] = (page_bg() + header(6, TOTAL)
    + panel(floor(880) + char('groom', 600, 570, .85, 'joy', (8, 140)) + phone(340, 330, 110, 180)
            + f'<rect x="90" y="840" width="900" height="40" rx="10" fill="#C99A6B" stroke="{INK}" stroke-width="5"/>'
            + rice_bowl(250, 810) + food_box(380, 730, 160, 100) + food_box(780, 730, 160, 100, '#F2C66B', '#96B4EE')
            + T(300, 330, '찰칵!', 70, 'j', ROSE), '#FFF5E6')
    + caption('밥 한 그릇 싹 비우고\n인증샷을 보냈다.'))
# 7 엄마 카톡
pages[7] = (page_bg() + header(7, TOTAL)
    + panel(chat_screen([('l', '사진 잘 받았다'), ('l', '잘 먹으니\n엄마가 좋네'), ('l', '다음 주에\n또 보낸다'), ('r', '엄마 ㅋㅋ ♥')], title='엄마'), '#4E4A5A')
    + caption('그날 밤 엄마한테도\n카톡이 왔다.'))
# 8 빈 통 돌려드리기
pages[8] = (page_bg() + header(8, TOTAL)
    + panel(f'<rect x="70" y="820" width="940" height="240" fill="#E5DAF0"/>' + fruits(430, 700)
            + char('momG', 260, 560, 1.0, 'joy', (8, 120)) + char('groom', 800, 560, 1.0, 'happy', (120, -8), flip=True)
            + hearts(6, (380, 200, 700, 380), '#FFB3C1', 15), '#F4ECFA')
    + caption('빈 통은 과일을 채워서\n직접 돌려드렸다.'))
# 9 정리
items = [('사진으로 인증하기', '먹는 모습이 제일 좋은 답장'), ('맛 후기는 구체적으로', '"계란말이가 최고였어요"'), ('빈 통은 채워서', '과일·간식 조금이면 충분'),
         ('목소리로 한 번 더', '짧은 전화가 오래 남아요'), ('배우자랑 같이 인사', '둘이 함께면 더 반가워요')]
p9 = page_bg() + header(9, TOTAL) + T(540, 230, '고마움 전하는 방법 5가지', 62, 'j')
cols = [ROSE, '#8FD3C1', '#F5B860', '#96B4EE', '#C59BE6']
for i, (a, b) in enumerate(items):
    y = 290 + i * 180
    p9 += f'<rect x="80" y="{y}" width="920" height="156" rx="50" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="160" cy="{y+78}" r="46" fill="{cols[i]}"/>'
    p9 += T(160, y + 98, str(i + 1), 56, 'j', '#fff') + T(240, y + 66, a, 50, 'j', INK, 'start') + T(240, y + 126, b, 44, 'g', '#7A6262', 'start')
p9 += T(540, 1250, '거창하지 않아도 마음은 전해져요', 46, 'g', ROSE)
pages[9] = p9
# 10 마무리
pages[10] = (page_bg('#FFE4E4') + header(10, TOTAL) + hearts(18, (40, 120, 1040, 700), '#FFD0D6', 379)
    + char('bride', 400, 470, 1.15, 'joy', (6, 120)) + char('groom', 690, 460, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="820" width="860" height="420" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 930, '예비 부모님 반찬 받아 봤다면?', 64, 'j') + T(540, 1040, '댓글로 자랑해 주세요', 72, 'j', ROSE) + T(540, 1150, '반찬 받은 예비 배우자에게 공유!', 48, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep37')
