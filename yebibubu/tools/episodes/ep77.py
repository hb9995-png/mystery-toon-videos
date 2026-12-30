import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '새해 10분 전에 어디 가?!'


def floor(y=900, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def wall_clock(x, y, r=90, hh=11.8, mm=50):
    """벽시계. (x, y) 가운데. hh 시, mm 분."""
    import math
    s = (f'<g stroke="{INK}" stroke-width="6"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
         f'<circle cx="{x}" cy="{y}" r="{r * .82}" fill="none" stroke="#E3D6D6" stroke-width="3"/></g>')
    for i in range(12):
        a = math.radians(i * 30)
        s += f'<circle cx="{x + math.sin(a) * r * .72}" cy="{y - math.cos(a) * r * .72}" r="{r * .05}" fill="{INK}"/>'
    ah = math.radians(hh * 30); am = math.radians(mm * 6)
    s += f'<path d="M{x} {y} L {x + math.sin(ah) * r * .45} {y - math.cos(ah) * r * .45}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<path d="M{x} {y} L {x + math.sin(am) * r * .7} {y - math.cos(am) * r * .7}" stroke="{ROSE}" stroke-width="7" stroke-linecap="round"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="{r * .08}" fill="{INK}"/>'


def coat(x, y, s=1.0, col='#8C6A4E'):
    """신랑이 걸친 외투 (어깨 위로 걸친 모습). (x, y) 옷깃 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M-120 0 q -40 120 -30 300 h 90 l 60 -260 l 60 260 h 90 q 10 -180 -30 -300 q -60 -30 -120 -10 q -60 -20 -120 10 z" fill="{col}" fill-opacity=".92"/>'
            f'<path d="M-60 -6 l 60 60 l 60 -60" fill="none" stroke-width="5"/></g>')


def bungeo(x, y, s=1.0, rot=0):
    """붕어빵 한 마리."""
    return (fish(x, y, s, '#D99A4E', rot)
            + f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="#B57A36" stroke-width="3" fill="none">'
            f'<path d="M5 -25 q 10 25 0 50 M30 -22 q 10 22 0 44"/></g>')


def paper_bag(x, y, w=220, h=240, label='붕어빵'):
    """종이봉투. (x, y) 왼쪽 위."""
    return (f'<g stroke="{INK}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M{x} {y + 30} L {x + 20} {y + h} H {x + w - 20} L {x + w} {y + 30} Z" fill="#E8C99A"/>'
            f'<path d="M{x} {y + 30} l 25 -30 h {w - 50} l 25 30" fill="#D9B482"/></g>'
            + T(x + w / 2, y + h * .62, label, 40, 'j', '#8C5A2E')
            + f'<path d="M{x + 70} {y - 20} q 10 -30 0 -60 M{x + 120} {y - 20} q 10 -30 0 -60 M{x + 170} {y - 20} q 10 -30 0 -60" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>')


def tv(x, y, w=300, h=200, text='23:58'):
    """카운트다운 TV."""
    return (f'<g stroke="{INK}" stroke-width="6"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#3A3542"/>'
            f'<rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h - 32}" rx="10" fill="#2C4A7A"/>'
            f'<path d="M{x + w / 2 - 50} {y + h + 40} h 100 M{x + w / 2} {y + h} v 40"/></g>'
            + T(x + w / 2, y + h / 2 + 24, text, 64, 'j', '#FFF0B8'))


pages = {}
# 1 훅: 새해 10분 전, 외투 걸치고 현관으로 가는 오빠, 신부 충격
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 80, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 620, '#F8E0E5', 34, 300)
            + door(790, 330, 200, 570)
            + wall_clock(620, 380, 80, 11.83, 50)
            + char('bride', 250, 640, .95, 'shock', (150, 8))
            + char('groom', 800, 640, .95, 'nervous', (100, 100), flip=True)
            + sweat(730, 480, 1.1)
            + bubble(100, 290, 440, '지금 나간다고?!', 48, tail=(250, 430)), '#FFF4F6', 250, 1070)
    + caption('새해 10분 전,\n오빠가 현관으로 갔다.', 1100))
# 2 거슬러: 신혼 첫 연말, 둘이 소파에서 카운트다운 약속
pages[2] = (page_bg()
    + panel(floor(900) + sofa(260, 640, 560)
            + tv(760, 160, 220, 150, '12.31')
            + char('bride', 400, 600, .8, 'joy', (130, 8))
            + char('groom', 680, 600, .8, 'happy', (8, 120), flip=True)
            + bubble(110, 100, 560, '올해 마지막 순간은\n꼭 둘이 같이!', 44, tail=(380, 330)), '#FFF5E6', 70, 1060)
    + caption('신혼 첫 12월 31일,\n둘이 보내기로 했는데.'))
# 3 갑자기 폰 보고 외투
pages[3] = (page_bg()
    + panel(floor(900, '#E9D6BE')
            + wall_clock(540, 230, 80, 11.83, 50)
            + char('bride', 260, 640, .9, 'blank', (8, 8))
            + T(260, 360, '?', 100, 'j', ROSE)
            + char('groom', 790, 640, .9, 'nervous', (130, 8), flip=True)
            + phone(560, 600, 140, 240, '#DCE9F6')
            + bubble(640, 330, 340, '금방\n올게!', 46, tail=(780, 470)), '#EAF2FB', 70, 1060)
    + caption('폰을 보더니\n급하게 뛰쳐나갔다.'))
# 4 전화도 안 받는 오빠
pages[4] = (page_bg()
    + panel(floor(900, '#F1D9DE') + speed(540, 520, '#F8E0E5', 34, 300)
            + tv(700, 150, 260, 170, '23:55')
            + char('bride', 380, 640, .95, 'shock', (150, 8))
            + phone(560, 560, 160, 280, '#FFE1E6', T(640, 720, '부재중\n3', 36, 'j', ROSE))
            + bubble(90, 110, 500, '전화는 왜\n안 받는 거야!', 46, tail=(330, 400)), '#FFF0E8', 70, 1060)
    + caption('5분, 8분…\n전화도 받지 않았다.'))
# 5 예고: 카운트다운 직전 문이 열림
pages[5] = (page_bg('#2E2A3A')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3B3650"/>'
            + tv(120, 140, 300, 190, '3, 2…')
            + door(640, 360, 240, 540)
            + f'<path d="M640 360 L 560 380 V 920 L 640 900 Z" fill="#FFF0B8" opacity=".55"/>'
            + char('bride', 300, 660, .9, 'nervous', (100, 100))
            + T(760, 300, '삐리릭!', 56, 'j', '#FFF0B8'), '#3B3650', 70, 1060)
    + caption('카운트다운 직전 문이 열렸다.\n진짜 이유는 봉투 안에…', 1100))
# 6 결말: 붕어빵 봉투, 처음 만난 겨울
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + snow(30, (80, 80, 1000, 880), 777)
            + hearts(6, (100, 120, 980, 300), '#FFC9D2', 778)
            + char('bride', 300, 640, .85, 'joy', (130, 8)) + tears(300, 640, .85)
            + char('groom', 780, 640, .85, 'happy', (8, 120), flip=True)
            + paper_bag(440, 700, 200, 210)
            + bungeo(540, 690, .55, -15)
            + bubble(560, 100, 420, '처음 만난\n그 겨울처럼!', 44, tail=(760, 370)), '#FFF0F3', 70, 1060)
    + caption('처음 만난 해, 붕어빵 줄에서\n같이 맞은 새해처럼.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 779)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '둘만의 새해 의식 있어?', 62, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '새해 같이 맞을 커플에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep77')
