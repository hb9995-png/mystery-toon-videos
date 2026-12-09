import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '나를 뭐라고 저장했어?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def call_phone(x, y, name, w=300, h=520, name_col=INK, size=44, sub='전화 왔어요'):
    """전화 오는 화면. (x, y) 휴대폰 왼쪽 위."""
    inner = (T(x + w / 2, y + 120, sub, 30, 'g', '#7A6262')
             + f'<circle cx="{x + w / 2}" cy="{y + 210}" r="52" fill="#F6E2B3" stroke="{INK}" stroke-width="4"/>'
             + T(x + w / 2, y + 228, '♥', 56, 'j', ROSE)
             + T(x + w / 2, y + 320, name, size, 'j', name_col)
             + f'<circle cx="{x + 80}" cy="{y + h - 100}" r="34" fill="#E2574C" stroke="{INK}" stroke-width="4"/>'
             + f'<circle cx="{x + w - 80}" cy="{y + h - 100}" r="34" fill="#5CC26A" stroke="{INK}" stroke-width="4"/>')
    return phone(x, y, w, h, '#FFF7F0', inner)


pages = {}
# 1 훅: 오빠 폰에 뜬 내 이름 '잔소리 대장'
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 84, 'j', INK)
    + panel(floor(930, '#F3E6D6') + speed(540, 600, '#FFE8EC', 34, 380)
            + call_phone(400, 300, '잔소리 대장', 290, 500, ROSE, 46)
            + char('bride', 200, 640, .85, 'shock', (8, 130)) + sweat(290, 530, 1.1)
            + char('groom', 870, 650, .85, 'nervous', (130, 8), flip=True) + sweat(770, 540, 1.1), '#FFF5E6', 250, 1070)
    + caption('오빠한테 전화했더니\n이 이름이 떴다.', 1100))
# 2 카톡 추궁
pages[2] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('r', '잔소리 대장??'), ('l', '아 그게…', '오빠'), ('r', '설명해 봐'), ('l', '5분만 줘!!', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('바로 옆에 있는데\n카톡으로 따졌다.'))
# 3 삐진 나, 바쁜 오빠
pages[3] = (page_bg()
    + panel(floor(880) + sofa(120, 700, 420)
            + char('bride', 330, 560, .85, 'blank', (8, 8)) + T(330, 270, '흥', 90, 'j', ROSE)
            + char('groom', 790, 600, .95, 'nervous', (120, 120), flip=True) + sweat(700, 480, 1.1)
            + phone(700, 640, 120, 200)
            + T(790, 230, '타닥타닥', 54, 'j', '#7A6262'), '#EAF2FB', 70, 1060)
    + caption('오빠는 5분 동안\n뭘 열심히 쳤다.'))
# 4 다시 걸어 봐
pages[4] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '다 했다!', '오빠'), ('r', '뭘?'), ('l', '나한테 다시\n전화 걸어 봐 ㅎㅎ', '오빠'), ('r', '…또 뭔데')], 54),
            '#4E4A5A', 70, 1060)
    + caption('그리고 온\n수상한 카톡.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(880) + char('bride', 300, 600, .95, 'nervous', (8, 120)) + phone(380, 560, 110, 190)
            + char('groom', 800, 600, .95, 'smug', (8, 8), flip=True)
            + T(540, 260, '뚜르르…', 70, 'j', '#7A6262'), '#FFF0F3', 70, 1060)
    + caption('다시 건 전화에\n뜬 진짜 이름은…'))
# 6 결말: '평생 내 편' + 잔소리 = 나 챙기는 말
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 140, 980, 330), '#FFC9D2', 571) + floor(900, '#F3E6D6')
            + call_phone(560, 260, '평생 내 편♥', 300, 520, ROSE, 44)
            + char('bride', 280, 620, .9, 'joy', (8, 130)) + tears(280, 620, .9)
            + bubble(110, 120, 430, '잔소리는 전부\n나 챙기는 말이라서', 40, tail=(300, 400))
            + sparkle(900, 300, .7), '#FFF0F3', 70, 1060)
    + caption('잔소리 대장 →\n평생 내 편으로 바뀌었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 577)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '애인 폰에 나는', 74, 'j') + T(540, 1030, '뭐라고 저장돼 있어요?', 66, 'j', ROSE)
    + T(540, 1140, '저장명 궁금한 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep57')
