import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-17 노출 실험(w1214): 1인칭 내레이션 음성 + 그림만(해설 칸 없음). 자막·훅은 voice_reel.py 가 그림 위아래 여백에 넣는다.
HOOK = '축가를 아버님이 하신대?'
# (내레이션, 감정) — 컷 하나에 한 문장. 답은 마지막 컷에서만.
NARR = [
    ('축가는 내가 부르마. 아버님이 마이크를 잡으셨다.', 'tense'),
    ('상견례를 마치고, 다 같이 간 노래방이었어.', 'narr'),
    ('문제는, 아버님이 소문난 음치라는 거였다.', 'plain'),
    ('게다가 축가는, 이미 내 친구가 맡기로 했거든.', 'tense'),
    ('우리 엄마는, 하객들 앞에서 그게 무슨 소리니!', 'bright'),
    ('오빠가 말려. 네가 말려. 우리는 또 싸웠다.', 'tense'),
    ('그사이 아버님은, 매일 밤 혼자 연습하셨대.', 'narr'),
    ('아버님, 왜 꼭 직접 부르고 싶으세요?', 'soft'),
    ('아버님은 말없이, 낡은 악보 한 장을 꺼내셨는데...', 'tense'),
    ('삼십 년 전 결혼식 날, 어머님께 못 부른 노래였다.', 'relief'),
]
Y0, Y1 = 50, 1300   # 그림 칸 (자막은 그림 밖 아래 여백)


def floor(y=1010, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="400" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def P(inner, bg, page='#FFF3EA'):
    return page_bg(page) + panel(inner, bg, Y0, Y1)


def ball(x, y, r=80):
    """노래방 미러볼"""
    s = f'<path d="M{x} 50 V {y - r}" stroke="{INK}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r}" fill="#DCE3F5" stroke="{INK}" stroke-width="6"/>'
    s += f'<g stroke="#8E97BC" stroke-width="4" fill="none"><ellipse cx="{x}" cy="{y}" rx="{r * .45}" ry="{r}"/><path d="M{x - r} {y} H {x + r} M{x - r * .86} {y - r * .5} H {x + r * .86} M{x - r * .86} {y + r * .5} H {x + r * .86}"/></g>'
    return s


def sheet(x, y, w, h, rot=-4, q=False):
    """낡은 악보. (x, y) 왼쪽 위"""
    s = f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#F3E2B6" stroke="{INK}" stroke-width="6"/>'
    for j in range(2):
        for i in range(4):
            yy = y + h * (.2 + j * .42) + i * h * .065
            s += f'<path d="M{x + 22} {yy} H {x + w - 22}" stroke="#A58C5A" stroke-width="3"/>'
        for k in range(4):
            nx, ny = x + w * (.2 + k * .2), y + h * (.22 + j * .42) + (k * 37 % 3) * h * .06
            s += f'<ellipse cx="{nx}" cy="{ny}" rx="11" ry="8" fill="{INK}"/><path d="M{nx + 10} {ny} V {ny - 34}" stroke="{INK}" stroke-width="4"/>'
    return s + '</g>'


pages = {}
# 1 훅: 마이크 잡은 아버님, 굳은 신부
pages[1] = P(speed(540, 640, '#FBD9DC', 44, 330) + floor(1060, '#E8D3D3')
    + char('dadB', 290, 780, 1.12, 'joy', (8, 120)) + mic(450, 905, 1.0)
    + char('bride', 790, 790, 1.08, 'shock', (150, 150), flip=True) + sweat(930, 660, 1.2)
    + bubble(110, 110, 620, '축가는\n내가 부르마!', 84, tail=(290, 590)), '#FFF0F0')
# 2 노래방
pages[2] = P(f'<path d="M540 230 L 120 1060 H 420 Z M540 230 L 660 1060 H 960 Z" fill="#6C5BA8" opacity=".5"/>' + floor(1040, '#5A4A86') + ball(540, 200, 90)
    + char('momB', 220, 800, .82, 'joy', (130, 8)) + char('groom', 540, 800, .88, 'joy', (130, 130)) + char('bride', 850, 800, .82, 'joy', (8, 130))
    + note(230, 420, 1.3, '#FFD86A') + note(830, 400, 1.3, '#FF9FB0') + T(540, 470, '상견례 뒤풀이!', 78, 'j', '#FFF'), '#4B3F78')
# 3 음치
pages[3] = P(speed(540, 660, '#DCE9F6', 40, 330) + floor(1060, '#CFDDE8')
    + char('dadB', 540, 740, 1.45, 'joy', (8, 120)) + mic(745, 900, 1.2)
    + T(290, 280, '삐이익!', 104, 'j', ROSE) .replace('<text', '<text transform="rotate(-9 290 280)"', 1)
    + T(800, 320, '꽈아악!', 104, 'j', '#5B6FB5').replace('<text', '<text transform="rotate(9 800 320)"', 1)
    + note(170, 480, 1.4, '#8E97BC') + note(910, 520, 1.4, '#8E97BC'), '#EEF5FB')
# 4 이미 맡은 친구
pages[4] = P(floor(1040, '#DDEBDD')
    + friend('f1', 300, 780, 1.08, 'joy', (8, 120)) + mic(450, 900, .95)
    + char('bride', 790, 780, 1.08, 'nervous', (8, 8)) + sweat(925, 650, 1.2)
    + bubble(110, 110, 680, '축가 연습\n벌써 시작했어!', 78, tail=(300, 590)), '#EEF7EE')
# 5 친정엄마 반대
pages[5] = P(speed(540, 660, '#FFE9B8', 40, 330) + floor(1060, '#F3DDB4') + char('momG', 330, 760, 1.45, 'shock', (8, 130))
    + char('bride', 810, 840, .95, 'nervous', (8, 8)) + sweat(935, 720, 1.1)
    + bubble(130, 110, 720, '하객이 몇 분인데\n안 된다!', 80, tail=(330, 520)), '#FFF7E0')
# 6 싸움
pages[6] = P(floor(1060, '#F0D2CC') + storm(540, 290, 1.5)
    + char('groom', 285, 780, 1.12, 'shock', (8, 130)) + char('bride', 790, 780, 1.12, 'blank', (130, 8))
    + T(265, 530, '네가 말려!', 64, 'j', INK) + T(815, 530, '오빠가 말려!', 64, 'j', ROSE), '#FFE9E4')
# 7 밤마다 연습
pages[7] = P(f'<circle cx="840" cy="210" r="70" fill="#FFE9A8" stroke="{INK}" stroke-width="5"/><circle cx="870" cy="192" r="60" fill="#4A5078"/>'
    + floor(1060, '#6B6F98')
    + char('dadB', 480, 730, 1.3, 'nervous', (8, 120)) + mic(665, 875, 1.1)
    + T(300, 240, '아~ 아~', 100, 'j', '#FFF') + T(300, 360, '(한 번 더)', 58, 'j', '#C9CDEB')
    + note(860, 470, 1.3, '#FFD86A') + note(180, 520, 1.1, '#FF9FB0'), '#4A5078', '#E6E4F2')
# 8 여쭤보기
pages[8] = P(floor(1040, '#E9D6BE')
    + char('bride', 295, 780, 1.08, 'nervous', (40, 40))
    + char('dadB', 785, 780, 1.08, 'blank', (8, 8), flip=True)
    + cafe_table(1010, 110, 970)
    + bubble(120, 120, 620, '왜 꼭\n직접 부르세요?', 78, tail=(295, 600)) + T(800, 450, '…', 130, 'j', INK), '#FFF5E6')
# 9 예고: 낡은 악보
pages[9] = P(floor(1060, '#E7D3BD') + speed(540, 720, '#FBE7D6', 40, 300)
    + char('dadB', 540, 600, 1.45, 'nervous', (40, 40))
    + sheet(395, 850, 290, 220) + T(200, 300, '스윽', 84, 'j', INK) + T(850, 350, '?', 170, 'j', ROSE), '#FFF1E4')
# 10 결말: 어머님 앞에서 부르는 노래
pages[10] = P(floor(1060, '#F3E1C6') + hearts(18, (90, 380, 990, 1000), '#FFC9D2', 64)
    + char('dadB', 290, 760, 1.12, 'joy', (8, 120)) + mic(450, 885, 1.0)
    + char('momB', 790, 760, 1.12, 'joy', (40, 40)) + tears(790, 760, 1.12)
    + note(520, 540, 1.3, ROSE) + note(600, 620, .9, '#FFB84D') + sheet(440, 1080, 210, 150, 6)
    + bubble(110, 110, 760, '여보, 그때 떨려서\n못 부른 거야', 78, tail=(290, 560)), '#FFF0F3', '#FFF5D8')

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep64')
