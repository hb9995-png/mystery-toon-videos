import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '트리에 왜 이걸 달아?!'


def floor(y=900, col='#D9D3C8'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def hat_tree(x, y, s=1.0):
    """꼭대기 별을 낡은 털모자가 덮은 트리."""
    return tree_with(x, y, s, beanie(x, y - 420 * s, .75 * s, worn=True))


pages = {}
# 1 훅: 트리 꼭대기 낡은 털모자, 신부 충격 + 막아서는 신랑
pages[1] = (page_bg('#FBE9EC')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(floor(900, '#E9D6BE') + hat_tree(540, 960, 1.15)
            + char('bride', 230, 640, .9, 'shock', (150, 8))
            + char('groom', 850, 640, .9, 'nervous', (-30, -30), flip=True)
            + sweat(760, 520, 1.0), '#FFF4F6', 250, 1070)
    + caption('크리스마스이브,\n트리 꼭대기에 이게 있었다.', 1100))
# 2 배경: 신혼 첫 트리 같이 꾸미기
pages[2] = (page_bg()
    + panel(floor(900, '#E9D6BE') + window(650, 150, 300, 300) + snow(14, (660, 160, 940, 440), 711)
            + xmas_tree(470, 960, 1.0)
            + char('bride', 220, 640, .85, 'joy', (130, 8))
            + char('groom', 800, 660, .85, 'happy', (8, 120), flip=True)
            + gift_box(130, 900, 150, 120), '#FFF5E6', 70, 1060)
    + caption('신혼집 첫 트리,\n둘이 같이 꾸미기로 했다.'))
# 3 별은 내가 준비할게
pages[3] = (page_bg()
    + panel(floor(900, '#E9D6BE') + xmas_tree(480, 960, .85)
            + char('bride', 210, 640, .85, 'happy', (100, 8))
            + char('groom', 820, 640, .95, 'smug', (8, 130), flip=True)
            + bubble(500, 120, 460, '꼭대기 별은\n내가 준비할게!', 44, tail=(760, 400)), '#EEEAFB', 70, 1060)
    + caption('꼭대기 장식만은\n오빠가 꼭 하겠다길래…'))
# 4 갈등: 버리려는 신부, 막는 오빠
pages[4] = (page_bg()
    + panel(floor(900, '#F1D9DE') + speed(320, 560, '#F8E0E5', 30, 280)
            + char('bride', 290, 640, .95, 'shock', (150, 8))
            + beanie(400, 440, .7, worn=True, rot=12)
            + char('groom', 790, 640, .95, 'nervous', (-30, 110), flip=True) + sweat(690, 500, 1.0)
            + bubble(100, 100, 400, '이 낡은 걸\n왜 달아?!', 46, tail=(270, 390))
            + bubble(590, 100, 380, '그건 안 돼!\n버리지 마!', 44, tail=(770, 390)), '#FFF0E8', 70, 1060)
    + caption('보풀 난 모자를 떼려니\n오빠가 펄쩍 뛴다.'))
# 5 예고: 사진 한 장
pages[5] = (page_bg()
    + panel(floor(900) + char('bride', 280, 640, .95, 'blank', (100, 8))
            + T(280, 340, '?', 100, 'j', ROSE)
            + char('groom', 790, 640, .95, 'smug', (8, 110), flip=True)
            + frame(470, 330, 200, 160, T(570, 430, '?', 60, 'j', '#C49A9A'), '#E8D9B8')
            + bubble(560, 100, 400, '이 사진\n기억 안 나?', 44, tail=(760, 330)), '#FFF0F3', 70, 1060)
    + caption('진짜 이유는…\n오빠가 내민 사진 한 장에.'))
# 6 결말: 첫 겨울 회상
pages[6] = (page_bg('#FFF5D8')
    + panel(f'<rect x="70" y="70" width="940" height="990" fill="#E7EEF5"/>' + snow(30, (80, 80, 1000, 860), 716)
            + floor(900, '#F7F9FC')
            + char('bride', 300, 640, .95, 'joy', (130, 8))
            + char('groom', 780, 640, .95, 'happy', (8, -8), flip=True)
            + beanie(780, 640 - 95 * .95, 1.2 * .95)
            + hearts(8, (430, 380, 650, 560), '#FFC9D2', 717)
            + f'<rect x="100" y="100" width="300" height="80" rx="40" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            + T(250, 155, '처음 만난 겨울', 40, 'j', ROSE)
            + bubble(500, 110, 470, '그날 네가 씌워 준\n모자가 내 별이야.', 40, tail=(720, 380)), '#FFF0F3', 70, 1060)
    + caption('처음 만난 겨울,\n떨던 오빠에게 내가 씌운 모자.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 718)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '버리지 못한 우리 물건 있나요?', 56, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '첫 크리스마스 맞는 커플에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep71')
