import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '잠긴 앨범, 뭘 숨겼어?!'


def floor(y=900, col='#D9D3C8'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 오빠 폰 속 잠긴 앨범, 신부 충격 + 식은땀 신랑
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 84, 'j', INK)
    + panel(floor(900, '#E9D6BE') + speed(380, 560, '#F8E0E5', 30, 260)
            + char('bride', 250, 640, .9, 'shock', (150, 8))
            + locked_phone(400, 330, 230, 400)
            + char('groom', 850, 640, .9, 'nervous', (-30, 120), flip=True)
            + sweat(760, 520, 1.0), '#FFF4F6', 250, 1070)
    + caption('오빠 폰 사진첩에\n잠긴 앨범이 있었다.', 1100))
# 2 배경: 식전 영상 사진 고르기
pages[2] = (page_bg()
    + panel(floor(900, '#E9D6BE') + window(640, 150, 300, 300) + plant(130, 900, .9)
            + char('bride', 380, 600, .85, 'joy', (130, 8))
            + char('groom', 720, 610, .85, 'happy', (8, -8), flip=True)
            + bubble(130, 110, 480, '식전 영상 사진,\n오빠 폰도 보자!', 44, tail=(360, 360)), '#FFF5E6', 70, 1060)
    + caption('식전 영상에 넣을 사진,\n둘이 같이 고르기로 했다.'))
# 3 잠긴 앨범 발견, 낚아채는 오빠
pages[3] = (page_bg()
    + panel(floor(900, '#F1D9DE') + speed(540, 520, '#F8E0E5', 34, 300)
            + char('bride', 250, 640, .95, 'shock', (150, 8))
            + char('groom', 800, 640, .95, 'shock', (130, 8), flip=True)
            + locked_phone(455, 480, 170, 300)
            + bubble(100, 100, 390, '절대 금지?\n이게 뭐야?', 44, tail=(250, 390))
            + bubble(590, 100, 390, '안 돼!\n그건 나중에!', 44, tail=(790, 390)), '#FFF0E8', 70, 1060)
    + caption('앨범 이름이 \'절대 금지\'.\n오빠가 폰을 낚아챘다.'))
# 4 밤마다 이불 속 폰 불빛
pages[4] = (page_bg('#2E2A3A')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#3B3650"/>'
            + f'<circle cx="860" cy="200" r="70" fill="#FFF0B8" stroke="{INK}" stroke-width="5"/>'
            + f'<path d="M110 760 q 430 -260 860 0 v 300 h -860 z" fill="#9FB3D9" stroke="{INK}" stroke-width="6"/>'
            + f'<ellipse cx="640" cy="720" rx="120" ry="60" fill="#FFF7C2" opacity=".9"/>'
            + char('bride', 300, 640, .8, 'blank', (8, -8))
            + T(300, 340, '?', 100, 'j', '#FFB3C1'), '#3B3650', 70, 1060)
    + caption('그날부터 밤마다\n이불 속에서 폰 불빛이…', 1100))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 290, 640, .95, 'blank', (100, 8))
            + T(290, 340, '?', 100, 'j', ROSE)
            + char('groom', 790, 640, .95, 'smug', (8, 120), flip=True)
            + bubble(560, 100, 400, '리허설 날\n보여 줄게.', 44, tail=(760, 360)), '#FFF0F3', 70, 1060)
    + caption('진짜 이유는…\n식장 리허설 날 스크린에.'))
# 6 결말: 스크린 가득 내 웃는 사진
pages[6] = (page_bg('#FFF5D8')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#F2E6F2"/>' + floor(900, '#E9D6BE')
            + projector_screen(190, 130, 700, 390, photo_grid(210, 150, 660, 260, 5, 3, 731), '처음 만난 날부터 네가 웃던 날들')
            + char('bride', 330, 750, .8, 'joy', (130, 8)) + tears(330, 750, .8)
            + char('groom', 760, 750, .8, 'happy', (8, -8), flip=True)
            + hearts(6, (440, 640, 640, 800), '#FFC9D2', 732), '#FFF0F3', 70, 1060)
    + caption('잠긴 앨범엔 몇 년 치\n웃는 내 사진만 가득했다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 733)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '식전 영상에 넣고 싶은 사진은?', 56, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '식전 영상 준비하는 커플에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep73')
