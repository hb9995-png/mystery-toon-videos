import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '이 청첩장, 누구 줄 거야?!'


def floor(y=900, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def wallet(x, y, w=200, h=130, col='#7A5A44'):
    """반쯤 열린 지갑. (x, y) 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{col}"/>'
            f'<rect x="{x + 14}" y="{y + 18}" width="{w - 28}" height="{h * .4}" rx="8" fill="#9A7458"/></g>')


def open_invite(x, y, w=520, h=360, to='', body=''):
    """펼친 청첩장 속지. 받는 사람과 짧은 글."""
    return (f'<g stroke="{INK}" stroke-width="6" stroke-linejoin="round">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#FFF8F0"/>'
            f'<rect x="{x + 18}" y="{y + 18}" width="{w - 36}" height="{h - 36}" rx="12" fill="none" stroke="#F2C4CC" stroke-width="4"/></g>'
            + T(x + w / 2, y + 95, to, 50, 'j', ROSE) + T(x + w / 2, y + 185, body, 44, 'g', INK))


pages = {}
# 1 훅: 오빠 지갑에서 떨어진 청첩장 한 장, 신부 충격 + 식은땀 신랑
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 80, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 620, '#F8E0E5', 34, 300)
            + char('bride', 250, 640, .95, 'shock', (150, 8))
            + char('groom', 830, 640, .95, 'nervous', (100, 100), flip=True) + sweat(760, 500, 1.1)
            + wallet(560, 900, 170, 110)
            + invite_card(400, 840, 170, -12)
            + bubble(110, 290, 500, '지갑에 왜\n한 장을 숨겨?', 46, tail=(260, 470)), '#FFF4F6', 250, 1070)
    + caption('오빠 지갑에서\n청첩장 한 장이 떨어졌다.', 1100))
# 2 거슬러: 청첩장 봉투에 이름 쓰던 밤
pages[2] = (page_bg()
    + panel(floor(880) + envelope_pile(540, 930, 8, 751)
            + char('bride', 300, 600, .85, 'joy', (130, 8))
            + char('groom', 780, 600, .85, 'happy', (8, 120), flip=True)
            + bubble(130, 110, 520, '받을 사람 이름,\n하나씩 다 쓰자!', 44, tail=(320, 360)), '#FFF5E6', 70, 1060)
    + caption('청첩장 봉투에 이름 쓰던 밤,\n분명 수는 딱 맞았는데.'))
# 3 한 장 모자람 → 오빠가 몰래 한 장 빼 감
pages[3] = (page_bg()
    + panel(floor(900, '#E9D6BE')
            + char('bride', 280, 640, .9, 'blank', (8, 8))
            + T(280, 330, '?', 100, 'j', ROSE)
            + invite_card(120, 860, 150, 6) + invite_card(250, 880, 150, -4)
            + char('groom', 800, 640, .9, 'nervous', (130, 8), flip=True) + sweat(740, 500, 1.0)
            + invite_card(530, 720, 130, 15)
            + bubble(540, 110, 420, '아, 아무것도\n아니야!', 46, tail=(760, 360)), '#EAF2FB', 70, 1060)
    + caption('다음 날 세어 보니\n딱 한 장이 모자랐다.'))
# 4 추궁
pages[4] = (page_bg()
    + panel(floor(900, '#F1D9DE') + speed(540, 520, '#F8E0E5', 34, 300)
            + char('bride', 250, 640, .95, 'shock', (150, 8))
            + char('groom', 830, 640, .95, 'smug', (8, 8), flip=True)
            + bubble(90, 100, 420, '누구 거야?\n이름도 안 썼잖아!', 42, tail=(250, 390))
            + bubble(600, 100, 360, '비밀이야~\n나중에!', 44, tail=(810, 390)), '#FFF0E8', 70, 1060)
    + caption('누구 줄 거냐고 물어도\n오빠는 웃기만 했다.'))
# 5 예고: 잠든 오빠 옆 몰래 지갑 열기
pages[5] = (page_bg('#2E2A3A')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3B3650"/>'
            + f'<circle cx="860" cy="200" r="70" fill="#FFF0B8" stroke="{INK}" stroke-width="5"/>'
            + f'<path d="M520 820 q 250 -140 490 0 v 240 h -490 z" fill="#9FB3D9" stroke="{INK}" stroke-width="6"/>'
            + T(820, 740, 'Z z', 60, 'j', '#FFF0B8')
            + char('bride', 300, 640, .9, 'nervous', (100, 100))
            + invite_card(220, 860, 170, -6)
            + bubble(110, 110, 460, '딱 한 번만\n열어 볼게…', 46, tail=(300, 380)), '#3B3650', 70, 1060)
    + caption('오빠가 잠든 밤.\n진짜 이유는 봉투 안에…', 1100))
# 6 결말: 받는 사람은 '1년 뒤 우리'
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(8, (100, 520, 980, 640), '#FFC9D2', 752)
            + open_invite(280, 120, 520, 360, '1년 뒤 우리에게', '오늘처럼 계속\n같은 편이자!')
            + char('bride', 300, 720, .8, 'joy', (130, 8)) + tears(300, 720, .8)
            + char('groom', 790, 720, .8, 'happy', (8, -8), flip=True), '#FFF0F3', 70, 1060)
    + caption('받는 사람은\n1년 뒤의 우리였다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 753)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '1년 뒤 우리에게 한마디?', 62, 'j') + T(540, 1030, '댓글로 남겨 주세요', 70, 'j', ROSE)
    + T(540, 1140, '청첩장 준비하는 커플에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep75')
