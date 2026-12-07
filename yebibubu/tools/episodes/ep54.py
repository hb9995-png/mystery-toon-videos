import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '또 똑같은 거 시켰어?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def table2(y=860):
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><rect x="250" y="{y}" width="580" height="50" rx="16" fill="#E9C9A4"/>'
            f'<rect x="520" y="{y + 50}" width="40" height="160" fill="#C9A07A"/></g>')


pages = {}
# 1 훅: 카페에서 같은 음료·같은 케이크
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(floor(930, '#F3E6D6') + speed(540, 600, '#FFE8EC', 34, 380)
            + char('bride', 220, 620, .9, 'shock', (8, 130)) + sweat(320, 510, 1.1)
            + char('groom', 860, 620, .9, 'shock', (130, 8), flip=True) + sweat(760, 510, 1.1)
            + table2(880) + drink(430, 880, .95) + drink(650, 880, .95) + cake_slice(540, 870, .8)
            + bubble(330, 290, 420, '딸기 라테\n두 잔이요!', 46, tail=(540, 470)), '#FFF5E6', 250, 1070)
    + caption('따로 주문했는데\n또 똑같다.'))
# 2 같은 말 동시에
pages[2] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('bride', 300, 600, .95, 'blank', (8, -8)) + char('groom', 780, 600, .95, 'blank', (8, -8), flip=True)
            + bubble(330, 170, 420, '배고프다…', 58, tail=(320, 400))
            + bubble(330, 170, 420, '배고프다…', 58, tail=(760, 400))
            + T(540, 330, '(동시에)', 44, 'g', '#7A6262'), '#EAF2FB', 70, 1060)
    + caption('하는 말도\n타이밍까지 같다.'))
# 3 입맛: 오이 싫던 오빠가 오이 김밥
pages[3] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('groom', 540, 580, 1.0, 'joy', (8, 120))
            + ''.join(f'<g stroke="{INK}" stroke-width="5"><circle cx="{cx}" cy="820" r="52" fill="#2F3A2F"/><circle cx="{cx}" cy="820" r="38" fill="#fff"/>'
                      f'<rect x="{cx - 14}" y="802" width="28" height="18" fill="#7CC36A" stroke-width="3"/><rect x="{cx - 18}" y="824" width="20" height="14" fill="#F2C66B" stroke-width="3"/></g>' for cx in (720, 840))
            + T(780, 920, '오이 김밥', 48, 'j', '#4E7A3E')
            + bubble(130, 140, 380, '오이 싫다며?', 50, tail=(260, 340))
            + bubble(620, 160, 320, '이제\n괜찮아!', 50, tail=(620, 420)), '#FFF5E6', 70, 1060)
    + caption('내가 좋아하는 걸\n오빠도 먹기 시작했다.'))
# 4 하품 옮음
pages[4] = (page_bg()
    + panel(floor(880, '#E9D6BE') + sofa(280, 700, 520)
            + char('bride', 400, 560, .85, 'blank', (130, 8)) + char('groom', 680, 560, .85, 'blank', (8, 130), flip=True)
            + T(400, 300, '하아암~', 56, 'j', '#7A6262') + T(700, 250, '하아암~', 56, 'j', '#7A6262'), '#EAF2FB', 70, 1060)
    + caption('하품도 꼭\n같이 한다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('momG', 330, 600, .95, 'shock', (8, 120)) + phone(420, 600, 150, 250)
            + char('bride', 780, 610, .85, 'nervous', (8, 8), flip=True) + sweat(690, 500, 1.1)
            + bubble(560, 150, 400, '엄마, 왜\n그렇게 봐?', 46, tail=(770, 410)), '#FFF5E6', 70, 1060)
    + caption('우리 사진을 본\n엄마가 한 말은…'))
# 6 결말: 웃는 얼굴까지 똑같네
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 140, 980, 330), '#FFC9D2', 541) + floor(900, '#F3E6D6')
            + frame(120, 380, 500, 440, '', '#E06C7A')
            + char('bride', 280, 560, .58, 'joy', (8, -8)) + char('groom', 460, 555, .58, 'joy', (8, -8))
            + char('momG', 820, 610, .9, 'joy', (8, 130), flip=True)
            + bubble(560, 140, 420, '둘이 웃는 게\n똑같네!', 50, tail=(810, 400)), '#FFF0F3', 70, 1060)
    + caption('닮아 가는 건\n같은 편이 된다는 것.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 547)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '우리 커플도', 76, 'j') + T(540, 1030, '닮아 가는 중?', 72, 'j', ROSE)
    + T(540, 1140, '나랑 닮아 가는 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep54')
