import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '캐리어에 뭘 넣었어?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 지퍼가 안 닫혀 캐리어 위에 매달린 오빠
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 86, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 600, '#F8E0E5', 34, 380)
            + char('bride', 300, 620, 1.0, 'shock', (8, 110))
            + suitcase_bulge(560, 660, 360, 240, '#96B4EE')
            + char('groom', 800, 560, .95, 'nervous', (110, 110), flip=True) + sweat(760, 400, 1.2)
            + bubble(110, 280, 460, '옷 세 벌인데\n왜 안 닫혀?!', 48, tail=(300, 440)), '#FFF4F6', 250, 1070)
    + caption('신혼여행 전날 밤,\n오빠 캐리어가 터질 것 같았다.', 1100))
# 2 거슬러: 짐 가볍게 약속 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '짐은 가볍게!\n캐리어 하나씩'), ('l', '당연하지~', '오빠'), ('r', '옷 몇 벌 챙겨?'), ('l', '세 벌이면 돼!', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('분명 가볍게 가자고\n약속했는데.'))
# 3 캐리어에 올라앉은 오빠
pages[3] = (page_bg()
    + panel(floor(880)
            + char('bride', 270, 600, 1.0, 'blank', (8, 8))
            + char('groom', 870, 650, .8, 'nervous', (110, 110), flip=True) + sweat(830, 510, 1.0)
            + suitcase_bulge(420, 650, 290, 230, '#96B4EE')
            + T(570, 590, '끼익…', 60, 'j', '#7A6262')
            + bubble(110, 100, 480, '세 벌짜리 캐리어가\n왜 저렇게 빵빵해?', 46, tail=(290, 400)), '#EAF2FB', 70, 1060)
    + caption('지퍼 닫느라 오빠는\n땀까지 뻘뻘 흘렸다.'))
# 4 추궁 카톡
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '혹시 게임기 넣었지?'), ('l', '아니야!!', '오빠'), ('r', '그럼 열어 봐'), ('l', '호텔 가서\n보여 줄게…', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('물어볼수록\n오빠는 더 수상해졌다.'))
# 5 예고: 신혼여행 첫날 밤 호텔, 캐리어 앞
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3D3B5C"/>' + floor(900, '#58557A')
            + window(640, 160, 300, 300, False, False).replace('#CFE9FF', '#2A2848') + palm(930, 900, .7)
            + char('bride', 300, 620, 1.0, 'nervous', (8, 100))
            + suitcase_bulge(520, 660, 320, 230, '#96B4EE')
            + bubble(110, 110, 430, '이제 열어 봐!', 50, tail=(300, 410)), '#3D3B5C', 70, 1060)
    + caption('신혼여행 첫날 밤.\n진짜 이유는 캐리어 안에…'))
# 6 결말: 캐리어 속 우리 집 내 베개
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 300, 980, 420), '#FFC9D2', 706)
            + char('bride', 220, 640, .85, 'joy', (8, 8)) + tears(220, 640, .85)
            + suitcase(380, 790, 340, 150, '#96B4EE')
            + pillow(550, 760, 320, 170, '#FFE1E8', -4, '내 베개')
            + char('groom', 870, 640, .85, 'happy', (8, 8), flip=True)
            + bubble(300, 100, 650, '너 베개 바뀌면\n밤새 못 자잖아', 48, tail=(840, 440)), '#FFF0F3', 70, 1060)
    + caption('오빠 옷 세 벌 옆에\n내 베개가 통째로 들어 있었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 707)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '여행 갈 때 꼭 챙기는 건?', 62, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '신혼여행 앞둔 예비부부에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep72')
