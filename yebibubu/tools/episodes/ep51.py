import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '비밀번호가 뭔데?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def hall(y=900, lock=None, open_=False):
    """신혼집 현관: 벽 + 문 + 도어락."""
    s = floor(y, '#D9C7B0')
    if open_:
        s += (f'<g stroke="{INK}" stroke-width="6"><rect x="400" y="{y - 560}" width="280" height="560" fill="#FFF3C9"/>'
              f'<path d="M400 {y - 560} L 470 {y - 520} V {y + 20} L 400 {y}" fill="#8C6A4E"/></g>')
    else:
        s += door(420, y - 540, 240, 540)
        s += doorlock(600, y - 360, 54, 120, lock)
    return s


def beep(x, y, txt='삐빅'):
    return T(x, y, txt, 64, 'j', '#D93B3B')


pages = {}
# 1 훅: 문 앞에서 비번 틀린 신부 + 질문
pages[1] = (page_bg('#E9E7F2')
    + T(540, 175, HOOK, 104, 'j', INK)
    + panel(hall(900, 'no') + beep(540, 325, '삐빅!')
            + char('bride', 250, 600, 1.0, 'shock', (8, 130))
            + char('groom', 850, 600, 1.0, 'nervous', (8, -8), flip=True) + sweat(750, 470, 1.1), '#F4F2FA', 250, 1070)
    + caption('신혼집 첫날,\n현관문이 안 열렸다.', 1100))
# 2 배경: 오빠가 도어락은 자기가 맞추겠다고
pages[2] = (page_bg()
    + panel(hall(900) 
            + char('groom', 780, 600, 1.0, 'smug', (8, 130), flip=True)
            + bubble(620, 110, 360, '도어락은\n내가 맞출게!', 48, tail=(760, 430))
            + char('bride', 300, 600, .95, 'happy', (8, -8)), '#FFF5E6', 70, 1060)
    + caption('이사 첫날, 비밀번호는\n오빠가 맞추겠다고 했다.'))
# 3 수상한 오빠
pages[3] = (page_bg()
    + panel(floor(900) + sofa(280, 760, 520)
            + char('bride', 320, 600, 1.0, 'blank', (8, 130))
            + bubble(90, 120, 360, '비번 뭐야?', 52, tail=(300, 430))
            + char('groom', 770, 600, 1.0, 'smug', (8, -8), flip=True)
            + bubble(610, 120, 380, '맞혀 봐~', 52, tail=(770, 430)), '#EEEAFB', 70, 1060)
    + caption('물어봤더니\n맞혀 보라고만 했다.'))
# 4 갈등 폭발: 생일, 사귄 날 다 틀림
pages[4] = (page_bg()
    + panel(hall(900, 'no') + beep(740, 300, '삐빅 삐빅')
            + char('bride', 260, 600, 1.0, 'shock', (8, 130))
            + bubble(80, 120, 400, '내 생일도\n사귄 날도 아니야?!', 46, tail=(260, 430))
            + char('groom', 830, 620, .95, 'nervous', (100, -8), flip=True) + sweat(730, 500, 1.2), '#FFF5E6', 70, 1060)
    + caption('생일, 사귄 날 다 눌러도\n문은 안 열렸다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(hall(900) + char('bride', 280, 600, 1.0, 'nervous', (8, 130))
            + char('groom', 820, 600, 1.0, 'nervous', (8, -8), flip=True)
            + T(540, 260, '…', 100, 'j', INK), '#FFF0F3', 70, 1060)
    + caption('그 숫자의 진짜 의미는…'))
# 6 결말: 처음 만난 날
pages[6] = (page_bg('#FFF5D8')
    + panel(hall(900, open_=True) + hearts(10, (100, 120, 980, 300), '#FFC9D2', 516)
            + memo_card(380, 380, 320, 150, ('우리 처음', '만난 날'), rot=-4)
            + char('bride', 240, 620, .95, 'joy', (8, 130)) + tears(240, 620, .95)
            + char('groom', 850, 620, .95, 'joy', (130, -8), flip=True)
            + bubble(670, 120, 320, '이 날부터\n시작이니까', 44, tail=(830, 440)), '#FFF0F3', 70, 1060)
    + caption('우리 처음 만난 날.\n오빠만 기억하고 있었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 517)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '처음 만난 날 기억나요?', 72, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '신혼집 준비 중인 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep51')
