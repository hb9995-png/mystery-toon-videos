import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

TOTAL = 9


def shop(y0=130, y1=1060):
    """양복점: 베이지 벽 + 나무 바닥."""
    return (f'<rect x="70" y="{y0}" width="940" height="{y1 - y0}" fill="#F3EBDD"/>'
            f'<rect x="70" y="{y1 - 170}" width="940" height="170" fill="#C9A27A"/>'
            + ''.join(f'<path d="M{x} {y1 - 170} V {y1}" stroke="#B08A63" stroke-width="4"/>' for x in range(170, 1010, 160)))


def room(y0=130, y1=1060, wall='#EAF0FB'):
    return (f'<rect x="70" y="{y0}" width="940" height="{y1 - y0}" fill="{wall}"/>'
            f'<rect x="70" y="{y1 - 160}" width="940" height="160" fill="#C9C3D9"/>')


def shiny(x, y, s):
    """정장 위에 반짝이 (char 좌표 그대로)."""
    out = ''
    for dx, dy, k in ((-60, 150, .5), (50, 200, .6), (-20, 260, .45), (70, 300, .4), (-70, 330, .5), (10, 360, .35)):
        out += sparkle(x + dx * s, y + dy * s, k * s)
    return out


pages = {}
# 1 표지
pages[1] = (page_bg('#FFE4E4') + hearts(22, (40, 40, 1040, 1310), '#FFD0D6', 391)
    + f'<rect x="80" y="70" width="230" height="84" rx="42" fill="{ROSE}"/>' + T(195, 128, '썰툰', 50, 'j', '#fff')
    + T(80, 265, '오빠 예복 맞추던 날', 96, 'j', INK, 'start') + T(80, 390, '끝까지 숨긴 것', 104, 'j', ROSE, 'start')
    + panel(shop(440, 1110) + suit_rack(120, 500, 300) + mirror(800, 470, 170, 380)
            + char('bride', 360, 700, .82, 'happy', (8, -8)) + char('groom', 680, 700, .82, 'smug', (8, 100), flip=True)
            + sparkle(780, 560, .6) + sparkle(600, 520, .45), '#F3EBDD', 440, 1110)
    + f'<rect x="70" y="1150" width="940" height="130" rx="65" fill="#fff" stroke="{ROSE}" stroke-width="6"/>' + T(540, 1235, '+ 마지막에 예복 맞추는 팁 5가지', 54, 'j', INK))
# 2 양복점 도착
pages[2] = (page_bg() + header(2, TOTAL)
    + panel(shop() + suit_rack(110, 200, 380)
            + char('bride', 300, 560, .8, 'happy', (8, -8)) + char('groom', 620, 560, .8, 'joy', (110, 110))
            + tailor(880, 580, .74, 'happy', (8, -8), flip=True)
            + bubble(520, 160, 460, '멋있게 해\n주세요!!', 56, (630, 420)), '#F3EBDD')
    + caption('예복 맞추러 간 날.\n오빠는 아침부터 신났다.'))
# 3 반짝이 정장
pages[3] = (page_bg() + header(3, TOTAL)
    + panel(shop() + mirror(720, 220, 220, 480)
            + char('groom', 520, 560, .9, 'smug', (8, 110)) + shiny(520, 560, .9)
            + char('bride', 200, 600, .78, 'shock', (8, -8)) + sweat(300, 470)
            + bubble(110, 160, 400, '…반짝이?', 58, (220, 470)), '#F3EBDD')
    + caption('오빠가 처음 입어 본 건\n반짝이 정장이었다.'))
# 4 치수 재며 부탁
pages[4] = (page_bg() + header(4, TOTAL)
    + panel(shop() + tape(420, 720, 260)
            + char('groom', 540, 580, .84, 'nervous', (100, 100)) + tailor(830, 600, .76, 'happy', (110, -8), flip=True)
            + char('bride', 175, 640, .66, 'blank', (8, -8))
            + bubble(330, 160, 640, '안주머니 하나만\n꼭 달아 주세요!', 52, (560, 400)), '#F3EBDD')
    + caption('치수 재던 오빠가\n이상한 걸 부탁했다.'))
# 5 비밀
pages[5] = (page_bg() + header(5, TOTAL)
    + panel(room() + char('bride', 300, 680, .9, 'smug', (8, 100)) + char('groom', 740, 680, .9, 'nervous', (120, 120), flip=True)
            + sweat(850, 520) + sweat(620, 560)
            + bubble(110, 160, 380, '주머니를\n왜??', 56, (300, 440))
            + bubble(560, 180, 400, '비밀이야!', 56, (730, 430)), '#EAF0FB')
    + caption('왜냐고 물어도\n끝까지 안 알려 줬다.'))
# 6 가봉
pages[6] = (page_bg() + header(6, TOTAL)
    + panel(shop() + mirror(110, 220, 220, 480)
            + char('groom', 540, 560, .9, 'happy', (8, 150)) + tailor(860, 600, .74, 'happy', (8, -8), flip=True)
            + bubble(560, 160, 420, '딱 맞네요!', 52, (840, 420)), '#F3EBDD')
    + caption('가봉하는 날에도 오빠는\n가슴 쪽만 만졌다.'))
# 7 본식 날 편지
p7 = (f'<rect x="70" y="130" width="940" height="930" fill="#FFF5E6"/>' + chandelier(540, 130, .8)
      + hearts(12, (110, 150, 980, 330), '#FFB8C4', 397)
      + char('bride', 250, 640, .78, 'joy', (8, -8)) + tears(250, 640, .78)
      + char('groom', 820, 640, .78, 'smug', (8, 120), flip=True)
      + letter(390, 800, 300, 210, -6)
      + bubble(540, 270, 440, '제일 떨릴 때\n보려고.', 50, (790, 480)))
pages[7] = (page_bg() + header(7, TOTAL) + panel(p7, '#FFF5E6')
    + caption('본식 날 꺼낸 건\n내가 준 첫 편지였다.'))
# 8 정리
items = [('식장 조명 생각하기', '밝은 곳·어두운 곳 다 비춰 보기'), ('본식 구두 신고 재기', '구두 높이에 바지 길이가 달라져요'),
         ('앉았다 일어나 보기', '오래 입어도 편한지 확인'), ('팔 들어 인사해 보기', '어깨가 끼지 않는지 보기'),
         ('가봉 날짜 넉넉하게', '고칠 시간을 남겨 두기')]
p8 = page_bg() + header(8, TOTAL) + T(540, 230, '예복 맞추는 팁 5가지', 70, 'j')
cols = [ROSE, '#8FD3C1', '#F5B860', '#96B4EE', '#C59BE6']
for i, (a, b) in enumerate(items):
    y = 290 + i * 180
    p8 += f'<rect x="80" y="{y}" width="920" height="156" rx="50" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="160" cy="{y+78}" r="46" fill="{cols[i]}"/>'
    p8 += T(160, y + 98, str(i + 1), 56, 'j', '#fff') + T(240, y + 66, a, 52, 'j', INK, 'start') + T(240, y + 126, b, 44, 'g', '#7A6262', 'start')
p8 += T(540, 1250, '하루 종일 입는 옷이니까!', 46, 'g', ROSE)
pages[8] = p8
# 9 마무리
pages[9] = (page_bg('#FFE4E4') + header(9, TOTAL) + hearts(18, (40, 120, 1040, 700), '#FFD0D6', 399)
    + char('bride', 400, 470, 1.15, 'joy', (6, -40)) + char('groom', 690, 460, 1.15, 'happy', (40, -8))
    + f'<rect x="110" y="820" width="860" height="420" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 930, '저장해 두고', 76, 'j') + T(540, 1040, '예복 맞출 짝꿍에게 공유', 70, 'j', ROSE) + T(540, 1150, '안주머니에 넣고 싶은 건?', 48, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep39')
