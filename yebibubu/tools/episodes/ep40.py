import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

TOTAL = 9
QS = [  # (질문, A, B, 신부 선택, 신랑 선택, 해설)
    ('트리는?', '거실 가득\n큰 트리', '식탁 위\n작은 트리', 'A', 'B', '나는 큰 트리,\n오빠는 작은 트리.'),
    ('연말 모임은?', '친구들 불러\n북적북적', '둘이서\n조용히', 'B', 'B', '둘 다 B.\n친구들이 서운해했다.'),
    ('선물은?', '몰래 준비한\n깜짝 선물', '같이 가서\n고르기', 'A', 'A', '둘 다 A.\n같은 목도리를 샀다.'),
    ('31일 밤은?', '밖에서\n카운트다운', '이불 속에서\nTV 보기', 'A', 'B', '나는 나가자,\n오빠는 이불 밖은 위험.'),
    ('새해 첫날은?', '해돋이\n보러 가기', '푹 자고\n늦잠 자기', 'B', 'A', '오빠가 알람을\n다섯 개 맞췄다.'),
    ('새해 다짐은?', '각자\n하나씩', '둘이 같이\n하나', 'B', 'B', '둘 다 B.\n"매일 같이 산책하기"'),
]
A_BG, B_BG = '#FFE1E6', '#D9F2EA'
import random as _r
_r.seed(40)
_pts = [(_r.randint(90, 990), _r.randint(460, 640), _r.randint(8, 16)) for _ in range(60)]
_pts = [p for p in _pts if not (220 < p[0] < 390 or 690 < p[0] < 860)][:22]
SNOW = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#C9D6E8" stroke-width="3"/>' for x, y, r in _pts)

pages = {}
# 1 표지
pages[1] = (page_bg('#FFE9EC') + hearts(20, (40, 40, 1040, 1310), '#FFD3DA', 401)
    + f'<rect x="80" y="70" width="280" height="84" rx="42" fill="{ROSE}"/>' + T(220, 128, '밸런스 게임', 50, 'j', '#fff')
    + T(80, 265, '신혼 첫 연말', 100, 'j', INK, 'start') + T(80, 390, '둘 중 어느 쪽?', 100, 'j', ROSE, 'start')
    + panel(f'<rect x="70" y="440" width="470" height="680" fill="{A_BG}"/><rect x="540" y="440" width="470" height="680" fill="{B_BG}"/>'
            + T(305, 540, 'A', 110, 'j', ROSE) + T(775, 540, 'B', 110, 'j', '#3E9C83')
            + char('bride', 305, 790, 1.0, 'joy', (10, -40)) + char('groom', 775, 790, 1.0, 'smug', (40, -10), flip=True)
            + vs_badge(540, 760) + SNOW, '#FFF7EE', 440, 1110)
    + f'<rect x="70" y="1150" width="940" height="130" rx="65" fill="#fff" stroke="{ROSE}" stroke-width="6"/>' + T(540, 1235, '+ 마지막에 우리 둘의 결과', 58, 'j', INK))

# 2~7 질문
for i, (q, a, b, bride, groom, cap) in enumerate(QS):
    no = i + 2
    inner = f'<rect x="70" y="130" width="470" height="930" fill="{A_BG}"/><rect x="540" y="130" width="470" height="930" fill="{B_BG}"/>'
    inner += f'<rect x="100" y="160" width="880" height="130" rx="40" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    inner += f'<rect x="124" y="190" width="120" height="70" rx="35" fill="{ROSE}"/>' + T(184, 241, f'Q{i + 1}', 48, 'j', '#fff')
    inner += T(610, 246, q, 54, 'j', INK)
    for side, txt, cx, col in (('A', a, 305, ROSE), ('B', b, 775, '#3E9C83')):
        inner += f'<rect x="{cx - 200}" y="330" width="400" height="230" rx="36" fill="#fff" stroke="{col}" stroke-width="6"/>'
        inner += T(cx - 172, 382, side, 44, 'j', col, 'start') + T(cx, 455, txt, 50, 'j', INK)
    if bride == groom:
        cx = 305 if bride == 'A' else 775
        sh = 30 if cx == 305 else -15
        inner += char('bride', cx - 105 + sh, 820, .78, 'joy', (6, -50)) + char('groom', cx + 105 + sh, 815, .78, 'joy', (50, -6))
        inner += hearts(6, (cx - 200, 600, cx + 200, 680), '#FF9FB0', no + 400)
        other = 775 if cx == 305 else 305
        inner += T(other, 820, '(아무도 없음)', 50, 'g', '#9A9090')
    else:
        bx = 305 if bride == 'A' else 775; gx = 775 if bx == 305 else 305
        inner += char('bride', bx, 800, .95, 'smug' if i % 2 == 0 else 'happy', (8, -45), flip=bx > 540)
        inner += char('groom', gx, 800, .95, 'nervous' if i == 0 else 'happy', (45, -8), flip=gx > 540)
        inner += vs_badge(540, 760, 64)
    pages[no] = page_bg() + header(no, TOTAL) + panel(inner, '#FFF7EE') + caption(cap)

# 8 결과
res = page_bg('#FFF5D8') + speed(540, 900, '#FFE9B8', 40, 300) + header(8, TOTAL) + T(540, 240, '우리 둘의 결과', 80, 'j', INK)
res += f'<rect x="120" y="300" width="840" height="190" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
res += T(540, 380, '6개 중 같은 답은', 58, 'g', '#7A6262') + T(540, 460, '딱 3개!', 84, 'j', ROSE)
res += char('bride', 400, 820, 1.05, 'joy', (6, -40)) + char('groom', 680, 810, 1.05, 'joy', (40, -6)) + hearts(8, (300, 560, 780, 700), '#FF9FB0', 408)
res += f'<rect x="70" y="1150" width="940" height="140" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
res += T(540, 1240, '그래도 첫 연말은 따뜻했다!', 56, 'j', INK)
pages[8] = res

# 9 마무리
pages[9] = (page_bg('#FFE4E4') + header(9, TOTAL) + hearts(18, (40, 120, 1040, 700), '#FFD0D6', 409)
    + char('bride', 400, 470, 1.15, 'happy', (6, -40)) + char('groom', 690, 460, 1.15, 'smug', (40, -8))
    + f'<rect x="110" y="820" width="860" height="420" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 925, '댓글로 1A 2B 3A …', 74, 'j') + T(540, 1035, '예비 배우자 태그하기', 72, 'j', ROSE)
    + T(540, 1145, '우리 첫 연말은 어느 쪽일까?', 50, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep40')
