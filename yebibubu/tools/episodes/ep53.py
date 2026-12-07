import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '눈사람을 왜 냉동실에?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


pages = {}
# 1 훅: 오빠가 냉동실에 눈사람을 넣는 순간
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 86, 'j', INK)
    + panel(floor(900, '#F3E6D6') + speed(540, 600, '#FFE8EC', 34, 380)
            + freezer_open(640, 420, 280, 440, snowman(780, 690, 1.05))
            + char('groom', 515, 610, .9, 'smug', (8, 120), flip=True)
            + char('bride', 200, 630, .8, 'shock', (8, 130)) + sweat(290, 530, 1.1)
            + icebox(120, 900, 230, 150)
            + bubble(110, 280, 400, '그걸 왜\n거기 넣어?!', 46, tail=(210, 500)), '#EAF2FB', 250, 1070)
    + caption('오빠가 퇴근길에\n눈사람을 들고 왔다.'))
# 2 시작: 오빠 동네는 첫눈
pages[2] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '첫눈 왔어!!! ❄️', '오빠'), ('r', '여긴 비 와…ㅠ'), ('r', '첫눈은 같이\n보고 싶었는데'), ('l', '잠깐만…', '오빠')], 54),
            '#4E4A5A', 70, 1060)
    + caption('오빠 회사 쪽만\n첫눈이 왔다.'))
# 3 답장 없는 한 시간 + 나 혼자 빗소리
pages[3] = (page_bg()
    + panel(window(560, 150, 360, 400, sun=False)
            + ''.join(f'<path d="M{600 + i * 46} {180 + (i * 53) % 300} l -10 36" stroke="#7FA7C9" stroke-width="5" stroke-linecap="round"/>' for i in range(7))
            + floor(880, '#E9D6BE')
            + char('bride', 330, 600, .95, 'blank', (8, 110)) + phone(380, 640, 120, 200)
            + T(300, 250, '읽고 답이\n없다…', 60, 'j', '#7A6262'), '#FFF5E6', 70, 1060)
    + caption('"잠깐만" 하고는\n한 시간째 조용했다.'))
# 4 수상한 카톡
pages[4] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '냉동실 한 칸만\n비워 줘!', '오빠'), ('r', '왜?? 뭐 사 와?'), ('l', '비밀 ㅎㅎ', '오빠'), ('r', '불안한데…')], 54),
            '#4E4A5A', 70, 1060)
    + caption('그리고 온\n수상한 카톡.'))
# 5 예고
pages[5] = (page_bg()
    + panel(floor(880, '#E9D6BE')
            + char('groom', 330, 600, .95, 'joy', (100, 100)) + icebox(220, 820, 230, 150)
            + snow(14, (90, 100, 1000, 500), 53)
            + char('bride', 760, 600, .9, 'nervous', (8, 8), flip=True) + sweat(660, 490, 1.1)
            + bubble(540, 150, 420, '눈사람을 왜\n들고 왔어…?', 46, tail=(760, 400)), '#EAF2FB', 70, 1060)
    + caption('오빠가 눈을 들고 온\n진짜 이유는…'))
# 6 결말: 눈사람 두 개 = 우리 둘, 첫눈 같이 본 걸로
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(12, (100, 140, 980, 330), '#FFC9D2', 531) + floor(880, '#F3E6D6')
            + freezer_open(560, 380, 320, 460, snowman(655, 665, .95, '#E06C7A') + snowman(790, 665, .95, '#96B4EE'))
            + char('bride', 280, 600, .85, 'joy', (8, -8)) + tears(280, 600, .85)
            + bubble(110, 130, 420, '첫눈, 같이\n본 걸로 하자', 46, tail=(280, 400)), '#FFF0F3', 70, 1060)
    + caption('첫눈 못 본 나를 위해\n눈을 담아 왔다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 537) + snow(16, (40, 60, 1040, 700), 538)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'smug', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '올해 첫눈,', 76, 'j') + T(540, 1030, '누구랑 봤어요?', 72, 'j', ROSE)
    + T(540, 1140, '첫눈 같이 볼 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep53')
