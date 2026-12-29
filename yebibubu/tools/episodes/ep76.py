import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '카트에 이게 다 뭐야?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="{1060 - y}" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def milk_pile(x, y, n=9, s=.55):
    """딸기우유 팩 더미. (x, y) 는 맨 아랫줄 가운데."""
    out = ''; row = 0; k = 0
    while k < n:
        cnt = max(1, 4 - row)
        for i in range(cnt):
            if k >= n: break
            out += milk_carton(x + (i - (cnt - 1) / 2) * 90 * s * 1.1, y - row * 120 * s, s); k += 1
        row += 1
    return out


def shelf_bg():
    s = ''
    for r in range(3):
        yy = 180 + r * 200
        s += f'<rect x="70" y="{yy}" width="940" height="22" fill="#C9D6E0" stroke="{INK}" stroke-width="4"/>'
        for i in range(10):
            col = ['#F7A8BA', '#F2C66B', '#9CCB7E', '#96B4EE'][(i + r) % 4]
            s += f'<rect x="{100 + i * 92}" y="{yy - 90}" width="70" height="90" rx="8" fill="{col}" stroke="{INK}" stroke-width="3"/>'
    return f'<rect x="70" y="70" width="940" height="820" fill="#F4F1EA"/>' + s


pages = {}
# 1 훅: 신혼 첫 장보기, 카트에 딸기우유가 산더미
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 86, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 600, '#F8E0E5', 34, 380)
            + cart(360, 760, 1.0, full=False) + milk_pile(540, 760, 10, .62)
            + char('bride', 220, 640, .95, 'shock', (8, 110))
            + char('groom', 860, 640, .95, 'nervous', (100, 100), flip=True) + sweat(810, 470, 1.2)
            + bubble(100, 280, 440, '필요한 것만\n산다며!', 48, tail=(230, 440)), '#FFF4F6', 250, 1070)
    + caption('신혼집 첫 장보기,\n오빠 카트가 이상했다.', 1100))
# 2 거슬러: 장보기 전날 밤 목록 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '내일 장보기\n필요한 것만 사자!'), ('l', '응 목록 짤게~', '오빠'), ('r', '목록 보내 줘'), ('l', '1. 딸기우유\n2. 딸기우유', '오빠')], 52),
            '#4E4A5A', 70, 1060)
    + caption('장보기 전날 밤,\n목록부터 수상했다.'))
# 3 계산대: 긴 영수증
pages[3] = (page_bg()
    + panel(shelf_bg() + floor(890, '#D8D8DE')
            + receipt(660, 330, 190, 560)
            + char('bride', 290, 660, .85, 'blank', (8, 110))
            + char('groom', 870, 680, .75, 'smug', (8, 8), flip=True)
            + bubble(110, 110, 470, '딸기우유만\n열두 개?!', 48, tail=(300, 420)), '#EAF2FB', 70, 1060)
    + caption('영수증 절반이\n딸기우유였다.'))
# 4 추궁 카톡
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '오빠 우유\n안 먹잖아'), ('l', '응 안 먹어', '오빠'), ('r', '그럼 누가 먹어?'), ('l', '비밀~ㅎㅎ', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('물어볼수록\n오빠는 웃기만 했다.'))
# 5 예고: 야근하고 온 밤, 닫힌 냉장고 앞
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3D3B5C"/>' + floor(900, '#58557A')
            + fridge(620, 400, 300, 500)
            + char('bride', 330, 640, 1.0, 'nervous', (8, 100))
            + bubble(110, 110, 480, '야근하고 왔더니\n배고파…', 46, tail=(320, 420)), '#3D3B5C', 70, 1060)
    + caption('늦게 돌아온 밤.\n진짜 이유는 냉장고에…'))
# 6 결말: 냉장고 가득 딸기우유 + 쪽지
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 300, 980, 420), '#FFC9D2', 706)
            + fridge_open(330, 330, 380, 560,
                          ''.join(milk_carton(390 + i * 65, 525, .45) for i in range(5))
                          + ''.join(milk_carton(390 + i * 65, 705, .45) for i in range(5))
                          + memo_card(375, 735, 290, 120, ('야근한 날', '하나씩 꺼내 먹어'), -3))
            + char('bride', 210, 740, .6, 'joy', (8, 8)) + tears(210, 740, .6)
            + char('groom', 920, 740, .6, 'happy', (8, 8), flip=True)
            + bubble(200, 100, 680, '연애할 때 네가 야근하면\n늘 이거 사 갔잖아', 44, tail=(900, 520)), '#FFF0F3', 70, 1060)
    + caption('연애 때 야근하는 날마다\n오빠가 들고 오던 우유였다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 707)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '연인이 챙겨 준 간식은?', 62, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '신혼 장보기 앞둔 커플에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep76')
