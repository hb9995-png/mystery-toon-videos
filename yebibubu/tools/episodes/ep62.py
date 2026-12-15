import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-15 노출 실험(w1214): 1인칭 내레이션 음성 + 그림만(해설 칸 없음). 자막·훅은 voice_reel.py 가 그림 위아래 여백에 넣는다.
HOOK = '상견례 중에 아빠가 왜 나가?'
# (내레이션, 감정) — 컷 하나에 한 문장. 답은 마지막 컷에서만.
NARR = [
    ('상견례 한창일 때, 우리 아빠가 말없이 나가 버렸다.', 'tense'),
    ('시작은 좋았어. 양가가 처음 만나는 날.', 'narr'),
    ('아버님이 웃으며, 우리 아들이 좀 무뚝뚝해요, 하셨지.', 'plain'),
    ('근데 아빠는 대답 대신, 오빠만 빤히 쳐다봤다.', 'tense'),
    ('음식이 나와도 아빠는 젓가락만 만지작거렸어.', 'narr'),
    ('오빠는 식은땀, 나는 탁자 밑에서 아빠 발을 툭.', 'narr'),
    ('그러다 아빠가 벌떡 일어나, 문밖으로 나가 버렸다.', 'tense'),
    ('엄마도, 어머님도, 다들 그대로 얼어붙었다.', 'soft'),
    ('십 분 뒤, 문이 열리고 아빠가 꺼낸 건…', 'tense'),
    ('울컥해서 못 읽던, 사위에게 쓴 손편지였다.', 'relief'),
]
Y0, Y1 = 50, 1300   # 그림 칸 (자막은 그림 밖 아래 여백)


def floor(y=1010, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="400" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def wall_frame():
    # 한정식집 벽 족자
    return (f'<rect x="440" y="120" width="200" height="300" fill="#FBF3E2" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M470 170 H 610 M470 220 H 590 M470 270 H 600" stroke="#C9B99A" stroke-width="6"/>'
            f'<path d="M430 120 H 650" stroke="#8C6A4E" stroke-width="12"/>')


def P(inner, bg, page='#FFF3EA'):
    return page_bg(page) + panel(inner, bg, Y0, Y1)


pages = {}
# 1 훅: 빈 의자 + 열린 문, 굳은 가족
pages[1] = P(floor(1040, '#E8D3D3') + speed(540, 560, '#FBE3E3', 36, 260)
    + door(760, 300, 200, 560)
    + char('bride', 250, 700, 1.15, 'shock', (150, 150))
    + char('groom', 560, 700, 1.15, 'shock', (8, 8))
    + cafe_table(960, 110, 700)
    + T(860, 240, '쾅', 110, 'j', ROSE) + sweat(680, 600, 1.2)
    + bubble(90, 110, 330, '아빠?!', 56, tail=(250, 470)), '#FFF0F0')
# 2 상견례 시작: 양가 아빠 인사
pages[2] = P(floor() + wall_frame()
    + char('dadG', 290, 690, 1.2, 'happy', (8, 120))
    + char('dadB', 790, 690, 1.2, 'joy', (120, 8), flip=True)
    + cafe_table(990, 110, 970) + sparkle(540, 520, .8)
    , '#FFF5E6')
# 3 아버님 농담
pages[3] = P(floor(1040, '#DDEBDD') + char('dadB', 620, 700, 1.35, 'joy', (150, 8), flip=True)
    + cafe_table(1010, 110, 970)
    + bubble(110, 110, 800, '우리 아들이\n좀 무뚝뚝해요~ 허허', 52, tail=(620, 440)), '#EEF7EE')
# 4 아빠 노려봄 vs 오빠 긴장
pages[4] = P(floor(1040, '#E4DDF0')
    + char('dadG', 280, 700, 1.3, 'blank', (8, 8))
    + char('groom', 790, 700, 1.3, 'nervous', (8, 8), flip=True) + sweat(920, 560, 1.2)
    + cafe_table(1010, 110, 970)
    + T(540, 330, '빤—히', 80, 'j', ROSE), '#F3EEFA')
# 5 젓가락만 만지작
pages[5] = P(floor() + cafe_table(860, 110, 970)
    + char('dadG', 540, 640, 1.3, 'blank', (40, 40))
    + f'<path d="M600 850 L 760 800 M605 862 L 768 818" stroke="#8C6A4E" stroke-width="10" stroke-linecap="round"/>'
    + T(250, 260, '만지작', 70, 'j', INK) + T(830, 300, '…', 110, 'j', INK), '#FFF7E0')
# 6 식은땀 + 탁자 밑 발
pages[6] = P(floor(1040, '#F0D2CC')
    + char('groom', 300, 640, 1.15, 'nervous', (8, 8)) + sweat(420, 500, 1.3) + sweat(180, 520, 1.0)
    + char('bride', 780, 640, 1.15, 'smug', (8, 8), flip=True)
    + cafe_table(900, 110, 970)
    + T(540, 1180, '(탁자 밑에서) 툭', 64, 'j', ROSE), '#FFF0EC')
# 7 아빠 벌떡
pages[7] = P(floor(1040, '#E7D3BD') + speed(540, 600, '#FBE7D6', 40, 300) + door(720, 300, 220, 600)
    + char('dadG', 450, 620, 1.35, 'blank', (8, 8))
    + T(250, 230, '벌떡!', 90, 'j', ROSE), '#FFF1E4')
# 8 얼어붙은 엄마들
pages[8] = P(floor(1040, '#D9DCEB')
    + char('momG', 300, 690, 1.25, 'shock', (8, 8))
    + char('momB', 780, 690, 1.25, 'shock', (8, 8), flip=True)
    + cafe_table(1000, 110, 970)
    + T(540, 250, '얼음', 90, 'j', '#6A8FC9') + sweat(420, 560, 1.0) + sweat(660, 560, 1.0), '#EEF1FA')
# 9 예고: 문 열림
pages[9] = P(floor(1040, '#E7D3BD') + door(400, 300, 280, 600) + T(540, 230, '?', 140, 'j', ROSE)
    + char('bride', 210, 760, 1.1, 'nervous', (8, 8)) + char('groom', 870, 760, 1.1, 'nervous', (8, 8), flip=True)
    + sweat(330, 620, 1.0), '#FFF1E4')
# 10 결말: 눈물 손편지
pages[10] = P(floor(1040, '#F3E1C6') + hearts(14, (90, 90, 990, 520), '#FFC9D2', 620)
    + char('dadG', 300, 700, 1.25, 'blank', (120, 8)) + tears(300, 700, 1.25)
    + letter(370, 760, 340, 240, -4, '사위에게')
    + char('groom', 800, 700, 1.25, 'joy', (8, 120), flip=True) + tears(800, 700, 1.25)
    + sparkle(540, 330, .8)
    + bubble(120, 100, 560, '우리 딸… 잘 부탁하네', 46, tail=(300, 460)), '#FFF0F3', '#FFF5D8')

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep62')
