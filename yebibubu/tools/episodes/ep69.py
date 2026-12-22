import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '혼인신고 안 하겠다고?!'


def floor(y=900, col='#D9D3C8'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def form(x, y, rot=-6, w=210, h=150):
    return paper(x, y, w, h, '혼인신고서', (), 22, rot)


pages = {}
# 1 훅: 민원실 문 앞, 서류 든 신부 충격 + 버티는 신랑
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(office_front(250, 900) + floor(900)
            + char('bride', 290, 620, 1.0, 'shock', (150, 8))
            + form(120, 300, -10)
            + char('groom', 790, 620, 1.0, 'nervous', (-30, -30), flip=True)
            + sweat(680, 490, 1.1), '#FFF4F6', 250, 1070)
    + caption('혼인신고 하러 간 날,\n오빠가 문 앞에서 멈췄다.', 1100))
# 2 배경: 아침, 서류 챙기며 신난 둘
pages[2] = (page_bg()
    + panel(floor(900, '#E9D6BE') + window(640, 160, 300, 300)
            + char('bride', 280, 620, .95, 'joy', (130, 8))
            + form(140, 300, -8)
            + char('groom', 790, 620, .95, 'happy', (8, 120), flip=True)
            + hearts(6, (420, 120, 640, 380), '#FFC9D2', 691), '#FFF5E6', 70, 1060)
    + caption('서류 다 챙기고\n아침부터 신나서 출발!'))
# 3 문 앞에서 멈춘 오빠
pages[3] = (page_bg()
    + panel(office_front(70, 900) + floor(900)
            + char('bride', 300, 620, 1.0, 'happy', (100, 8))
            + char('groom', 790, 620, 1.0, 'nervous', (-30, 8), flip=True)
            + bubble(580, 195, 400, '잠깐…\n오늘은 안 돼.', 46, tail=(770, 410)), '#EEEAFB', 70, 1060)
    + caption('들어가려는데 오빠가\n갑자기 발을 멈췄다.'))
# 4 갈등: 추궁
pages[4] = (page_bg()
    + panel(floor(900, '#F1D9DE') + speed(300, 560, '#F8E0E5', 30, 280)
            + char('bride', 290, 620, 1.0, 'shock', (150, 8))
            + char('groom', 790, 620, 1.0, 'nervous', (-30, -30), flip=True) + sweat(680, 480, 1.0)
            + bubble(100, 100, 420, '설마 마음\n바뀐 거야?!', 46, tail=(270, 380))
            + bubble(600, 110, 380, '아니야!\n그런 거 아냐!', 44, tail=(770, 390)), '#FFF0E8', 70, 1060)
    + caption('혹시나 해서 따지니\n오빠가 진땀을 뺀다.'))
# 5 예고: 달력
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 280, 620, 1.0, 'blank', (100, 8))
            + T(280, 330, '?', 100, 'j', ROSE)
            + char('groom', 790, 620, 1.0, 'smug', (8, 110), flip=True)
            + calendar(480, 290, 190, (), '')
            + bubble(560, 100, 400, '이 달력\n한번 봐 봐.', 44, tail=(760, 320)), '#FFF0F3', 70, 1060)
    + caption('진짜 이유는…\n오빠가 내민 달력에.'))
# 6 결말
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 110, 520, 300), '#FFC9D2', 696)
            + char('bride', 280, 620, 1.0, 'joy', (130, 130)) + tears(280, 620, 1.0)
            + char('groom', 790, 620, 1.0, 'happy', (8, -8), flip=True)
            + calendar(390, 640, 300, (16,), '내일')
            + sparkle(380, 650, .7) + sparkle(720, 680, .6)
            + bubble(540, 100, 450, '내일이 우리\n처음 만난 날이야.', 42, tail=(760, 380)), '#FFF0F3', 70, 1060)
    + caption('처음 만난 날에\n부부가 되고 싶었대.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 697)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '혼인신고, 언제 하셨어요?', 64, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '혼인신고 앞둔 예비부부에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep69')
