import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '토요일마다 어디 가?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


bandage = lambda x, y, r: f'<g transform="translate({x} {y}) rotate({r})"><rect x="-26" y="-11" width="52" height="22" rx="11" fill="#F6CFA0" stroke="{INK}" stroke-width="4"/></g>'


pages = {}
# 1 훅: 소스 묻은 정장 + 등 뒤 국자를 들킨 오빠
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 92, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 600, '#F8E0E5', 34, 380)
            + char('bride', 300, 620, 1.05, 'shock', (8, 110))
            + ladle(905, 590, .9, 14)
            + char('groom', 760, 620, 1.05, 'nervous', (-30, -30), flip=True)
            + red_smudge(735, 790, .9) + sweat(640, 480, 1.2)
            + bubble(330, 290, 420, '웬 양념 자국?!', 52, tail=(350, 440)), '#FFF4F6', 250, 1070)
    + caption('회사 간다던 오빠한테서\n참기름 냄새가 난다.', 1100))
# 2 거슬러: 토요일 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '토요일인데 어디야?'), ('l', '회사!!', '오빠'), ('r', '또? 4주째야'), ('l', '중요한 일이라…', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('한 달째 토요일마다\n이런 카톡이 왔다.'))
# 3 집에 온 오빠의 이상한 점
pages[3] = (page_bg()
    + panel(floor(880) + door(730, 360, 230, 520)
            + char('groom', 790, 600, 1.0, 'nervous', (8, 8), flip=True) + bandage(710, 802, -12) + sweat(680, 470, 1.1)
            + char('bride', 290, 600, 1.0, 'blank', (8, 8))
            + T(535, 430, '킁킁', 64, 'j', '#7A6262')
            + bubble(110, 110, 460, '회사에서\n파를 썰었어?', 50, tail=(290, 400)), '#EAF2FB', 70, 1060)
    + caption('손에는 반창고,\n옷에는 파 냄새.'))
# 4 증거 사진 요구
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '회사 사진 보내 봐'), ('l', '지금은 좀…', '오빠'), ('r', '방금 도마 소리\n났는데?'), ('l', '키보드 소리야!!', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('다음 토요일,\n사진을 보내 달랬더니.'))
# 5 예고: 따라간 곳의 문 앞
pages[5] = (page_bg()
    + panel(floor(900) + door(600, 300, 290, 600)
            + char('bride', 320, 620, 1.0, 'shock', (8, 120))
            + bubble(110, 110, 470, '잠깐, 여기는…\n우리 엄마 집?', 50, tail=(310, 410))
            + T(745, 235, '하하 호호', 58, 'j', ROSE), '#EEEAFB', 70, 1060)
    + caption('몰래 따라가 봤다.\n진짜 이유는 문 뒤에…'))
# 6 결말: 엄마한테 갈비찜 배우던 오빠
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 300, 980, 420), '#FFC9D2', 686)
            + char('momG', 225, 650, .8, 'joy', (8, 60))
            + char('groom', 520, 640, .85, 'happy', (8, 8)) + apron(520, 640, .85)
            + char('bride', 835, 650, .78, 'joy', (8, 8)) + tears(835, 650, .78)
            + stew_pot(520, 1040, .8)
            + bubble(250, 100, 580, '네가 좋아하는 갈비찜,\n장모님께 배웠어', 48, tail=(520, 465)), '#FFF0F3', 70, 1060)
    + caption('내 생일상 차리려고\n한 달을 연습한 거였다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 687)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '애인이 해 준 최고의 요리는?', 62, 'j') + T(540, 1030, '댓글로 자랑해 주세요', 70, 'j', ROSE)
    + T(540, 1140, '요리 배워야 할 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep68')
