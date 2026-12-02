import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
# 릴스 컷 길이: 1.8, 2.5, 2.5, 2.5, 2.5, 3.0, 3.0 (reel.py 에 YEBI_DURS 로 넘긴다)
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '입장곡이 이거라고?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def notes8(area, n, seed, cols=('#7C6BD6', '#4FB38F', '#E06C7A', '#F2A65A')):
    import random
    r = random.Random(seed); x0, y0, x1, y1 = area
    return ''.join(pixel_note(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.9, 1.4), cols[i % len(cols)]) for i in range(n))


def soft_notes(area, n, seed):
    import random
    r = random.Random(seed); x0, y0, x1, y1 = area
    return ''.join(note(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.8, 1.1), ['#FFB3C1', '#96B4EE', '#C59BE6'][i % 3]) for i in range(n))


pages = {}
# 1 훅: 가장 갈등이 터진 장면 + 질문
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 112, 'j', INK)
    + panel(floor(900, '#F3E6D6') + speed(540, 560, '#FFE8EC', 34, 380)
            + char('bride', 300, 600, 1.0, 'shock', (8, 130))
            + char('groom', 780, 600, 1.0, 'smug', (8, 120), flip=True)
            + phone(870, 660, 130, 210, '#2E2A3A', notes8((885, 720, 950, 790), 1, 3))
            + notes8((470, 300, 640, 470), 3, 43) + notes8((880, 300, 970, 420), 2, 47) + T(540, 330, '뿅뿅♪', 70, 'j', '#7C6BD6'), '#FFF5E6', 250, 1070)
    + caption('오빠가 고른 본식 입장곡,\n게임 음악이었다.', 1100))
# 2 배경: 각자 세 곡씩
pages[2] = (page_bg()
    + panel(cafe_table(860) + char('bride', 330, 560, .95, 'happy', (8, 120))
            + char('groom', 750, 560, .95, 'happy', (8, 120), flip=True)
            + memo_card(250, 760, 200, 110, ('입장곡 후보',), -5) + memo_card(640, 760, 200, 110, ('입장곡 후보',), 5)
            + bubble(330, 160, 420, '각자 세 곡씩\n골라 오기!', 54, tail=(420, 420)), '#FFF5E6', 70, 1060)
    + caption('일주일 전, 입장곡은\n각자 골라 오기로 했다.'))
# 3 나: 잔잔한 피아노곡
pages[3] = (page_bg()
    + panel(hearts(8, (100, 140, 980, 400), '#FFD0D6', 431) + soft_notes((140, 180, 940, 420), 7, 432)
            + floor(900, '#F3E6D6') + char('bride', 540, 600, 1.05, 'joy', (8, 130))
            + phone(640, 520, 150, 250, '#FFF0F3', T(715, 650, '♪', 70, 'j', ROSE)), '#FFF0F3', 70, 1060)
    + caption('나는 잔잔한 피아노곡\n세 곡을 골랐다.'))
# 4 오빠: 세 곡 다 뿅뿅
pages[4] = (page_bg()
    + panel(notes8((120, 150, 960, 430), 12, 44) + floor(900, '#E9D6BE')
            + char('groom', 330, 600, 1.0, 'joy', (8, 120))
            + phone(440, 660, 130, 210, '#2E2A3A', notes8((455, 720, 520, 790), 1, 5))
            + char('bride', 790, 600, 1.0, 'blank', (8, -8), flip=True) + sweat(890, 520, 1.2), '#EEEAFB', 70, 1060)
    + caption('오빠는 세 곡 다\n뿅뿅 게임 음악.'))
# 5 예고: 진짜 이유는…
pages[5] = (page_bg()
    + panel(floor(900, '#E9D6BE') + char('bride', 300, 600, 1.0, 'shock', (8, 130))
            + bubble(130, 160, 360, '장난해?!', 60, tail=(280, 440))
            + char('groom', 780, 600, 1.0, 'nervous', (8, -8), flip=True) + sweat(670, 520, 1.1)
            + bubble(560, 160, 400, '이유가\n있단 말이야…', 52, tail=(760, 440)), '#FFF5E6', 70, 1060)
    + caption('그런데 오빠가 이 곡을\n고른 진짜 이유는…'))
# 6 결말: 첫 데이트 오락실
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(10, (100, 140, 980, 360), '#FFC9D2', 461) + floor(900, '#D9CFF0')
            + arcade(540, 900, 1.25) + notes8((320, 150, 560, 230), 3, 46)
            + char('bride', 240, 600, .95, 'joy', (8, -8)) + char('groom', 840, 600, .95, 'joy', (8, -8), flip=True)
            + bubble(680, 160, 310, '그날 처음\n손잡았잖아', 46, tail=(840, 420)), '#EEEAFB', 70, 1060)
    + caption('첫 데이트 오락실 노래!\n피아노 버전으로 정했다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 437)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8)) + soft_notes((150, 90, 930, 220), 5, 438)
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '여러분 입장곡은?', 76, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '입장곡 고민 중인 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep43')
