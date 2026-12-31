import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '벽을 왜 이 색으로?!'
MINT = '#8FD9C4'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="{1060 - y}" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def mint_wall(y0=70, y1=900, half=False):
    """민트색으로 칠한 신혼집 벽. half 면 오른쪽 절반만 칠해짐."""
    if half:
        return (f'<rect x="70" y="{y0}" width="940" height="{y1 - y0}" fill="#FAF8F2"/>'
                f'<path d="M520 {y0} H 1010 V {y1} H 560 q -30 -60 0 -120 q 30 -80 -10 -160 q -30 -90 0 -200 q 20 -80 -30 -160 Z" fill="{MINT}"/>')
    return f'<rect x="70" y="{y0}" width="940" height="{y1 - y0}" fill="{MINT}"/>'


pages = {}
# 1 훅: 흰색 하기로 한 벽이 온통 민트색
pages[1] = (page_bg('#E3F6F0')
    + T(540, 175, HOOK, 86, 'j', INK)
    + panel(mint_wall(250, 900) + floor(900, '#EAD8C0') + speed(540, 600, '#A8E3D3', 34, 380)
            + paint_can(520, 1000, 150, 120, MINT)
            + char('bride', 230, 650, .95, 'shock', (8, 110))
            + char('groom', 850, 650, .95, 'nervous', (8, 8), flip=True) + sweat(800, 480, 1.2)
            + paint_roller(960, 760, .9, 15, MINT)
            + bubble(110, 280, 440, '흰색 하기로\n했잖아!', 48, tail=(230, 440)), '#E3F6F0', 250, 1070)
    + caption('신혼집 도배하던 날,\n벽이 민트색이 됐다.', 1100))
# 2 거슬러: 전날 밤 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '벽은 무난하게\n흰색 하자!'), ('l', '응 내가 알아서\n할게~', '오빠'), ('r', '진짜 흰색이다?'), ('l', 'ㅎㅎ 믿어 봐', '오빠')], 52),
            '#4E4A5A', 70, 1060)
    + caption('칠하기 전날 밤,\n오빠 대답이 수상했다.'))
# 3 페인트 가게: 민트 견본만 잔뜩
pages[3] = (page_bg()
    + panel(f'<rect x="70" y="70" width="940" height="820" fill="#F4F1EA"/>' + floor(890, '#D8D8DE')
            + swatch_fan(700, 760, 1.4)
            + char('bride', 290, 660, .85, 'blank', (8, 110))
            + char('groom', 880, 690, .7, 'smug', (8, 120), flip=True)
            + bubble(110, 110, 470, '견본이 전부\n같은 색인데?!', 46, tail=(300, 420)), '#EAF2FB', 70, 1060)
    + caption('오빠가 고른 견본은\n죄다 민트색이었다.'))
# 4 추궁 카톡
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '왜 꼭 민트야?'), ('l', '비밀~', '오빠'), ('r', '말 안 하면\n흰색으로 덮는다'), ('l', '오늘 밤까지만\n기다려 줘', '오빠')], 52),
            '#4E4A5A', 70, 1060)
    + caption('물어볼수록\n오빠는 웃기만 했다.'))
# 5 예고: 밤, 오빠가 포장한 액자를 들고 옴
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3D3B5C"/>' + floor(900, '#58557A')
            + gift_box(560, 880, 200, 160, '#F7C8D2', '#FFD86A')
            + char('bride', 300, 640, 1.0, 'nervous', (8, 100))
            + char('groom', 860, 640, .9, 'happy', (100, 100), flip=True)
            + bubble(110, 110, 480, '이게 뭔데…?', 50, tail=(300, 420)), '#3D3B5C', 70, 1060)
    + caption('그날 밤 오빠가 내민 것.\n진짜 이유는 이 안에…'))
# 6 결말: 처음 만난 카페 사진, 벽이 같은 민트색
photo = (f'<rect x="318" y="298" width="444" height="304" fill="{MINT}"/>'
         + f'<rect x="420" y="520" width="240" height="20" fill="#E9C9A4" stroke="{INK}" stroke-width="3"/>'
         + char('bride', 460, 520, .3, 'joy', (8, 8)) + char('groom', 620, 520, .3, 'happy', (8, 8), flip=True)
         + T(540, 350, '첫 만남 ♥', 34, 'j', INK))
pages[6] = (page_bg('#FFF5D8')
    + panel(mint_wall(70, 900) + floor(900, '#F3E1C6') + hearts(8, (100, 640, 980, 760), '#FFFFFF', 806)
            + frame(300, 280, 480, 340, photo)
            + char('bride', 220, 760, .6, 'joy', (8, 8)) + tears(220, 760, .6)
            + char('groom', 870, 760, .6, 'happy', (8, 8), flip=True)
            + bubble(160, 100, 760, '우리 처음 만난 카페 벽,\n이 색이었잖아', 44, tail=(860, 640)), '#E3F6F0', 70, 1060)
    + caption('처음 만난 카페의 벽 색을\n오빠는 기억하고 있었다.'))
# 7 마무리
pages[7] = (page_bg('#E3F6F0') + hearts(18, (40, 60, 1040, 700), '#C8EEE2', 807)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '우리만 아는 추억의 색은?', 58, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '신혼집 꾸미는 커플에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep78')
