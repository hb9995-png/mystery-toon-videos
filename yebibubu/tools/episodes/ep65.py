import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '내 구두 어디 갔어?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 본식 날 아침 빈 구두 상자, 놀란 신부, 손을 뒤로 숨긴 신랑 + 질문
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 100, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(300, 560, '#F8E0E5', 30, 280)
            + char('bride', 300, 600, 1.0, 'shock', (150, 150))
            + char('groom', 780, 600, 1.0, 'nervous', (-30, -30), flip=True)
            + sweat(670, 470, 1.1)
            + shoe_box(410, 930, 240, 120, open_=True)
            + T(530, 1010, '텅', 54, 'j', ROSE), '#FFF4F6', 250, 1070)
    + caption('본식 날 아침,\n구두 상자가 비어 있다.', 1100))
# 2 배경: 몇 주 전부터 힐 연습, 휘청
pages[2] = (page_bg()
    + panel(floor(900) + mirror(110, 260, 220, 520)
            + f'<g transform="rotate(-6 520 800)">' + char('bride', 520, 600, 1.0, 'nervous', (120, 60)) + '</g>'
            + heel(445, 950, .6) + heel(545, 950, .6)
            + char('groom', 840, 620, .9, 'blank', (8, -8), flip=True)
            + bubble(520, 100, 470, '힐 연습 중…\n휘청휘청', 48, tail=(560, 380)), '#FFF5E6', 70, 1060)
    + caption('본식 몇 주 전부터\n매일 밤 힐 연습.'))
# 3 물집 잡힌 발, 말없이 보는 오빠
pages[3] = (page_bg()
    + panel(floor(900) + sofa(110, 640, 520)
            + char('bride', 360, 560, 1.0, 'blank', (100, 100)) + tears(360, 560, 1.0)
            + heel(130, 1010, .7) + heel(470, 1020, .7, flip=True)
            + char('groom', 800, 600, 1.0, 'blank', (8, -8), flip=True)
            + T(930, 360, '…', 100, 'j', INK)
            + bubble(330, 100, 420, '발가락에\n물집 또 잡혔어', 46, tail=(340, 360)), '#EEEAFB', 70, 1060)
    + caption('내 발을 보던 오빠가\n아무 말도 안 했다.'))
# 4 갈등: 본식 날 아침, 범인으로 몰린 오빠
pages[4] = (page_bg()
    + panel(floor(900)
            + char('bride', 280, 600, 1.0, 'shock', (150, 8))
            + char('groom', 780, 600, 1.0, 'nervous', (-30, -30), flip=True) + sweat(670, 460, 1.0)
            + bubble(250, 100, 360, '오빠지?\n어디 숨겼어!', 46, tail=(280, 380))
            + bubble(640, 130, 330, '나…\n나 아닌데?', 46, tail=(760, 380)), '#FFF0E8', 70, 1060)
    + caption('범인은 딱 한 명.\n오빠는 시치미를 뗐다.'))
# 5 예고: 리본 상자를 내미는 오빠
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 280, 600, 1.0, 'blank', (8, 8))
            + T(280, 300, '?', 100, 'j', ROSE)
            + char('groom', 760, 600, 1.0, 'smug', (8, 120), flip=True)
            + gift_box(540, 770, 190, 120, '#FFFFFF', '#FFB3C1')
            + bubble(560, 100, 420, '이거 먼저\n열어 봐.', 46, tail=(720, 360)), '#FFF0F3', 70, 1060)
    + caption('진짜 이유는…\n오빠가 내민 상자 안에.'))
# 6 결말: 진주 리본 운동화 + 구두는 입장용
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 110, 520, 300), '#FFC9D2', 665)
            + char('bride', 280, 600, 1.0, 'joy', (130, 130)) + tears(280, 600, 1.0)
            + char('groom', 790, 600, 1.0, 'happy', (8, -8), flip=True)
            + sneaker(380, 1010, .9, deco=True) + sneaker(560, 1010, .9, deco=True)
            + sparkle(470, 860, .8) + sparkle(700, 880, .6)
            + bubble(540, 100, 440, '구두는 입장 때만.\n그다음은 이거!', 42, tail=(760, 380)), '#FFF0F3', 70, 1060)
    + caption('구두는 입장용,\n나머진 진주 운동화.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 667)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '본식 날 신발, 뭐 신을 거예요?', 64, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '힐 연습 중인 예비 신부에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep65')
