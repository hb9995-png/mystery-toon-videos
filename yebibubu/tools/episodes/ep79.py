import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.6,2.5,2.5,2.6,3.0,3.0'
HOOK = '새해 새벽에 왜 깨워?!'
NIGHT = '#2E3558'
DAWN = '#5B5E8F'


def blanket(x0, y0, x1, y1, col='#F7C8D2'):
    """침대 위 이불. (x0, y0) 왼쪽 위, (x1, y1) 오른쪽 아래."""
    return (f'<path d="M{x0} {y0 + 30} Q {(x0 + x1) / 2} {y0 - 30} {x1} {y0 + 20} V {y1} H {x0} Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x0 + 60} {y0 + 80} q 60 -20 120 0 M {x0 + 240} {y0 + 70} q 60 -20 120 0" stroke="#E79AAE" stroke-width="5" fill="none"/>')


def bed(x0, y0, x1, y1):
    return (f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="20" fill="#C99A6B" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x0 - 30}" y="{y0 - 260}" width="40" height="{y1 - y0 + 260}" rx="14" fill="#B5845A" stroke="{INK}" stroke-width="6"/>')


def moon(x, y, r=60):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF1B0" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x + r * .45}" cy="{y - r * .25}" r="{r * .85}" fill="{NIGHT}"/>')


def star(x, y, s=1.0):
    return sparkle(x, y, s, '#FFF1B0')


def hill(y=860, col='#DCE6F2'):
    """눈 덮인 언덕 꼭대기."""
    return (f'<path d="M70 {y + 40} Q 300 {y - 60} 540 {y - 40} Q 800 {y - 30} 1010 {y + 30} V 1060 H 70 Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M70 {y + 130} Q 540 {y + 60} 1010 {y + 150}" stroke="#C3D2E4" stroke-width="6" fill="none"/>')


def town(y=860):
    """멀리 보이는 동네 불빛."""
    s = ''
    xs = [120, 210, 300, 700, 790, 880, 960]
    hs = [120, 170, 90, 150, 110, 180, 130]
    for x, h in zip(xs, hs):
        s += f'<rect x="{x - 40}" y="{y - h}" width="80" height="{h}" fill="#3F4670" stroke="{INK}" stroke-width="4"/>'
        for k in range(h // 45):
            s += f'<rect x="{x - 20}" y="{y - h + 20 + k * 45}" width="16" height="16" fill="#FFD86A"/><rect x="{x + 6}" y="{y - h + 20 + k * 45}" width="16" height="16" fill="#FFD86A"/>'
    return s


def cloud(x, y, s=1.0, col='#B9BCD6'):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5">'
            f'<path d="M-150 40 Q -170 -10 -110 -20 Q -100 -80 -30 -70 Q 10 -120 70 -80 Q 140 -90 140 -20 Q 190 -10 170 40 Z" fill="{col}"/></g>')


def sun(x, y, r=110, rays=True):
    s = ''
    if rays:
        import math
        for i in range(12):
            a = math.radians(i * 30)
            s += (f'<path d="M{x + math.cos(a) * (r + 25)} {y + math.sin(a) * (r + 25)} L {x + math.cos(a) * (r + 80)} {y + math.sin(a) * (r + 80)}" '
                  f'stroke="#FFB347" stroke-width="12" stroke-linecap="round"/>')
    return s + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FF9F5A" stroke="{INK}" stroke-width="6"/>'


def thermos(x, y, s=1.0):
    """보온병. (x, y) 바닥 가운데."""
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<rect x="-45" y="-200" width="90" height="200" rx="26" fill="#96B4EE"/>'
            f'<rect x="-38" y="-240" width="76" height="46" rx="12" fill="#E06C7A"/>'
            f'<path d="M-45 -120 H 45" stroke="#fff" stroke-width="8"/></g>')


pages = {}
# 1 훅: 새벽 깜깜한 방, 외투 입은 오빠가 이불을 걷음
pages[1] = (page_bg('#DDE0F2')
    + T(540, 175, HOOK, 84, 'j', INK)
    + panel(f'<rect x="70" y="250" width="940" height="820" fill="{NIGHT}"/>'
            + window(700, 300, 260, 260, sun=False) + moon(830, 400, 50)
            + speed(360, 720, '#4A5284', 30, 300)
            + bed(110, 820, 640, 960)
            + char('bride', 360, 700, .85, 'shock', (110, 110)) + blanket(130, 780, 630, 960)
            + char('groom', 840, 720, .95, 'happy', (100, 8), flip=True) + beanie(840, 720 - 95 * .95, 1.2 * .95)
            + scarf(840, 720, .95, '#96B4EE')
            + bubble(110, 280, 470, '지금 몇 시야?!', 48, tail=(320, 480)), NIGHT, 250, 1070)
    + caption('새해 첫날 새벽,\n오빠가 나를 깨웠다.', 1100))
# 2 거슬러: 전날 밤 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '내일은 늦잠\n푹 자자~'), ('l', '응응 일찍 자~', '오빠'), ('r', '근데 오빠는\n왜 안 자?'), ('l', '알람 맞추는 중ㅎㅎ', '오빠')], 50),
            '#4E4A5A', 70, 1060)
    + caption('전날 밤,\n오빠는 알람만 만졌다.'))
# 3 눈 오는 길을 끌려감
pages[3] = (page_bg('#DDE0F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="{NIGHT}"/>' + town(880) + hill(900)
            + snow(40, (90, 90, 990, 880), 79) + star(200, 180, .8) + star(900, 230, .6)
            + char('bride', 330, 650, .85, 'blank', (8, 60)) + scarf(330, 650 + 40, .85)
            + char('groom', 720, 650, .85, 'joy', (60, 120), flip=True) + beanie(720, 650 - 95 * .85, 1.2 * .85)
            + bubble(110, 110, 470, '추워 죽겠어!\n어디 가는데?', 46, tail=(320, 420)), NIGHT, 70, 1060)
    + caption('영문도 모르고\n동네 언덕까지 끌려갔다.'))
# 4 언덕 위: 구름만 잔뜩
pages[4] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="{DAWN}"/>'
            + cloud(260, 260, 1.3) + cloud(560, 330, 1.5) + cloud(850, 250, 1.2)
            + hill(880)
            + char('bride', 330, 700, .85, 'blank', (8, 8)) + scarf(330, 700 + 40, .85) + sweat(400, 560, 1.0)
            + char('groom', 730, 700, .85, 'nervous', (8, 110), flip=True) + beanie(730, 700 - 95 * .85, 1.2 * .85)
            + bubble(110, 350, 420, '해도 안\n보이잖아…', 44, tail=(250, 540)), DAWN, 70, 1060)
    + caption('하늘엔 구름만 잔뜩,\n해는 보이지 않았다.'))
# 5 예고: 오빠가 보온병과 쪽지를 꺼냄
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="{DAWN}"/>'
            + cloud(840, 230, 1.1) + hill(880)
            + thermos(560, 990, .8)
            + char('bride', 300, 700, .9, 'nervous', (8, 100)) + scarf(300, 700 + 40, .9)
            + char('groom', 790, 700, .9, 'happy', (100, 100), flip=True) + beanie(790, 700 - 95 * .9, 1.2 * .9)
            + memo_card(480, 590, 200, 130, ('', ''), 6)
            + bubble(420, 110, 440, '이거 기억나?', 48, tail=(780, 390)), DAWN, 70, 1060)
    + caption('오빠가 꺼낸 쪽지 한 장.\n진짜 이유는 여기에…'))
# 6 결말: 구름 사이로 해, 작년 새해에 내가 쓴 소원 쪽지
pages[6] = (page_bg('#FFF0D8')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#FFD9B0"/>'
            + sun(540, 330, 100) + cloud(250, 380, 1.1, '#FFE9D2') + cloud(850, 390, 1.1, '#FFE9D2')
            + hill(880, '#FFF3E6') + hearts(6, (100, 560, 980, 700), '#FFFFFF', 806)
            + memo_card(330, 470, 420, 190, ('결혼하면 첫 해돋이', '꼭 같이 보자!  -나'), -3)
            + char('bride', 250, 780, .6, 'joy', (8, 8)) + tears(250, 780, .6)
            + char('groom', 850, 780, .6, 'happy', (8, 8), flip=True)
            + bubble(110, 100, 860, '작년 새해에 네가 쓴 소원!', 46, tail=(820, 620)), '#FFD9B0', 70, 1060)
    + caption('작년 새해 내가 쓴 소원을\n오빠는 간직하고 있었다.'))
# 7 마무리
pages[7] = (page_bg('#FFF0D8') + hearts(18, (40, 60, 1040, 700), '#FFE0BF', 807)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '올해 둘이 꼭 할 한 가지는?', 56, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '새해 맞은 커플에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep79')
