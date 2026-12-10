import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '오빠 눈썹 왜 이래?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 커튼 열리자 진한 눈썹의 신랑, 놀란 신부 + 질문
pages[1] = (page_bg('#E9E7F2')
    + T(540, 175, HOOK, 100, 'j', INK)
    + panel(floor(900, '#DCD7EA') + curtain(560, 300, 420, 600, opened=True)
            + speed(770, 560, '#E4E0F2', 30, 280)
            + char('bride', 280, 600, 1.0, 'shock', (8, 140))
            + char('groom', 770, 600, 1.0, 'nervous', (8, -8), flip=True) + brows(770, 600, 1.0)
            + sweat(660, 470, 1.1), '#F4F2FA', 250, 1070)
    + caption('메이크업 리허설 날,\n커튼이 열렸는데…', 1100))
# 2 배경: 거울 앞 신부, 메이크업 선생님
pages[2] = (page_bg()
    + panel(floor(900) + mirror(110, 230, 240, 560)
            + char('bride', 450, 600, 1.0, 'joy', (8, 130))
            + clerk(800, 610, .95, 'happy', (8, 140), flip=True)
            + bubble(500, 100, 480, '오빠도 오늘\n신랑 메이크업!', 48, tail=(500, 420)), '#FFF5E6', 70, 1060)
    + caption('본식 메이크업 리허설,\n오빠도 처음 받는 날.'))
# 3 커튼 뒤에서 안 나오는 오빠
pages[3] = (page_bg()
    + panel(floor(900) + curtain(500, 300, 420, 600)
            + char('bride', 280, 600, 1.0, 'blank', (8, 8)) + T(420, 330, '?', 110, 'j', ROSE)
            + bubble(520, 100, 440, '나… 안 나갈래.\n진짜로.', 48, tail=(710, 300)), '#EEEAFB', 70, 1060)
    + caption('그런데 오빠가\n커튼 뒤에서 안 나온다.'))
# 4 갈등: 진한 눈썹, 웃음 참는 신부, 시무룩한 신랑
pages[4] = (page_bg()
    + panel(floor(900)
            + char('bride', 280, 600, 1.0, 'joy', (150, 140)) + sweat(380, 450, 1.0)
            + char('groom', 780, 600, 1.0, 'blank', (8, -8), flip=True) + brows(780, 600, 1.0)
            + bubble(530, 100, 460, '자연스럽게\n해 달랬는데…', 48, tail=(760, 400)), '#FFF0E8', 70, 1060)
    + caption('붓 한 번에 일자 눈썹.\n웃음을 못 참았다.'))
# 5 예고: 지우고 다시 그리는 중
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 230, 600, 1.0, 'nervous', (8, 8))
            + char('groom', 560, 620, 1.0, 'blank', (8, -8))
            + clerk(860, 620, .9, 'happy', (8, 150), flip=True)
            + T(230, 260, '…', 100, 'j', INK), '#FFF0F3', 70, 1060)
    + caption('다 지우고 다시 그린\n오빠 얼굴은…'))
# 6 결말: 자연스러운 눈썹, 이번엔 신부가 말을 잃음
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 110, 520, 300), '#FFC9D2', 596)
            + char('bride', 280, 620, .95, 'shock', (8, 8))
            + T(280, 380, '두근', 60, 'j', ROSE)
            + char('groom', 780, 600, 1.0, 'smug', (140, -8), flip=True) + brows(780, 600, 1.0, thick=False)
            + sparkle(640, 380, .8) + sparkle(920, 360, .6)
            + bubble(540, 100, 450, '…잘생겼잖아?\n반칙이야.', 46, tail=(380, 420)), '#FFF0F3', 70, 1060)
    + caption('이번엔 내가\n할 말을 잃었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 597)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + brows(690, 420, 1.15, thick=False)
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '리허설 날 웃긴 일 있었어요?', 66, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '메이크업 앞둔 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep59')
