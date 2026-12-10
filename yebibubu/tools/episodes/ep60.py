import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말(집 고르는 기준)은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '신혼집,\n역 앞? 공원 앞?'
QS = [  # (질문, A, B, 신부, 신랑, 해설)
    ('집 위치는?', '역이\n가까운 집', '공원이\n가까운 집', 'B', 'A', '나는 공원 앞,\n오빠는 역 앞.'),
    ('몇 층이 좋아?', '높은 층\n전망 최고', '낮은 층\n나가기 편함', 'A', 'A', '이건 둘 다 A.\n야경은 못 참지!'),
    ('넓은 거실 vs 방?', '거실이\n넓은 집', '방이\n하나 더', 'A', 'B', '나는 넓은 거실,\n오빠는 방 하나 더.'),
]
A_BG, B_BG = '#FFE1E6', '#D9F2EA'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 집 안내지를 들고 맞서는 둘 + 질문
pages[1] = (page_bg('#E9E7F2')
    + T(540, 140, HOOK, 92, 'j', INK, lh=1.25)
    + panel(floor(900, '#DCD7EA') + storm(540, 420, 1.0)
            + char('bride', 260, 620, 1.0, 'shock', (8, 130))
            + char('groom', 820, 620, 1.0, 'blank', (8, 120), flip=True)
            + paper(330, 700, 190, 140, '공원 앞', size=36, rot=-6, title_col='#3E9C83')
            + paper(560, 700, 190, 140, '역 앞', size=36, rot=6, title_col=ROSE), '#F4F2FA', 290, 1070)
    + caption('집 보러 다닌 지 한 달.\n너라면 어느 쪽?', 1100))

for i, (q, a, b, bride, groom, cap) in enumerate(QS):
    no = i + 2
    inner = f'<rect x="70" y="70" width="470" height="990" fill="{A_BG}"/><rect x="540" y="70" width="470" height="990" fill="{B_BG}"/>'
    inner += f'<rect x="100" y="100" width="880" height="130" rx="40" fill="#fff" stroke="{INK}" stroke-width="5"/>'
    inner += f'<rect x="124" y="130" width="120" height="70" rx="35" fill="{ROSE}"/>' + T(184, 181, f'Q{i + 1}', 48, 'j', '#fff')
    inner += T(610, 186, q, 58, 'j', INK)
    for side, txt, cx, col in (('A', a, 305, ROSE), ('B', b, 775, '#3E9C83')):
        inner += f'<rect x="{cx - 200}" y="270" width="400" height="230" rx="36" fill="#fff" stroke="{col}" stroke-width="6"/>'
        inner += T(cx - 172, 322, side, 44, 'j', col, 'start') + T(cx, 395, txt, 52, 'j', INK)
    if bride == groom:
        cx = 305 if bride == 'A' else 775
        inner += char('bride', cx - 55, 790, .74, 'joy', (6, -50)) + char('groom', cx + 135, 785, .74, 'joy', (50, -6))
        inner += hearts(6, (cx - 200, 560, cx + 200, 640), '#FF9FB0', no + 600)
        other = 775 if cx == 305 else 305
        inner += T(other, 800, '(아무도 없음)', 50, 'g', '#9A9090')
    else:
        bx = 305 if bride == 'A' else 775; gx = 775 if bx == 305 else 305
        inner += char('bride', bx, 770, .95, 'smug', (8, -45), flip=bx > 540)
        inner += char('groom', gx, 770, .95, 'blank' if i == 0 else 'happy', (45, -8), flip=gx > 540)
        inner += vs_badge(540, 740, 64)
    pages[no] = page_bg() + panel(inner, '#FFF7EE', 70, 1060) + caption(cap)

# 5 예고
pages[5] = (page_bg()
    + panel(floor(900, '#E9D6BE') + char('bride', 330, 600, 1.0, 'nervous', (8, 130)) + char('groom', 750, 600, 1.0, 'nervous', (130, -8), flip=True)
            + T(330, 260, '?', 120, 'j', ROSE) + T(750, 260, '?', 120, 'j', '#3E9C83') + T(540, 210, '…', 100, 'j', INK), '#FFF5E6', 70, 1060)
    + caption('이렇게 다른 우리가 정한\n집 고르는 기준은…'))
# 6 결말: 우리 기준
r = (page_bg('#FFF5D8') + speed(540, 900, '#FFE9B8', 40, 300)
     + f'<rect x="100" y="90" width="880" height="280" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
     + T(540, 190, '우리 둘의 집 고르는 기준', 56, 'g', '#7A6262') + T(540, 300, '출퇴근은 둘 다 비슷하게!', 70, 'j', ROSE)
     + char('bride', 430, 720, 1.05, 'joy', (6, 120)) + char('groom', 690, 710, 1.05, 'joy', (120, -6))
     + plant(150, 980, 1.0) + plant(930, 980, .9)
     + hearts(8, (300, 420, 820, 540), '#FF9FB0', 606))
pages[6] = r + caption('한 사람만 멀지 않게,\n둘 다 비슷한 거리로!')
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 607)
    + char('bride', 400, 430, 1.15, 'happy', (6, -40)) + char('groom', 690, 420, 1.15, 'smug', (40, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '댓글로 1B 2A 3A …', 74, 'j') + T(540, 1030, '예비 배우자 태그하기', 70, 'j', ROSE)
    + T(540, 1140, '우리 커플 집 고르는 기준도 들려주세요', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep60')
