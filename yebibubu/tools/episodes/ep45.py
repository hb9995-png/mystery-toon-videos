import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

# 2026-12-01 규칙: 첫 컷 = 갈등 장면 + 질문 한 줄, 결말은 마지막 앞 컷에서만, 7컷 짧게.
DURS = '1.8,2.5,2.5,2.5,2.5,3.0,3.0'
HOOK = '인사했는데 왜 답이 없지?'


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'


def dots(x, y, col='#7A6262'):
    return ''.join(f'<circle cx="{x + i * 46}" cy="{y}" r="14" fill="{col}"/>' for i in range(3))


pages = {}
# 1 훅: 단톡방 첫 인사, 모두 읽고 조용
pages[1] = (page_bg('#FFE4E4')
    + T(540, 175, HOOK, 88, 'j', INK)
    + panel(floor(900, '#F3E6D6') + char('bride', 250, 600, .95, 'nervous', (8, 130)) + sweat(350, 500, 1.2)
            + chat_box(470, 290, 500, 700, '우리 가족 (4)',
                       [('s', '초대됐어요'), ('r', '안녕하세요!\n잘 부탁드려요☺'), ('s', '모두 읽음'), ('s', '10분째 조용…')], 46)
            + dots(670, 900), '#FFF5E6', 250, 1070)
    + caption('오빠네 가족 단톡방에\n첫 인사를 보냈다.'))
# 2 배경: 오빠가 초대
pages[2] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('l', '우리 가족 단톡방\n초대할게!', '오빠'), ('r', '헉 지금??'), ('l', '엄마가 너도\n들어오래 ㅎㅎ', '오빠'), ('s', '단톡방 초대됨')], 54),
            '#4E4A5A', 70, 1060)
    + caption('어제 오빠가 가족 단톡방에\n나를 초대했다.'))
# 3 인사 고민 30분
draft = (f'<rect x="560" y="200" width="380" height="440" rx="18" fill="#fff" stroke="{INK}" stroke-width="5" transform="rotate(4 750 420)"/>'
         + T(750, 270, '첫 인사 초안', 44, 'j', ROSE)
         + T(750, 350, '안녕하세요 어머님', 38, 'g') + f'<path d="M600 340 H 900" stroke="{ROSE}" stroke-width="6"/>'
         + T(750, 430, '처음 인사드려요!!', 38, 'g') + f'<path d="M600 420 H 900" stroke="{ROSE}" stroke-width="6"/>'
         + T(750, 510, '반갑습니다 ^^', 38, 'g') + f'<path d="M620 500 H 880" stroke="{ROSE}" stroke-width="6"/>'
         + T(750, 590, '안녕하세요!…?', 38, 'g'))
pages[3] = (page_bg()
    + panel(floor(880, '#E9D6BE') + draft + char('bride', 300, 560, 1.0, 'nervous', (8, 130))
            + sweat(410, 470, 1.1) + phone(190, 700, 120, 200, '#DCE9F6')
            + T(250, 220, '30분째…', 64, 'j', '#7A6262'), '#FFF5E6', 70, 1060)
    + caption('인사 한 줄 쓰는 데\n30분이 걸렸다.'))
# 4 보냈는데 조용
pages[4] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '우리 가족 (4)',
                     [('r', '안녕하세요!\n잘 부탁드려요☺'), ('s', '모두 읽음'), ('s', '5분 지남'), ('s', '10분 지남')], 54)
            + dots(494, 880, '#4E4A5A'), '#4E4A5A', 70, 1060)
    + caption('다 읽었는데\n아무도 답이 없다.'))
# 5 예고
pages[5] = (page_bg()
    + panel(chat_box(220, 120, 640, 900, '오빠♥',
                     [('r', '오빠 나 뭐\n잘못했어? ㅠㅠ'), ('l', '아 그거 ㅋㅋㅋ', '오빠'), ('l', '지금 셋이서\n회의 중이야', '오빠'), ('r', '회의???')], 54),
            '#4E4A5A', 70, 1060)
    + caption('오빠가 말해 준\n진짜 이유는…'))
# 6 결말: 환영 이모티콘 회의
pages[6] = (page_bg('#FFF5D8')
    + panel(hearts(10, (100, 140, 980, 330), '#FFC9D2', 451) + floor(880, '#E9D6BE')
            + char('momB', 260, 560, .82, 'joy', (8, 130)) + phone(330, 640, 90, 150, '#FFF0F3')
            + char('groom', 540, 570, .82, 'smug', (8, -8))
            + char('dadB', 820, 560, .82, 'nervous', (8, 130), flip=True) + phone(690, 640, 90, 150, '#FFF0F3')
            + bubble(110, 150, 380, '제일 귀여운\n이모티콘으로!', 46, tail=(250, 400))
            + bubble(640, 150, 330, '하트 몇 개\n보내지?', 46, tail=(800, 400)), '#EEEAFB', 70, 1060)
    + caption('환영 이모티콘을 뭘로 할지\n셋이 회의 중이었다.'))
# 7 마무리
pages[7] = (page_bg('#FFE4E4') + hearts(18, (40, 60, 1040, 700), '#FFD0D6', 457)
    + char('bride', 400, 430, 1.15, 'joy', (6, 120)) + char('groom', 690, 420, 1.15, 'joy', (120, -8))
    + f'<rect x="110" y="800" width="860" height="440" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 915, '단톡방 첫 인사,', 76, 'j') + T(540, 1030, '뭐라고 했어요?', 72, 'j', ROSE)
    + T(540, 1140, '첫 인사 고민 중인 예비 배우자에게 공유!', 44, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep45')
