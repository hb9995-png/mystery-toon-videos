import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '부케에서 꽃을 왜 빼?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def arch(x=540, y=900, w=700, h=620):
    """식장 꽃 아치."""
    s = f'<path d="M{x - w / 2} {y} V {y - h + w / 2} A {w / 2} {w / 2} 0 0 1 {x + w / 2} {y - h + w / 2} V {y}" fill="none" stroke="#F4C6D0" stroke-width="34"/>'
    import math
    for i in range(11):
        a = math.pi * i / 10
        s += flower(x - math.cos(a) * w / 2, y - h + w / 2 - math.sin(a) * w / 2, .8, ['#FFB3C1', '#FFFFFF'][i % 2])
    return s


pages = {}
# 1 훅: 오빠가 부케에서 꽃을 뽑는 장면 + 질문
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 104, 'j', INK)
    + panel(floor(900, '#F3E6D6') + speed(540, 560, '#FFE8EC', 34, 380)
            + char('bride', 290, 600, 1.0, 'shock', (8, 130))
            + bouquet(560, 700, 1.0, missing=True)
            + char('groom', 800, 600, 1.0, 'nervous', (8, 120), flip=True) + sweat(690, 470, 1.1)
            + flower(620, 500, 1.2, '#E06C7A', 20, 110), '#FFF5E6', 250, 1070)
    + caption('부케 넘기기 5분 전,\n오빠가 꽃을 뽑았다.', 1100))
# 2 배경: 부케는 친한 친구가 받기로
pages[2] = (page_bg()
    + panel(cafe_table(860) + char('bride', 330, 560, .95, 'happy', (8, 120))
            + friend('f1', 750, 560, .95, 'joy', (8, 120), flip=True)
            + bouquet(540, 300, .9) + hearts(6, (380, 160, 700, 230), '#FFC9D2', 471)
            + bubble(640, 120, 340, '부케는\n내가 받을게!', 46, tail=(760, 420)), '#FFF5E6', 70, 1060)
    + caption('부케는 제일 친한\n친구가 받기로 했다.'))
# 3 오빠의 수상한 부탁
pages[3] = (page_bg()
    + panel(floor(900, '#E9D6BE') + char('groom', 330, 600, 1.0, 'nervous', (8, 120))
            + bubble(120, 140, 420, '꽃 한 송이만\n빼 주면 안 돼?', 50, tail=(330, 440))
            + char('bride', 770, 600, 1.0, 'blank', (8, 130), flip=True) + bouquet(650, 720, .9)
            + T(800, 300, '?', 120, 'j', ROSE), '#EEEAFB', 70, 1060)
    + caption('그런데 오빠가 자꾸\n한 송이만 달라고 했다.'))
# 4 갈등 폭발
pages[4] = (page_bg()
    + panel(floor(900, '#E9D6BE') + storm(540, 230, 1.0)
            + char('bride', 290, 600, 1.0, 'shock', (8, 130)) + bouquet(420, 720, .85)
            + bubble(90, 130, 330, '친구 거잖아!', 52, tail=(250, 430))
            + char('groom', 790, 600, 1.0, 'nervous', (100, -8), flip=True) + sweat(690, 500, 1.2)
            + bubble(660, 130, 330, '딱 한 송이만…', 48, tail=(800, 430)), '#FFF5E6', 70, 1060)
    + caption('식 끝나고 줄 부케에서\n꽃을 빼자고?'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(900, '#E9D6BE') + arch(540, 900, 760, 680)
            + char('bride', 330, 600, 1.0, 'smug', (8, 130))
            + char('groom', 750, 600, 1.0, 'nervous', (8, -8), flip=True)
            + T(540, 330, '…', 100, 'j', INK), '#FFF0F3', 70, 1060)
    + caption('그 한 송이가 필요했던\n진짜 이유는…'))
# 6 결말: 말려서 액자로
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(10, (100, 140, 980, 340), '#FFC9D2', 476) + floor(900, '#F3E6D6')
            + frame(360, 180, 320, 300, flower(520, 290, 1.3, rot=-15, stem=90, dried=True) + T(520, 440, '우리 결혼식', 32, 'g', '#7A6262'))
            + char('bride', 250, 640, .92, 'joy', (8, 130)) + tears(250, 640, .92)
            + char('groom', 830, 640, .92, 'joy', (130, -8), flip=True)
            + bubble(710, 150, 280, '말려서 평생\n걸어 두려고', 42, tail=(830, 470)), '#FFF0F3', 70, 1060)
    + caption('식 날 꽃 한 송이를\n액자로 남기려던 거였다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 477)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + bouquet(545, 610, .8)
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '부케는 누가 받았어요?', 72, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '부케 고민 중인 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep47')
