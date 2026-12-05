import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '나사 네 개, 왜 남았어?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 다 만든 서랍장 + 남은 나사 네 개
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(floor(900, '#F3E6D6') + speed(540, 600, '#FFE8EC', 34, 380)
            + drawer_chest(560, 420, 320, 420, crooked=True)
            + char('groom', 300, 600, .95, 'nervous', (8, 130)) + sweat(400, 500, 1.2)
            + screws(470, 960, 4, 1.3) + screwdriver(220, 1000, 1.0, -70)
            + bubble(160, 270, 340, '다 했는데…\n이거 뭐지?', 46, tail=(300, 420)), '#FFF5E6', 250, 1070)
    + caption('오빠가 신혼집 서랍장을\n혼자 조립했다.'))
# 2 시작: 설명서 필요 없다는 카톡
pages[2] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '서랍장 내가\n조립할게!', '오빠'), ('r', '설명서 꼭 봐!'), ('l', '그런 건 필요 없어\n감으로 해 ㅎㅎ', '오빠'), ('r', '불안한데…')], 54),
            '#4E4A5A', 70, 1060)
    + caption('출근한 나에게\n오빠가 카톡을 보냈다.'))
# 3 조립 중: 설명서는 거꾸로, 판자 사방에
pages[3] = (page_bg()
    + panel(floor(860, '#E9D6BE')
            + board(130, 960, 300, 40, -8) + board(640, 980, 320, 40, 6) + board(700, 900, 260, 40, -4)
            + manual(150, 760, 230, 160, -10, flip=True)
            + char('groom', 620, 560, 1.0, 'nervous', (100, 8), flip=True) + sweat(520, 460, 1.2) + sweat(740, 420, 1.0)
            + screwdriver(800, 700, 1.0, 30)
            + T(260, 250, '세 시간째…', 64, 'j', '#7A6262'), '#FFF5E6', 70, 1060)
    + caption('설명서는 거꾸로 놓인 채\n세 시간이 지났다.'))
# 4 완성 + 남은 나사
pages[4] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '완성!!! 💪', '오빠'), ('l', '근데 나사 네 개가\n남았어 ㅎㅎ', '오빠'), ('r', '그거 어디 거야??'), ('l', '몰라…', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('완성했다는데\n나사가 남았다.'))
# 5 예고: 퇴근하자마자 서랍 앞
pages[5] = (page_bg()
    + panel(floor(880, '#E9D6BE') + drawer_chest(600, 420, 320, 420, crooked=True)
            + char('bride', 300, 580, .95, 'shock', (8, 130)) + sweat(400, 470, 1.1)
            + bubble(110, 130, 420, '서랍 열어도\n돼…?', 48, tail=(300, 380)), '#FFF5E6', 70, 1060)
    + caption('퇴근하고 첫 칸을\n열어 보니…'))
# 6 결말: 나사는 원래 여분 + 첫 칸에 쪽지
inner = ''
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 140, 980, 330), '#FFC9D2', 491) + floor(880, '#F3E6D6')
            + drawer_chest(540, 500, 360, 360, open_top=True, inner=inner)
            + f'<g transform="rotate(-4 720 395)"><rect x="500" y="320" width="440" height="150" rx="12" fill="#FFF7B8" stroke="{INK}" stroke-width="5"/>' + T(720, 418, '첫 칸은 네 자리♥', 58, 'g', ROSE) + '</g>'
            + char('bride', 270, 580, .85, 'joy', (8, -8)) + tears(270, 580, .85)
            + paper(130, 860, 340, 190, '설명서 맨 끝', [('여분 나사', '4개', ROSE)], 44, -4)
            + bubble(110, 140, 400, '여분이었대!\n쪽지까지ㅠㅠ', 46, tail=(270, 380)), '#FFF0F3', 70, 1060)
    + caption('남은 나사는 원래 여분.\n첫 칸엔 쪽지가 있었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 497)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '가구 조립은', 76, 'j') + T(540, 1030, '누가 해요?', 72, 'j', ROSE)
    + T(540, 1140, '같이 조립할 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep49')
