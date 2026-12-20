import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '이름 없는 봉투, 누구 거야?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 축의금 정산 밤, 봉투 더미, 이름 없는 봉투를 든 신부 + 눈 피하는 신랑
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 84, 'j', INK)
    + panel(floor(900, '#F1D9DE') + speed(300, 560, '#F8E0E5', 30, 280)
            + char('bride', 300, 600, 1.0, 'shock', (150, 8))
            + envelope(140, 270, 200, 125, '?', '#FFFFFF', -10, 70)
            + char('groom', 780, 600, 1.0, 'nervous', (-30, -30), flip=True)
            + sweat(670, 470, 1.1)
            + envelope_pile(560, 980, 8, 5), '#FFF4F6', 250, 1070)
    + caption('축의금 정리하던 밤,\n이름 없는 봉투 하나.', 1100))
# 2 배경: 식 끝나고 둘이 바닥에서 장부 정리
pages[2] = (page_bg()
    + panel(floor(900)
            + char('bride', 270, 620, .95, 'happy', (100, 8))
            + char('groom', 800, 620, .95, 'happy', (8, 100), flip=True)
            + paper(400, 820, 280, 230, '장부', (('김○○', 'V', None), ('이○○', 'V', None)), 34)
            + envelope_pile(540, 1000, 6, 11)
            + bubble(300, 100, 480, '장부랑 하나씩\n맞춰 보자!', 48, tail=(300, 380)), '#FFF5E6', 70, 1060)
    + caption('식 끝나고 둘이서\n축의금 정리 시작.'))
# 3 이름 없는 봉투 발견
pages[3] = (page_bg()
    + panel(floor(900)
            + char('bride', 380, 600, 1.0, 'blank', (130, 8))
            + envelope(560, 330, 220, 140, '?', '#FFFFFF', 8, 70)
            + envelope_pile(700, 990, 5, 21)
            + T(860, 300, '!', 110, 'j', ROSE)
            + bubble(130, 100, 420, '어? 이건\n이름이 없네?', 46, tail=(330, 360)), '#EEEAFB', 70, 1060)
    + caption('장부에도 없는 봉투가\n딱 하나 나왔다.'))
# 4 갈등: 추궁, 눈 피하는 오빠
pages[4] = (page_bg()
    + panel(floor(900)
            + char('bride', 280, 600, 1.0, 'shock', (150, 8))
            + envelope(330, 300, 170, 105, '?', '#FFFFFF', -12, 54)
            + char('groom', 780, 600, 1.0, 'nervous', (-30, -30), flip=True) + sweat(670, 460, 1.0)
            + bubble(110, 100, 380, '오빠 친구지?\n누군지 말해!', 44, tail=(260, 380))
            + bubble(640, 130, 330, '그… 그게…', 46, tail=(760, 380)), '#FFF0E8', 70, 1060)
    + caption('누군지 물어보니\n오빠가 눈을 피한다.'))
# 5 예고: 봉투 속 쪽지
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 280, 600, 1.0, 'blank', (120, 8))
            + T(280, 300, '?', 100, 'j', ROSE)
            + envelope(420, 760, 200, 125, '', '#FFFFFF', 0, 40, open_=True)
            + memo_card(450, 640, 150, 110, ('…',), -6)
            + char('groom', 780, 600, 1.0, 'smug', (8, 100), flip=True)
            + bubble(560, 100, 400, '안에 쪽지\n읽어 봐.', 46, tail=(740, 360)), '#FFF0F3', 70, 1060)
    + caption('진짜 이유는…\n봉투 속 쪽지에.'))
# 6 결말: 오빠가 용돈 모아 넣은 첫 살림 비상금
pages[6] = (page_bg('#FFF5D8')
    + panel(floor(900, '#F3E1C6') + hearts(10, (100, 110, 520, 300), '#FFC9D2', 676)
            + char('bride', 280, 600, 1.0, 'joy', (130, 130)) + tears(280, 600, 1.0)
            + char('groom', 790, 600, 1.0, 'happy', (8, -8), flip=True)
            + memo_card(380, 820, 330, 200, ('우리 첫 살림', '비상금 ♡', '- 오빠가'), -4)
            + sparkle(360, 830, .7) + sparkle(740, 860, .6)
            + bubble(540, 100, 440, '몇 달 동안\n용돈 모았어.', 44, tail=(760, 380)), '#FFF0F3', 70, 1060)
    + caption('오빠가 몰래 넣은\n첫 살림 비상금이었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 677)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '축의금 정리, 누가 했어요?', 64, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '축의금 정리할 예비부부에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep67')
