import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '선물을 왜 똑같이 사?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def shelf(y=300):
    """매장 선반에 선물 상자들."""
    s = f'<rect x="70" y="{y + 150}" width="940" height="24" fill="#C99A6B" stroke="{INK}" stroke-width="5"/>'
    cols = ['#96B4EE', '#FFB3C1', '#9CCB7E', '#F2C66B', '#C59BE6', '#F08A6A']
    for i, c in enumerate(cols):
        s += gift_box(110 + i * 150, y + 40, 120, 110, c)
    return s


pages = {}
# 1 훅: 오빠가 똑같은 상자 두 개
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 90, 'j', INK)
    + panel(floor(900, '#F3E6D6') + speed(540, 600, '#FFE8EC', 34, 380)
            + char('bride', 260, 600, .95, 'shock', (8, 130)) + sweat(360, 490, 1.1)
            + char('groom', 760, 600, .95, 'smug', (8, 8), flip=True)
            + gift_box(600, 860, 150, 130, '#E06C7A') + gift_box(780, 860, 150, 130, '#E06C7A')
            + bubble(560, 280, 380, '이걸로 두 개\n주세요!', 46, tail=(720, 470)), '#FFF5E6', 250, 1070)
    + caption('양가 부모님 연말 선물을\n고르러 갔다.'))
# 2 한 시간째 고민
pages[2] = (page_bg()
    + panel(floor(880, '#E9D6BE') + shelf(90)
            + char('bride', 260, 660, .85, 'blank', (8, -8)) + char('groom', 800, 660, .85, 'blank', (8, -8), flip=True)
            + cart(400, 880, .8) + T(540, 380, '한 시간째…', 64, 'j', '#7A6262'), '#FFF5E6', 70, 1060)
    + caption('고르다 보니\n한 시간이 지났다.'))
# 3 서로 부모님 취향 모름
pages[3] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('bride', 280, 590, .95, 'happy', (8, 130))
            + char('groom', 760, 590, .95, 'nervous', (8, 8), flip=True) + sweat(660, 480, 1.2)
            + bubble(100, 130, 400, '어머님은 뭘\n좋아하셔?', 46, tail=(260, 390))
            + bubble(560, 160, 400, '음… 엄마는\n다 좋대…', 46, tail=(760, 410)), '#EAF2FB', 70, 1060)
    + caption('막상 물어보니\n우리 엄마 취향도 모른다.'))
# 4 포장은 둘 다 꽝
pages[4] = (page_bg()
    + panel(floor(860, '#E9D6BE')
            + char('bride', 270, 570, .9, 'nervous', (100, 100)) + ribbon_mess(270, 820, 1.1)
            + char('groom', 780, 570, .9, 'shock', (100, 100), flip=True) + ribbon_mess(780, 820, 1.1, '#96B4EE')
            + gift_box(450, 900, 180, 130, '#FFF8EE', '#E06C7A')
            + f'<path d="M470 900 l 40 -50 30 40 40 -60" fill="none" stroke="{INK}" stroke-width="5"/>', '#FFF5E6', 70, 1060)
    + caption('포장은 둘 다\n소질이 없다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('bride', 280, 600, .9, 'blank', (8, -8))
            + char('groom', 760, 600, .9, 'smug', (8, 130), flip=True)
            + gift_box(600, 860, 150, 130, '#E06C7A') + gift_box(780, 860, 150, 130, '#E06C7A')
            + bubble(500, 140, 440, '똑같이 사야\n하는 이유가 있어', 46, tail=(740, 400)), '#FFF5E6', 70, 1060)
    + caption('오빠가 똑같이 산\n진짜 이유는…'))
# 6 결말: 선물은 같게, 편지는 따로 둘이 같이
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 140, 980, 330), '#FFC9D2', 503) + floor(880, '#F3E6D6')
            + char('bride', 250, 580, .85, 'joy', (8, 130)) + char('groom', 830, 580, .85, 'joy', (8, 130), flip=True)
            + gift_box(380, 900, 150, 130, '#E06C7A') + gift_box(560, 900, 150, 130, '#E06C7A')
            + letter(340, 620, 210, 160, -6, '어머님께') + letter(540, 620, 210, 160, 6, '아버님께')
            + bubble(250, 130, 580, '선물은 똑같이,\n편지는 둘이 같이 따로!', 46), '#FFF0F3', 70, 1060)
    + caption('선물 비교 걱정은 덜고,\n마음은 편지에 담았다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 509)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '양가 선물,', 76, 'j') + T(540, 1030, '똑같이 해요?', 72, 'j', ROSE)
    + T(540, 1140, '연말 선물 고민 중인 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep50')
