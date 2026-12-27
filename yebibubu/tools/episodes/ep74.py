import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '이 화분 왜 안 버려?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="{1060 - y}" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 이삿날, 짐 다 버리자더니 시든 화분을 꼭 끌어안은 오빠
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 86, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 600, '#F8E0E5', 34, 380)
            + box(90, 780, 200, 130, '버릴 것') + box(130, 660, 160, 120, '버릴 것')
            + char('bride', 420, 640, 1.0, 'shock', (8, 110))
            + char('groom', 810, 640, 1.0, 'nervous', (100, 100), flip=True) + sweat(760, 460, 1.2)
            + succulent(810, 890, .8, droopy=True)
            + bubble(110, 280, 470, '다 버린다며!\n그건 왜 안아?', 48, tail=(400, 450)), '#FFF4F6', 250, 1070)
    + caption('신혼집 이삿날,\n오빠가 화분을 놓지 않았다.', 1100))
# 2 거슬러: 짐 줄이자 약속 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '이사 짐\n최대한 줄이자!'), ('l', '응 다 버릴게~', '오빠'), ('r', '저 시든 화분도?'), ('l', '그건 안 돼', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('분명 다 버리자고\n약속했는데.'))
# 3 트럭 짐칸 대신 화분을 품에 안고 조수석에 앉은 오빠
pages[3] = (page_bg()
    + panel(floor(880, '#D8D8DE')
            + moving_truck(90, 880, .9)
            + char('bride', 280, 650, .8, 'blank', (8, 8))
            + char('groom', 820, 650, .8, 'nervous', (100, 100), flip=True) + sweat(780, 500, 1.0)
            + succulent(820, 860, .65, droopy=True)
            + bubble(110, 110, 600, '짐칸에 실으면 되잖아…\n왜 품에 안고 타?', 44, tail=(300, 420)), '#EAF2FB', 70, 1060)
    + caption('트럭 타는 내내 오빠는\n화분만 꼭 안고 있었다.'))
# 4 추궁 카톡
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '그거 거의\n죽었잖아'), ('l', '살아 있어!!', '오빠'), ('r', '새로 사 줄게'), ('l', '이거여야 돼…', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('물어볼수록\n오빠는 더 수상해졌다.'))
# 5 예고: 새집 첫날 밤, 창가 화분 앞
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3D3B5C"/>' + floor(900, '#58557A')
            + window(600, 160, 340, 320, False, False).replace('#CFE9FF', '#2A2848')
            + f'<rect x="580" y="480" width="380" height="24" fill="#C99A6B" stroke="{INK}" stroke-width="5"/>'
            + succulent(770, 480, .7, droopy=True)
            + char('bride', 300, 640, 1.0, 'nervous', (8, 100))
            + bubble(110, 110, 440, '몰래 버려야지…', 48, tail=(300, 420)), '#3D3B5C', 70, 1060)
    + caption('새집 첫날 밤.\n진짜 이유는 화분 밑에…'))
# 6 결말: 화분 밑면에 적힌 내 글씨
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 300, 980, 420), '#FFC9D2', 706)
            + pot_bottom(540, 520, 190, '오빠 첫 출근\n힘내! 내가 키워 줘', 42)
            + char('bride', 210, 700, .75, 'joy', (8, 8)) + tears(210, 700, .75)
            + char('groom', 880, 700, .75, 'happy', (8, 8), flip=True)
            + bubble(250, 100, 580, '네가 처음 준 선물이라\n5년 동안 물 줬어', 44, tail=(820, 480)), '#FFF0F3', 70, 1060)
    + caption('오빠 첫 출근 날,\n내가 선물한 그 화분이었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 707)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '연인에게 받은 첫 선물은?', 62, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '이사 앞둔 예비부부에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep74')
