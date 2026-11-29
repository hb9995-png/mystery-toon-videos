import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

TOTAL = 9


def tag(n, label):
    return (f'<rect x="100" y="160" width="{110 + len(label) * 50}" height="80" rx="40" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            + f'<circle cx="140" cy="200" r="28" fill="{ROSE}"/>' + T(140, 215, str(n), 40, 'j', '#fff')
            + T(184, 218, label, 46, 'j', INK, 'start'))


def scene(no, n, label, bg, inner, cap):
    return page_bg() + header(no, TOTAL) + panel(inner + tag(n, label), bg) + caption(cap)


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def passport(x, y, rot=-8):
    return (f'<g transform="translate({x} {y}) rotate({rot})" stroke="{INK}" stroke-width="5">'
            f'<rect x="-55" y="-75" width="110" height="150" rx="12" fill="#4A5578"/><circle cx="0" cy="-10" r="26" fill="none" stroke="#FFD86A" stroke-width="5"/></g>')


def bag(x, y, col='#FFB3C1'):
    return (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round"><path d="M{x + 30} {y} q 0 -60 50 -60 q 50 0 50 60" fill="none" stroke-width="7"/>'
            f'<rect x="{x}" y="{y}" width="160" height="170" rx="14" fill="{col}"/></g>')


def zzz(x, y):
    return T(x, y, 'Z', 70, 'j', '#7A8090') + T(x + 50, y - 50, 'z', 54, 'j', '#7A8090') + T(x + 90, y - 90, 'z', 40, 'j', '#7A8090')


pages = {}
# 1 표지
pages[1] = (page_bg('#FFE4E4') + hearts(22, (40, 40, 1040, 1310), '#FFD0D6', 381)
    + f'<rect x="80" y="70" width="240" height="84" rx="42" fill="{ROSE}"/>' + T(200, 128, '공감 주의', 50, 'j', '#fff')
    + T(80, 265, '신혼여행 가면', 108, 'j', INK, 'start') + T(80, 395, '생기는 일 7가지', 108, 'j', ROSE, 'start')
    + panel(sea(760) + palm(930, 960, .8) + plane(260, 560, .7)
            + char('bride', 420, 770, .8, 'joy', (6, 120)) + char('groom', 670, 770, .8, 'joy', (120, -8)), '#CFEFFF', 440, 1110)
    + f'<rect x="70" y="1150" width="940" height="130" rx="65" fill="#fff" stroke="{ROSE}" stroke-width="6"/>' + T(540, 1235, '+ 몇 개 공감했는지 댓글로', 58, 'j', INK))
# 2 짐
pages[2] = scene(2, 1, '가방이 안 닫힌다', '#FFF5E6',
    floor(880) + suitcase(520, 640, 320, 240, '#96B4EE')
    + ''.join(f'<rect x="{x}" y="{y}" width="90" height="40" rx="10" fill="{c}" stroke="{INK}" stroke-width="4" transform="rotate({r} {x} {y})"/>'
              for x, y, c, r in ((540, 630, '#FFB3C1', -10), (640, 615, '#F2C66B', 8), (740, 630, '#9CCB7E', -5)))
    + char('groom', 680, 420, .75, 'nervous', (8, -8)) + sweat(780, 300)
    + char('bride', 280, 620, .95, 'shock', (8, -8)),
    '가볍게 싼다고 했는데\n가방이 안 닫힌다.')
# 3 여권
pages[3] = scene(3, 2, '여권 어디 뒀지?', '#EEF1F7',
    floor(880, '#D9DEE8') + suitcase(820, 620, 160, 230, '#F2C66B')
    + char('groom', 260, 650, .85, 'shock', (8, -8)) + sweat(370, 500) + sweat(150, 480, .8)
    + char('bride', 630, 650, .85, 'smug', (8, 120), flip=True) + passport(470, 400),
    '공항에서 여권 찾다가\n심장이 한 번 멎는다.')
# 4 비행기
pages[4] = scene(4, 3, '이륙하자마자 기절', '#E8E4F4',
    f'<rect x="640" y="300" width="260" height="340" rx="120" fill="#CFE9FF" stroke="{INK}" stroke-width="8"/>'
    + f'<path d="M680 520 q 80 -60 180 -20" fill="none" stroke="#fff" stroke-width="10"/>'
    + f'<rect x="70" y="840" width="940" height="220" fill="#B9B2C4"/>'
    + char('bride', 260, 660, .8, 'blank', (8, -8)) + char('groom', 540, 660, .8, 'blank', (8, -8)) + zzz(330, 360),
    '설레서 못 잘 줄 알았는데\n타자마자 잠들었다.')
# 5 사진
pages[5] = scene(5, 4, '건진 사진이 없다', '#CFEFFF',
    sea(760) + palm(170, 960, .7)
    + char('bride', 790, 650, .85, 'joy', (130, -8), flip=True) + char('groom', 380, 660, .85, 'nervous', (8, 120)) + camera(520, 440, .6, False),
    '서로 찍어 준 사진,\n눈 감은 것만 남았다.')
# 6 신혼여행 오셨죠
pages[6] = scene(6, 5, '어딜 가도 티가 난다', '#FFF0E0',
    floor(880, '#F3E6D6') + clerk(840, 640, .85, 'happy', (8, 120), flip=True)
    + char('bride', 240, 670, .8, 'joy', (8, -8)) + char('groom', 480, 670, .8, 'happy', (8, -8))
    + bubble(560, 290, 380, '신혼여행\n오셨죠?', 50, (800, 440)),
    '커플 티셔츠도 안 입었는데\n다들 알아본다.')
# 7 기념품
pages[7] = scene(7, 6, '선물 고르다 하루 끝', '#F4ECFA',
    floor(880, '#E5DAF0') + bag(120, 720, '#FFB3C1') + bag(820, 720, '#96B4EE') + bag(860, 600, '#F2C66B')
    + char('bride', 380, 660, .85, 'nervous', (8, -8)) + char('groom', 660, 660, .85, 'nervous', (8, -8)) + sweat(490, 500) + sweat(770, 500),
    '양가 부모님 선물 고르다\n하루가 다 갔다.')
# 8 집에 와서
pages[8] = scene(8, 7, '벌써 다음 여행 얘기', '#FFF5E6',
    lamp(860, 330) + floor(900) + sofa(280, 700, 520) + suitcase(110, 690, 150, 200, '#96B4EE')
    + char('bride', 450, 560, .9, 'happy', (8, -8)) + char('groom', 650, 560, .9, 'joy', (8, -8), flip=True)
    + hearts(5, (440, 260, 660, 380), '#FFB3C1', 18),
    '집에 오자마자\n"다음엔 어디 갈까?"')
# 9 마무리
pages[9] = (page_bg('#FFE4E4') + header(9, TOTAL) + hearts(18, (40, 120, 1040, 700), '#FFD0D6', 389)
    + plane(220, 230, .55)
    + char('bride', 400, 470, 1.15, 'joy', (6, -40)) + char('groom', 690, 460, 1.15, 'happy', (40, -8))
    + f'<rect x="110" y="820" width="860" height="420" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 925, '몇 개 공감했어요?', 76, 'j') + T(540, 1035, '댓글로 번호 남기기', 76, 'j', ROSE)
    + T(540, 1145, '신혼여행 앞둔 예비 배우자에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep38')
