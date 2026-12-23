import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.7,2.5,2.8,2.5,3.0,3.0'
HOOK = '이 상자 왜 못 버려?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def trash_bag(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
            f'<path d="M-90 0 Q -120 -120 -40 -170 L -20 -200 L 20 -200 L 40 -170 Q 120 -120 90 0 Z" fill="#6E7A86"/>'
            f'<path d="M-30 -210 l 30 15 l 30 -15" fill="none"/></g>')


pages = {}
# 1 훅: 상자를 끌어안고 버티는 오빠
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(540, 600, '#F8E0E5', 34, 380)
            + trash_bag(180, 1000, .9)
            + char('bride', 330, 620, 1.0, 'shock', (8, 110))
            + char('groom', 760, 620, 1.05, 'nervous', (100, 100), flip=True)
            + taped_box(650, 700, 230, 170, '') + sweat(620, 470, 1.2)
            + bubble(130, 280, 440, '이것만은 안 돼!!', 50, tail=(640, 470)), '#FFF4F6', 250, 1070)
    + caption('짐 정리하던 날,\n오빠가 상자를 끌어안았다.', 1100))
# 2 거슬러: 짐 줄이기 약속 카톡
pages[2] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '신혼집 좁아\n반씩 버리자!'), ('l', '좋아!! 다 버려', '오빠'), ('r', '근데 저 상자는?'), ('l', '그건 절대 안 돼', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('분명 반씩 버리자고\n약속했는데.'))
# 3 테이프 세 겹 상자
pages[3] = (page_bg()
    + panel(floor(880)
            + char('bride', 290, 600, 1.0, 'blank', (8, 8))
            + taped_box(600, 610, 320, 250, '열지 마!')
            + bubble(110, 100, 480, '뭐가 들었길래\n테이프를 세 겹?', 50, tail=(290, 400))
            + T(780, 420, '꽁꽁', 64, 'j', '#7A6262'), '#EAF2FB', 70, 1060)
    + caption('상자엔 테이프가\n세 겹이나 감겨 있었다.'))
# 4 추궁 카톡
pages[4] = (page_bg()
    + panel(chat_box(200, 120, 680, 900, '오빠♥',
                     [('r', '혹시 전 여친 물건?'), ('l', '아니야!!', '오빠'), ('r', '그럼 열어 봐'), ('l', '부끄러워서\n안 돼…', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('물어볼수록\n오빠는 더 수상해졌다.'))
# 5 예고: 오빠가 잠든 밤, 가위 들고 상자 앞
pages[5] = (page_bg('#E4E2F2')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3D3B5C"/>' + floor(900, '#58557A')
            + f'<circle cx="870" cy="200" r="60" fill="#FFF2B0" stroke="{INK}" stroke-width="5"/>'
            + char('bride', 330, 620, 1.0, 'nervous', (8, 100))
            + taped_box(560, 700, 300, 200, '')
            + bubble(110, 110, 430, '딱 한 번만\n보는 거야…', 50, tail=(320, 410)), '#3D3B5C', 70, 1060)
    + caption('오빠가 잠든 밤.\n진짜 이유는 상자 안에…'))
# 6 결말: 상자 속 연애 시절 영화표와 내 쪽지들
items = (ticket(420, 735, 220, 90, -12, '첫 영화') + ticket(640, 725, 220, 90, 10, '영화표', '#CFE3FF')
         + memo_card(470, 620, 230, 130, ('보고 싶어♥',), -6) + ticket(560, 770, 220, 90, -3, '놀이공원', '#FFF1A8'))
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 300, 980, 420), '#FFC9D2', 706)
            + char('bride', 220, 640, .85, 'joy', (8, 8)) + tears(220, 640, .85)
            + open_box(350, 790, 380, 200, items)
            + char('groom', 870, 640, .85, 'happy', (8, 8), flip=True)
            + bubble(330, 100, 620, '버리면 우리 연애가\n없어지는 것 같아서', 46, tail=(840, 440)), '#FFF0F3', 70, 1060)
    + caption('5년 동안 내가 준 걸\n하나도 안 버린 거였다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 707)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '애인이 간직한 내 물건은?', 62, 'j') + T(540, 1030, '댓글로 자랑해 주세요', 70, 'j', ROSE)
    + T(540, 1140, '짐 정리 앞둔 예비부부에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep70')
