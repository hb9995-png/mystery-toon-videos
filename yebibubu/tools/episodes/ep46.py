import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '김장 도우러 온 거 맞아?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def mat(y=900):
    """김장 깔개(파란 비닐)."""
    return f'<rect x="70" y="{y}" width="940" height="300" fill="#8FB8E0"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def gloves(x, y, s=1.0):
    """빨간 고무장갑(손 위에 겹친다)."""
    return f'<ellipse cx="{x}" cy="{y}" rx="{30 * s}" ry="{26 * s}" fill="#E2574C" stroke="{INK}" stroke-width="4"/>'


def cabbage_pile(x, y, n=5, seed=1, salted=False):
    import random
    r = random.Random(seed)
    return ''.join(cabbage(x + (i % 3) * 120 - 120 + r.uniform(-10, 10), y - (i // 3) * 70, .8, r.uniform(-10, 10), salted) for i in range(n))


pages = {}
# 1 훅: 고춧가루 범벅 오빠
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 92, 'j', INK)
    + panel(mat(900) + speed(540, 560, '#FFE8EC', 34, 380)
            + char('momG', 250, 600, .95, 'shock', (8, 130))
            + char('groom', 760, 600, 1.0, 'smug', (100, 8), flip=True)
            + red_smudge(700, 560, 1.3) + red_smudge(800, 520, 1.0) + red_smudge(760, 760, 1.4)
            + basin(780, 1060, 380, '#E06C7A', 'kimchi') + cabbage(540, 1000, .9, -8), '#FFF5E6', 250, 1070)
    + caption('오빠가 처음으로 우리 집\n김장을 도우러 왔다.'))
# 2 의욕 100%
pages[2] = (page_bg()
    + panel(floor(880, '#E9D6BE') + cabbage_pile(780, 960, 6, 2)
            + char('groom', 360, 580, 1.0, 'joy', (8, 130))
            + sparkle(160, 300, 1.2) + sparkle(620, 560, 1.0)
            + bubble(560, 150, 420, '오늘 제가\n다 할게요!', 50, tail=(470, 380)), '#FFF5E6', 70, 1060)
    + caption('처음 하는 김장이라\n의욕 100%.'))
# 3 절인 배추 나르기
pages[3] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('dadG', 280, 580, .95, 'happy', (8, 130)) + basin(280, 1000, 340, '#96B4EE') + cabbage_pile(280, 890, 3, 4, True)
            + char('groom', 760, 620, .95, 'nervous', (100, 100), flip=True) + sweat(650, 520, 1.3) + sweat(870, 560, 1.0)
            + basin(760, 960, 320, '#F2A65A') + cabbage_pile(760, 860, 3, 5, True)
            + bubble(130, 140, 340, '이제 열 통\n남았네~', 48, tail=(260, 390)), '#EAF2FB', 70, 1060)
    + caption('절인 배추 나르다가\n허리부터 접혔다.'))
# 4 속 넣기 → 간만 열 번
pages[4] = (page_bg()
    + panel(mat(880) + basin(540, 1040, 420, '#E06C7A', 'kimchi')
            + char('bride', 250, 580, .95, 'blank', (8, -8)) + sweat(350, 480, 1.1)
            + char('groom', 800, 580, .95, 'joy', (8, 130), flip=True) + red_smudge(760, 640, 1.0)
            + bubble(560, 140, 400, '간 보는 중!\n(열 번째)', 48, tail=(780, 380)), '#FFF5E6', 70, 1060)
    + caption('속 넣기 담당인데\n간만 열 번 봤다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(880, '#E9D6BE') + fridge(760, 360, 240, 500)
            + char('bride', 160, 640, .76, 'nervous', (8, -8)) + char('groom', 370, 640, .76, 'nervous', (8, -8))
            + char('momG', 600, 620, .8, 'smug', (8, 130), flip=True)
            + bubble(570, 130, 400, '사위, 이리 와\n볼래?', 48, tail=(620, 400)), '#FFF5E6', 70, 1060)
    + caption('다 끝나고 엄마가\n꺼낸 건…'))
# 6 결말: 제일 큰 통 '우리 사위 몫'
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 140, 980, 360), '#FFC9D2', 461) + floor(880, '#F3E6D6')
            + kimchi_tub(370, 690, 340, 260, '우리 사위 몫', size=50) + kimchi_tub(140, 820, 180, 130) + kimchi_tub(760, 820, 180, 130, '', lid='#96B4EE')
            + char('momG', 200, 520, .8, 'joy', (8, -8)) + char('groom', 860, 520, .8, 'joy', (8, -8), flip=True) + tears(860, 520, .9)
            + bubble(560, 120, 400, '어머님…\n감사합니다ㅠㅠ', 46, tail=(820, 340)), '#FFF0F3', 70, 1060)
    + caption('제일 큰 통에\n"우리 사위 몫" ♥'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 467)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8)) + red_smudge(640, 400, 1.0)
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '같이 김장해 본 적', 76, 'j') + T(540, 1030, '있어요?', 72, 'j', ROSE)
    + T(540, 1140, '올해 김장 같이 갈 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep46')
