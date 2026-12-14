import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-14 노출 실험(w1214): 1인칭 내레이션 음성 + 그림만(해설 칸 없음). 자막·훅은 voice_reel.py 가 그림 위아래 여백에 넣는다.
HOOK = '결혼식, 누구 동네서 해?'
# (내레이션, 감정) — 컷 하나에 한 문장. 답은 마지막 컷에서만.
NARR = [
    ('식장 하나 때문에, 엄마랑 어머님이 정면으로 붙었다.', 'tense'),
    ('시작은 평범했어. 오빠랑 식장 고르던 날.', 'narr'),
    ('우리 엄마는, 친척들 다 여기 사니까 무조건 여기래.', 'plain'),
    ('어머님은, 어르신들 오시기 편한 데가 맞대.', 'plain'),
    ('오빠는 어머님 전화, 나는 엄마 전화. 하루에 열 통씩.', 'narr'),
    ('결국, 오빠랑 나까지 언성이 높아졌다.', 'tense'),
    ('상견례 땐 그렇게 웃으시던 두 분인데…', 'soft'),
    ('그래서 양가 다 모시고, 담판을 짓기로 했다.', 'narr'),
    ('그런데 그날 식당에서, 두 분이 꺼낸 건…', 'tense'),
    ('둘이 몰래 답사 다녀온, 딱 중간 동네 식장이었다.', 'relief'),
]
Y0, Y1 = 50, 1300   # 그림 칸 (자막은 그림 밖 아래 여백)


def floor(y=1010, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="400" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def bolt(x, y, s=1.0, col='#FFD86A'):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M-30 -110 L 30 -110 L 0 -20 L 50 -20 L -40 120 L -10 10 L -55 10 Z" '
            f'fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')


def P(inner, bg, page='#FFF3EA'):
    return page_bg(page) + panel(inner, bg, Y0, Y1)


pages = {}
# 1 훅: 양가 엄마 정면 대치, 가운데 진땀 흘리는 나
pages[1] = P(floor(1040, '#E8D3D3') + speed(540, 560, '#FBE3E3', 36, 260)
    + char('momG', 250, 700, 1.25, 'shock', (8, 140))
    + char('momB', 830, 700, 1.25, 'smug', (140, 8), flip=True)
    + bolt(540, 420, 1.3)
    + char('bride', 540, 960, .8, 'nervous', (8, 8)) + sweat(650, 880, 1.2) + sweat(430, 890, .9)
    + bubble(90, 110, 360, '우리 동네지!', 50, tail=(240, 470))
    + bubble(620, 110, 370, '그건 아니지~', 50, tail=(830, 470)), '#FFF0F0')
# 2 시작: 오빠랑 식장 고르기
pages[2] = P(floor() + window(640, 160, 300, 300, sun=True) + cafe_table(1000, 110, 970)
    + char('bride', 320, 720, 1.25, 'joy', (8, 130))
    + char('groom', 760, 720, 1.25, 'happy', (8, -8), flip=True)
    + paper(420, 860, 240, 150, '식장 후보', (), 34, -4)
    + bubble(120, 120, 420, '여기 예쁘다!', 52, tail=(300, 500)), '#FFF5E6')
# 3 엄마 전화
pages[3] = P(floor(1040, '#E4DDF0') + char('momG', 440, 700, 1.35, 'smug', (8, 150))
    + phone(640, 420, 130, 230)
    + bubble(130, 110, 820, '친척들 다 여기 살잖아!\n당연히 우리 동네지!', 50, tail=(440, 440)), '#F3EEFA')
# 4 어머님 전화
pages[4] = P(floor(1040, '#DDEBDD') + char('momB', 640, 700, 1.35, 'happy', (150, 8), flip=True)
    + phone(310, 420, 130, 230)
    + bubble(130, 110, 820, '어르신들 멀리 오시면\n힘드시잖니~', 50, tail=(640, 440)), '#EEF7EE')
# 5 전화 지옥: 등 맞대고 각자 통화
pages[5] = P(floor() + char('groom', 330, 720, 1.2, 'nervous', (8, 150), flip=True) + phone(120, 540, 100, 180)
    + char('bride', 750, 720, 1.2, 'nervous', (150, 8)) + phone(860, 540, 100, 180)
    + sweat(450, 560, 1.1) + sweat(630, 560, 1.1)
    + T(300, 230, '띠리링', 80, 'j', ROSE) + T(780, 300, '띠리링', 80, 'j', ROSE)
    + T(540, 170, '하루 열 통', 70, 'j', INK), '#EAF2FB')
# 6 우리까지 싸움
pages[6] = P(floor(1040, '#F0D2CC') + speed(540, 620, '#FBE0DA', 40, 300)
    + char('bride', 300, 720, 1.25, 'shock', (150, 150))
    + char('groom', 780, 720, 1.25, 'shock', (8, 150), flip=True)
    + bubble(90, 110, 420, '오빠가 말\n좀 해 봐!', 50, tail=(300, 460))
    + bubble(570, 110, 420, '너도 어머님께\n말씀드려 봐!', 46, tail=(780, 460)), '#FFF0EC')
# 7 밤, 혼자 소파
pages[7] = P(f'<rect x="70" y="{Y0}" width="940" height="1300" fill="#3E4766"/>'
    + f'<rect x="620" y="150" width="300" height="300" fill="#1F2742" stroke="#2B2B3A" stroke-width="6"/><path d="M770 150 V 450 M 620 300 H 920" stroke="#2B2B3A" stroke-width="5"/>' + '<circle cx="840" cy="230" r="44" fill="#FFF2B8" stroke="#2B2B3A" stroke-width="4"/>'
    + floor(1040, '#5B5470') + sofa(200, 760, 620, '#9AA6C8')
    + char('bride', 510, 640, 1.25, 'blank', (8, 8)) + tears(510, 640, 1.25)
    + T(300, 320, '…', 110, 'j', '#FFFFFF'), '#3E4766')
# 8 담판 결심
pages[8] = P(floor() + calendar(620, 170, 300, (17,), '담판의 날')
    + char('bride', 380, 720, 1.35, 'smug', (8, 150))
    + T(230, 230, '좋아!', 90, 'j', ROSE) + sparkle(470, 260, .8), '#FFF7E0')
# 9 예고: 식당, 문이 열린다
pages[9] = P(floor(1040, '#E7D3BD') + door(400, 300, 280, 600) + T(540, 230, '?', 140, 'j', ROSE)
    + char('bride', 210, 760, 1.1, 'nervous', (8, 8)) + char('groom', 870, 760, 1.1, 'nervous', (8, 8), flip=True)
    + sweat(330, 620, 1.0), '#FFF1E4')
# 10 결말: 팔짱 낀 두 엄마 + 같이 고른 식장 안내지
pages[10] = P(floor(1040, '#F3E1C6') + hearts(14, (90, 90, 990, 520), '#FFC9D2', 610)
    + char('momG', 310, 700, 1.3, 'joy', (8, 120))
    + char('momB', 770, 700, 1.3, 'joy', (8, 120), flip=True)
    + paper(390, 840, 300, 200, '중간 동네 식장', (), 34, 0, ROSE)
    + sparkle(260, 330, .8) + sparkle(860, 320, .7)
    + bubble(220, 100, 640, '사돈이랑 벌써 보고 왔지~', 48, tail=(540, 460)), '#FFF0F3', '#FFF5D8')

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep61')
