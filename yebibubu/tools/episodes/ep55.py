import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '이 반지 뭐야?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def coat(x, y, col='#C9A27A'):
    """옷걸이에 걸린 외투. (x, y) 옷걸이 고리."""
    return (f'<g stroke="{INK}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M{x} {y} q 0 -30 20 -30" fill="none"/><path d="M{x - 110} {y + 50} L {x} {y} L {x + 110} {y + 50}" fill="none"/>'
            f'<path d="M{x - 110} {y + 50} L {x - 140} {y + 380} H {x + 140} L {x + 110} {y + 50} Z" fill="{col}"/>'
            f'<path d="M{x} {y + 10} V {y + 380}"/><rect x="{x + 30}" y="{y + 230}" width="80" height="60" rx="8" fill="{col}"/></g>')


pages = {}
# 1 훅: 반지 상자를 든 신부, 당황한 신랑 + 질문
pages[1] = (page_bg('#E9E7F2')
    + T(540, 175, HOOK, 110, 'j', INK)
    + panel(floor(900, '#DCD7EA') + speed(540, 600, '#E4E0F2', 36, 330)
            + char('bride', 280, 600, 1.0, 'shock', (8, 140))
            + ring_box(530, 800, .45, rings=False)
            + char('groom', 820, 600, 1.0, 'nervous', (120, 120), flip=True) + sweat(720, 470, 1.2), '#F4F2FA', 250, 1070)
    + caption('오빠 외투 주머니에서\n반지 상자가 나왔다.', 1100))
# 2 배경: 세탁소 맡기려던 외투
pages[2] = (page_bg()
    + panel(floor(900) + coat(760, 230)
            + char('bride', 330, 600, 1.0, 'blank', (8, 130))
            + bubble(90, 110, 380, '주머니가\n왜 묵직하지?', 48, tail=(300, 430)), '#FFF5E6', 70, 1060)
    + caption('세탁소에 맡기려던 외투,\n주머니가 묵직했다.'))
# 3 낚아채는 오빠
pages[3] = (page_bg()
    + panel(floor(900) + speed(760, 560, '#FFE3C9', 30, 260)
            + char('bride', 300, 600, 1.0, 'shock', (8, 8))
            + char('groom', 780, 600, 1.0, 'nervous', (140, -8), flip=True) + sweat(690, 470, 1.1)
            + ring_box(590, 790, .4, rings=False)
            + bubble(560, 100, 430, '아, 아무것도\n아니야!!', 50, tail=(760, 420)), '#FFF0E8', 70, 1060)
    + caption('오빠가 번개처럼\n상자를 낚아챘다.'))
# 4 갈등: 며칠째 몰래 통화
pages[4] = (page_bg()
    + panel(floor(900) + door(110, 360, 200, 540)
            + char('bride', 210, 640, .9, 'blank', (8, 8)) + T(330, 330, '?', 110, 'j', ROSE)
            + char('groom', 760, 600, 1.0, 'nervous', (8, 150), flip=True)
            + phone(900, 440, 70, 120)
            + bubble(560, 110, 420, '응… 주말에…\n쉿! 몰라야 돼', 44, tail=(740, 420)), '#EEEAFB', 70, 1060)
    + caption('그날부터 오빠는\n몰래 통화만 했다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 300, 600, 1.0, 'nervous', (8, 8))
            + char('groom', 800, 600, 1.0, 'nervous', (8, 120), flip=True)
            + T(540, 260, '…', 100, 'j', INK), '#FFF0F3', 70, 1060)
    + caption('그 상자의\n진짜 정체는…'))
# 6 결말: 들킨 김에 그 자리에서 프러포즈
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 110, 980, 280), '#FFC9D2', 556)
            + char('bride', 250, 620, .95, 'joy', (8, 130)) + tears(250, 620, .95)
            + char('groom', 800, 660, .9, 'joy', (140, -8), flip=True)
            + ring_box(560, 640, .6) + sparkle(470, 420, .8) + sparkle(660, 400, .6)
            + bubble(600, 110, 390, '들킨 김에\n지금 할게.\n나랑 결혼해 줄래?', 40, tail=(800, 450)), '#FFF0F3', 70, 1060)
    + caption('주말에 하려던 프러포즈,\n들킨 김에 그 자리에서!'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 557)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '프러포즈 들킨 적 있어요?', 70, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '프러포즈 준비 중인 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep55')
