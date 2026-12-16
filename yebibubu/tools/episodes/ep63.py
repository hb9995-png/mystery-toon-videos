import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-16 노출 실험(w1214): 1인칭 내레이션 음성 + 그림만(해설 칸 없음). 자막·훅은 voice_reel.py 가 그림 위아래 여백에 넣는다.
HOOK = '신혼집 비번, 알려 드려?'
# (내레이션, 감정) — 컷 하나에 한 문장. 답은 마지막 컷에서만.
NARR = [
    ('어머님이 신혼집 비밀번호를 물어보셨다.', 'tense'),
    ('결혼식 한 달 전, 도어락을 막 달았던 날이었어.', 'narr'),
    ('오빠는, 우리 엄마인데 뭐 어때, 하고 웃더라.', 'plain'),
    ('나는 싫었어. 연락도 없이 불쑥 오시면 어떡해.', 'tense'),
    ('그 얘길 들은 우리 엄마는, 그럼 나도 알려 줘!', 'bright'),
    ('비밀번호 하나 때문에, 우리는 대판 싸웠다.', 'tense'),
    ('밤새 뒤척이다, 내가 직접 말씀드리기로 했어.', 'narr'),
    ('어머님, 죄송해요. 비밀번호는 저희 둘만 알게요.', 'soft'),
    ('한참 말이 없던 어머님이, 쪽지를 꺼내셨는데…', 'tense'),
    ('시댁 새 비밀번호. 우리 결혼식 날짜였다.', 'relief'),
]
Y0, Y1 = 50, 1300   # 그림 칸 (자막은 그림 밖 아래 여백)


def floor(y=1010, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="400" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def P(inner, bg, page='#FFF3EA'):
    return page_bg(page) + panel(inner, bg, Y0, Y1)


def moon(x, y):
    return f'<circle cx="{x}" cy="{y}" r="70" fill="#FFE9A8" stroke="{INK}" stroke-width="5"/><circle cx="{x + 30}" cy="{y - 18}" r="58" fill="#4A5078"/>'


pages = {}
# 1 훅: 어머님의 한마디, 도어락 앞에서 굳은 신부
pages[1] = P(speed(540, 640, '#FBD9DC', 44, 330) + floor(1060, '#E8D3D3')
    + doorlock(478, 400, 135, 280)
    + char('momB', 280, 790, 1.08, 'happy', (8, 130))
    + char('bride', 790, 790, 1.08, 'shock', (150, 150), flip=True) + sweat(930, 660, 1.2)
    + bubble(110, 110, 640, '비밀번호 좀\n알려 줄래?', 76, tail=(280, 620)), '#FFF0F0')
# 2 도어락 단 날
pages[2] = P(floor() + door(390, 350, 300, 660) + doorlock(480, 590, 90, 180)
    + char('groom', 255, 800, 1.0, 'joy', (8, 130)) + char('bride', 815, 800, 1.0, 'joy', (130, 8))
    + sparkle(330, 170, 1.0) + sparkle(750, 170, 1.0) + T(540, 190, '우리 집!', 84, 'j', ROSE), '#FFF5E6')
# 3 오빠 태평
pages[3] = P(floor(1040, '#DDEBDD') + window(130, 420, 260, 300) + char('groom', 600, 740, 1.45, 'joy', (8, 130))
    + bubble(170, 110, 740, '우리 엄마인데\n뭐 어때~', 74, tail=(600, 500)), '#EEF7EE')
# 4 신부의 상상: 불쑥 문 열고 들어오는 어머님
pages[4] = P(floor(1040, '#E4DDF0') + door(130, 330, 330, 710)
    + char('momB', 290, 760, 1.0, 'joy', (130, 8))
    + char('bride', 775, 770, 1.1, 'shock', (120, 8)) + sweat(915, 650, 1.2)
    + T(700, 270, '불쑥!', 120, 'j', ROSE) + T(780, 390, '(상상)', 56, 'j', '#8E7FB0'), '#F3EEFA')
# 5 친정엄마도 참전
pages[5] = P(speed(540, 660, '#FFE9B8', 40, 330) + floor(1060, '#F3DDB4') + char('momG', 330, 760, 1.45, 'smug', (8, 130))
    + char('bride', 810, 840, .95, 'blank', (8, 8)) + sweat(935, 720, 1.1)
    + bubble(130, 110, 620, '그럼 나도\n알려 줘!', 84, tail=(330, 530)), '#FFF7E0')
# 6 대판 싸움
pages[6] = P(floor(1060, '#F0D2CC') + storm(540, 290, 1.5)
    + char('groom', 285, 780, 1.12, 'nervous', (8, 130)) + char('bride', 790, 780, 1.12, 'shock', (130, 8))
    + T(275, 520, '가족이잖아!', 56, 'j', INK) + T(805, 520, '우리 집이잖아!', 56, 'j', ROSE), '#FFE9E4')
# 7 잠 못 드는 밤
pages[7] = P(moon(820, 230) + T(250, 260, '…', 130, 'j', '#FFF') + T(540, 400, '뒤척 뒤척', 70, 'j', '#FFF')
    + char('bride', 540, 720, 1.45, 'nervous', (8, 8))
    + f'<path d="M70 900 Q 300 850 540 890 T 1010 880 V 1300 H 70 Z" fill="#F4C6D0" stroke="{INK}" stroke-width="6"/>'
    + f'<path d="M70 980 Q 300 930 540 970 T 1010 960" fill="none" stroke="#fff" stroke-width="16"/>', '#4A5078', '#E6E4F2')
# 8 직접 말씀드리기
pages[8] = P(floor(1040, '#E9D6BE')
    + char('bride', 295, 780, 1.08, 'nervous', (40, 40)) + sweat(425, 650, 1.1)
    + char('momB', 785, 780, 1.08, 'blank', (8, 8), flip=True)
    + cafe_table(1010, 110, 970)
    + bubble(120, 120, 660, '저희 둘만\n알고 싶어요…', 74, tail=(295, 600)), '#FFF5E6')
# 9 예고: 접힌 쪽지
pages[9] = P(floor(1060, '#E7D3BD') + speed(540, 720, '#FBE7D6', 40, 300)
    + char('momB', 540, 600, 1.45, 'blank', (40, 40))
    + f'<g transform="rotate(-4 540 910)" stroke="{INK}" stroke-width="6"><rect x="410" y="820" width="260" height="170" rx="12" fill="#FFF8EE"/><path d="M410 905 H 670" stroke="#E7D7DA"/></g>'
    + T(540, 935, '?', 100, 'j', ROSE) + T(200, 300, '스윽', 80, 'j', INK), '#FFF1E4')
# 10 결말
pages[10] = P(floor(1060, '#F3E1C6') + hearts(16, (90, 90, 990, 560), '#FFC9D2', 630)
    + char('momB', 285, 720, 1.08, 'joy', (8, 120))
    + char('bride', 790, 720, 1.08, 'joy', (120, 8)) + tears(790, 720, 1.08)
    + f'<g transform="rotate(-4 540 1035)"><rect x="385" y="910" width="310" height="250" rx="14" fill="#FFF8EE" stroke="{INK}" stroke-width="6"/>'
    + T(540, 980, '우리 집 비번', 46, 'g') + T(540, 1060, '너희 결혼식 날', 46, 'j', ROSE) + T(540, 1125, '언제든 와!', 46, 'g') + '</g>'
    + bubble(110, 110, 720, '너희랑 똑같이\n맞추려고 물어봤지~', 68, tail=(285, 550)), '#FFF0F3', '#FFF5D8')

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep63')
