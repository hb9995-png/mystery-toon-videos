import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '결혼반지 어디 갔어?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="{1060 - y}" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def wall(y0=70, y1=880, col='#FAF3EC'):
    return f'<rect x="70" y="{y0}" width="940" height="{y1 - y0}" fill="{col}"/>'


def ghost_ring(x, y, s=1.0):
    """있어야 할 반지 자리: 점선 고리 + 물음표."""
    return (f'<ellipse cx="{x}" cy="{y}" rx="{60 * s}" ry="{48 * s}" fill="none" stroke="{ROSE}" stroke-width="{8 * s}" stroke-dasharray="{16 * s} {12 * s}"/>'
            + T(x, y + 22 * s, '?', 70 * s, 'j', ROSE))


def big_ring(x, y, s=1.0, text=''):
    """결말용 큰 반지: 안쪽 면에 각인 글씨."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-linejoin="round">'
            f'<ellipse cx="0" cy="0" rx="300" ry="170" fill="#F3D98A" stroke-width="7"/>'
            f'<ellipse cx="0" cy="14" rx="250" ry="128" fill="#FFF6DE" stroke-width="5"/>'
            f'<path d="M-250 14 A 250 128 0 0 1 250 14" fill="#EBC660" stroke-width="5"/>'
            f'<ellipse cx="0" cy="36" rx="232" ry="104" fill="#FFF6DE" stroke="none"/></g>'
            + T(x, y + 66 * s, text, 46 * s, 'j', '#9A6A1E'))


pages = {}
# 1 훅: 신혼 첫 주, 오빠 손가락에 반지가 없다
pages[1] = (page_bg('#FFE9EC')
    + T(540, 175, HOOK, 84, 'j', INK)
    + panel(wall(250, 900, '#FFF6EE') + floor(900, '#EAD8C0') + speed(540, 600, '#FFD1D8', 34, 380)
            + char('bride', 250, 650, .95, 'shock', (8, 120))
            + char('groom', 830, 650, .95, 'nervous', (-30, -30), flip=True) + sweat(780, 480, 1.2)
            + ghost_ring(640, 800, .9)
            + bubble(110, 280, 440, '반지 왜\n안 꼈어?!', 50, tail=(250, 440)), '#FFE9EC', 250, 1070)
    + caption('신혼 첫 주,\n오빠 손가락이 허전했다.', 1100))
# 2 거슬러: 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '반지 어디 있어?'), ('l', '어… 잠깐\n빼 뒀어', '오빠'), ('r', '어디에?'), ('l', '그게…\n말하기 좀 그래', '오빠')], 52),
            '#4E4A5A', 70, 1060)
    + caption('물어봤더니\n오빠 대답이 수상했다.'))
# 3 집 안 다 뒤지기
pages[3] = (page_bg()
    + panel(wall(70, 880) + floor(880) + sofa(600, 650, 360, '#B7C4D9')
            + drawer_chest(110, 560, 230, 310, 3, '#E8C99A', open_top=True)
            + char('groom', 450, 740, .62, 'nervous', (8, 8)) + sweat(410, 620, .9)
            + char('bride', 790, 700, .8, 'blank', (120, 40))
            + bubble(440, 110, 500, '소파 밑에도\n없잖아!', 46, tail=(790, 420)), '#FFF6EE', 70, 1060)
    + caption('집을 다 뒤져도\n반지는 없었다.'))
# 4 추궁 카톡
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '잃어버린 거지?'), ('l', '아니야!\n절대 아니야', '오빠'), ('r', '그럼 어딨는데'), ('l', '금요일까지만\n기다려 줘', '오빠')], 52),
            '#4E4A5A', 70, 1060)
    + caption('오빠는 금요일만\n기다려 달라고 했다.'))
# 5 예고: 금요일 밤, 작은 상자
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3D3B5C"/>' + floor(900, '#58557A')
            + gift_box(560, 880, 170, 140, '#F7C8D2', '#FFD86A')
            + char('bride', 300, 640, 1.0, 'nervous', (8, 100))
            + char('groom', 860, 640, .9, 'happy', (100, 100), flip=True)
            + bubble(110, 110, 480, '이게 뭔데…?', 50, tail=(300, 420)), '#3D3B5C', 70, 1060)
    + caption('금요일 밤 오빠가 내민 상자.\n진짜 이유는 이 안에…'))
# 6 결말: 반지 안쪽에 처음 만난 날 각인
pages[6] = (page_bg('#FFF5D8')
    + panel(wall(70, 900, '#FFF0D2') + floor(900, '#F3E1C6') + hearts(8, (100, 620, 980, 760), '#FFFFFF', 806)
            + big_ring(540, 470, 1.0, '처음 만난 날 ♥') + sparkle(880, 300, 1.2) + sparkle(200, 360, .9)
            + char('bride', 220, 790, .55, 'joy', (8, 8)) + tears(220, 790, .55)
            + char('groom', 870, 790, .55, 'happy', (8, 8), flip=True)
            + bubble(150, 100, 780, '반지 안쪽에 우리\n처음 만난 날 새기고 왔어', 44, tail=(860, 660)), '#FFF5D8', 70, 1060)
    + caption('반지 안쪽에 처음 만난 날을\n새기러 맡겼던 거였다.'))
# 7 마무리
pages[7] = (page_bg('#FFE9EC') + hearts(18, (40, 60, 1040, 700), '#FFD1D8', 807)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '반지에 새기고 싶은 말은?', 58, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '반지 고르는 커플에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep80')
