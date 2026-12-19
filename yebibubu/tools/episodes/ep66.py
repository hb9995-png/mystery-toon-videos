import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '이 사진을 왜 골랐어?!'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def photo(x, y, w, mood, who='bride', bg='#DDEBF7', rot=0, mark=''):
    """웨딩 사진 한 장(인화지). (x, y) 왼쪽 위. 안에 캐릭터 얼굴이 잘려 보인다."""
    h = w * 1.18; iw = w - 24; ih = h - 60
    s = iw / 330
    inner = (f'<svg x="{x + 12}" y="{y + 12}" width="{iw}" height="{ih}" overflow="hidden">'
             f'<rect width="{iw}" height="{ih}" fill="{bg}"/>' + char(who, iw / 2, ih * .52, s, mood, (8, -8)) + '</svg>')
    out = (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="{INK}" stroke-width="5"/>' + inner
           + f'<rect x="{x + 12}" y="{y + 12}" width="{iw}" height="{ih}" fill="none" stroke="{INK}" stroke-width="3"/>')
    if mark:
        out += T(x + w / 2, y + h - 14, mark, w * .17, 'j', ROSE)
    return out + '</g>'


pages = {}
# 1 훅: 오빠가 고른 사진 더미(전부 웃다 눈 감은 내 얼굴) 앞에서 놀란 신부
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(floor(930, '#F3E6D6') + speed(540, 560, '#FFE8EC', 34, 380)
            + photo(330, 300, 200, 'joy', rot=-8, mark='ㅋㅋㅋ')
            + photo(560, 290, 200, 'joy', bg='#FBE3EA', rot=7, mark='ㅋㅋㅋ')
            + char('bride', 200, 660, .85, 'shock', (150, 150)) + sweat(300, 540, 1.1)
            + char('groom', 880, 660, .85, 'nervous', (-30, -30), flip=True) + sweat(780, 550, 1.1), '#FFF5E6', 250, 1070)
    + caption('오빠가 고른 웨딩 사진,\n전부 이 얼굴이다.', 1100))
# 2 배경: 촬영 원본 300장, 각자 20장씩
pages[2] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('s', '웨딩 촬영 원본 도착'), ('l', '300장이래!!', '오빠'), ('r', '각자 20장씩\n골라서 보내기!'), ('l', '콜!', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('촬영 원본 300장,\n각자 20장씩 고르기로.'))
# 3 내 셀렉: 각도·조명 완벽한 사진만
pages[3] = (page_bg()
    + panel(floor(900)
            + photo(110, 130, 210, 'happy', rot=-5) + photo(340, 110, 210, 'smug', bg='#FBE3EA', rot=3)
            + photo(570, 130, 210, 'happy', bg='#E7F2DF', rot=-3)
            + char('bride', 320, 720, .9, 'smug', (8, 120))
            + char('groom', 850, 720, .85, 'blank', (8, -8), flip=True)
            + bubble(500, 390, 340, '이게 웨딩\n사진이지~', 46, tail=(420, 620)), '#EEEAFB', 70, 1060)
    + caption('내 20장은 각도·조명\n완벽한 사진만.'))
# 4 갈등: 오빠 셀렉 도착
pages[4] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '내 20장 보냄!', '오빠'), ('r', '전부 눈 감고\n웃는 사진인데?'), ('r', '장난해??'), ('l', '진짜 이게\n제일 예뻐', '오빠')], 52),
            '#4E4A5A', 70, 1060)
    + caption('오빠 20장은 전부\n눈 감고 웃는 사진.'))
# 5 예고: 삐진 신부, 휴대폰 내미는 오빠
pages[5] = (page_bg()
    + panel(floor(880) + sofa(120, 700, 420)
            + char('bride', 330, 560, .9, 'blank', (8, 8)) + T(330, 250, '흥', 90, 'j', ROSE)
            + char('groom', 790, 600, .95, 'smug', (8, -8), flip=True)
            + bubble(560, 100, 420, '이거 다\n공통점 있어', 46, tail=(760, 360)), '#FFF0F3', 70, 1060)
    + caption('진짜 이유는…\n오빠의 다음 한마디에.'))
# 6 결말: 전부 오빠 보고 웃던 순간 → 앨범은 반반
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 120, 980, 330), '#FFC9D2', 666) + floor(900, '#F3E6D6')
            + photo(420, 360, 220, 'joy', bg='#FBE3EA', rot=-4)
            + char('bride', 240, 640, .9, 'joy', (130, 130)) + tears(240, 640, .9)
            + char('groom', 850, 640, .9, 'happy', (8, -8), flip=True)
            + bubble(400, 100, 580, '전부 너가 나 보고\n웃던 순간이야', 44, tail=(800, 400))
            + sparkle(680, 380, .7) + sparkle(400, 420, .6), '#FFF0F3', 70, 1060)
    + caption('그래서 앨범은 반반.\n내 셀렉 + 오빠 셀렉.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 667)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '웨딩 사진 셀렉, 누가 해요?', 66, 'j') + T(540, 1030, '댓글로 알려 주세요', 70, 'j', ROSE)
    + T(540, 1140, '셀렉 앞둔 예비 배우자에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep66')
