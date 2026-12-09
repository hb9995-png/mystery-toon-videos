import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '이걸 다 받아 왔어?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def shop_bag(x, y, w=150, h=170, col='#F4C6D0'):
    """종이 쇼핑백. (x, y) 가방 몸통 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M{x + w * .28} {y} q {w * .22} -70 {w * .44} 0" fill="none"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col}"/>'
            f'<rect x="{x + 20}" y="{y - 30}" width="{w * .5}" height="40" fill="#fff" transform="rotate(-8 {x + 40} {y})"/>'
            f'<rect x="{x + w * .45}" y="{y - 24}" width="{w * .45}" height="36" fill="#FFF7B8" transform="rotate(7 {x + w * .6} {y})"/></g>')


def pamphlets(x, y, n=6, w=220):
    """쌓인 안내 책자 더미. (x, y) 맨 아래 왼쪽."""
    cols = ('#F4C6D0', '#B7C4D9', '#FFF7B8', '#C9E4C0', '#E7D3F2', '#FFD9B8', '#F4C6D0', '#B7C4D9')
    s = ''
    for i in range(n):
        dx = (i * 37) % 30 - 15
        s += (f'<rect x="{x + dx}" y="{y - (i + 1) * 46}" width="{w}" height="44" rx="6" fill="{cols[i % 8]}" '
              f'stroke="{INK}" stroke-width="4" transform="rotate({(i * 13) % 9 - 4} {x + w / 2} {y - i * 46})"/>')
    return s


def booth(x, w, title, col):
    """박람회 부스 간판."""
    return (f'<rect x="{x}" y="130" width="{w}" height="90" rx="14" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            + T(x + w / 2, 190, title, 44, 'j', INK))


pages = {}
# 1 훅: 양손 가득 쇼핑백 + 책자 더미에 깜짝 놀란 신부
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 90, 'j', INK)
    + panel(floor(930, '#F3E6D6') + speed(540, 600, '#FFE8EC', 34, 380)
            + pamphlets(410, 930, 8, 230)
            + char('groom', 800, 620, .9, 'joy', (110, 110), flip=True)
            + shop_bag(620, 720, 120, 140) + shop_bag(880, 730, 120, 140, '#B7C4D9')
            + char('bride', 210, 640, .85, 'shock', (8, 130)) + sweat(300, 530, 1.1), '#FFF5E6', 250, 1070)
    + caption('웨딩 박람회 다녀온 날,\n거실이 책자로 덮였다.', 1100))
# 2 부스마다 상담
pages[2] = (page_bg()
    + panel(booth(110, 260, '드레스', '#F4C6D0') + booth(410, 260, '웨딩홀', '#B7C4D9') + booth(710, 260, '스튜디오', '#C9E4C0')
            + floor(880)
            + char('bride', 230, 620, .85, 'nervous', (8, 8)) + char('groom', 500, 620, .85, 'nervous', (8, 8))
            + clerk(860, 620, .9, 'happy', (130, 8), flip=True)
            + bubble(620, 260, 340, '오늘만\n이 조건!', 46, tail=(820, 440)), '#FFF0F3', 70, 1060)
    + caption('부스마다 앉으면\n"오늘만"이 쏟아진다.'))
# 3 사은품 줄
pages[3] = (page_bg()
    + panel(floor(880)
            + ''.join(friend('f2', 170 + i * 170, 660, .6, 'blank', (8, 8)) for i in range(2))
            + char('bride', 590, 620, .78, 'blank', (8, 8)) + char('groom', 850, 620, .78, 'blank', (8, 8), flip=True)
            + gift_box(140, 280, 200, 150, '#F4C6D0') + T(380, 330, '사은품 증정 줄', 50, 'j', ROSE, 'start'), '#EAF2FB', 70, 1060)
    + caption('사은품 받으려고\n줄을 또 섰다.'))
# 4 집에 와서 기절
pages[4] = (page_bg()
    + panel(floor(880) + sofa(250, 700, 580)
            + char('bride', 420, 580, .8, 'blank', (130, 8)) + char('groom', 660, 580, .8, 'blank', (8, 130), flip=True)
            + pamphlets(130, 1040, 5, 200) + pamphlets(760, 1040, 4, 200)
            + T(540, 260, '머리가 하얘…', 62, 'j', '#7A6262'), '#EAF2FB', 70, 1060)
    + caption('다 좋아 보여서\n아무것도 못 골랐다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(880)
            + char('bride', 300, 600, .95, 'nervous', (8, 120)) + memo_card(330, 720, 150, 110, ('',), rot=-6)
            + char('groom', 790, 600, .95, 'nervous', (120, 8), flip=True) + memo_card(600, 720, 150, 110, ('',), rot=6)
            + bubble(330, 140, 420, '꼭 하고 싶은 거\n하나씩만 적자', 44, tail=(540, 400)), '#FFF0F3', 70, 1060)
    + caption('책자 다 치우고\n쪽지에 적은 건…'))
# 6 결말: 둘이 같은 답
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 120, 980, 300), '#FFC9D2', 581) + floor(900, '#F3E6D6')
            + memo_card(190, 270, 320, 200, ('부모님이', '편하게 앉는 식'), rot=-5)
            + memo_card(570, 270, 320, 200, ('부모님 편한', '결혼식!'), rot=5)
            + char('bride', 330, 640, .85, 'joy', (8, 130)) + char('groom', 750, 640, .85, 'joy', (130, 8), flip=True)
            + T(540, 215, '같은 답!', 76, 'j', ROSE), '#FFF0F3', 70, 1060)
    + caption('기준 하나 정하니\n고르기가 쉬워졌다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 587)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '우리 결혼식에', 76, 'j') + T(540, 1030, '꼭 넣을 하나는?', 72, 'j', ROSE)
    + T(540, 1140, '박람회 같이 갈 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep58')
