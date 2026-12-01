import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extra import *

TOTAL = 9


def tag(n, label):
    return (f'<rect x="100" y="160" width="{110 + len(label) * 50}" height="80" rx="40" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            + f'<circle cx="140" cy="200" r="28" fill="{ROSE}"/>' + T(140, 215, str(n), 40, 'j', '#fff')
            + T(184, 218, label, 46, 'j', INK, 'start'))


def scene(no, n, label, bg, inner, cap):
    return page_bg() + header(no, TOTAL) + panel(inner + tag(n, label), bg) + caption(cap)


def floor(y=880, col='#E9D6BE'):
    return f'<rect x="70" y="{y}" width="940" height="300" fill="{col}"/><path d="M70 {y} H 1010" stroke="{INK}" stroke-width="5"/>'



def big_phone(x, y, w=300, h=520, inner=''):
    return phone(x, y, w, h, '#FFF8F0', inner)


def pin(x, y, s=1.0):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0 0 C -50 -60 -40 -110 0 -110 C 40 -110 50 -60 0 0 Z" fill="{ROSE}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y - 72 * s}" r="{16 * s}" fill="#fff" stroke="{INK}" stroke-width="4"/>')


def msg_pile(x, y, n=6):
    s = ''
    for i in range(n):
        xx = x + (i % 3) * 175 - 40; yy = y + (i // 3) * 95 + (i % 2) * 14
        s += f'<rect x="{xx}" y="{yy}" width="150" height="66" rx="24" fill="{["#fff", "#FFE36A"][i % 2]}" stroke="{INK}" stroke-width="4"/>'
        s += T(xx + 75, yy + 46, ['축하해!', '♥♥', '결혼 축하!'][i % 3], 34, 'g')
    return s


pages = {}
# 1 표지
pages[1] = (page_bg('#FFE4E4') + hearts(22, (40, 40, 1040, 1310), '#FFD0D6', 421)
    + f'<rect x="80" y="70" width="240" height="84" rx="42" fill="{ROSE}"/>' + T(200, 128, '공감 주의', 50, 'j', '#fff')
    + T(80, 265, '모바일 청첩장 만들면', 96, 'j', INK, 'start') + T(80, 395, '생기는 일 7가지', 108, 'j', ROSE, 'start')
    + panel(floor(960, '#F3E6D6') + big_phone(440, 520, 200, 360, invite_card(462, 640, 156))
            + char('bride', 260, 720, .8, 'joy', (8, 120)) + char('groom', 820, 720, .8, 'happy', (120, -8), flip=True), '#FFF5E6', 440, 1110)
    + f'<rect x="70" y="1150" width="940" height="130" rx="65" fill="#fff" stroke="{ROSE}" stroke-width="6"/>' + T(540, 1235, '+ 몇 개 공감했는지 댓글로', 58, 'j', INK))
# 2 사진
pages[2] = scene(2, 1, '사진 고르기 끝이 없다', '#F4ECFA',
    floor(900, '#E5DAF0') + frame(140, 320, 200, 160, '', '#C59BE6') + frame(440, 300, 200, 160, '', '#96B4EE') + frame(740, 320, 200, 160, '', '#FFB3C1')
    + char('bride', 340, 630, .85, 'nervous', (8, -8)) + char('groom', 720, 630, .85, 'blank', (8, -8), flip=True) + sweat(450, 500),
    '대표 사진 한 장 고르다\n주말이 다 갔다.')
# 3 인사말
pages[3] = scene(3, 2, '인사말은 계속 고친다', '#FFF5E6',
    floor(880) + memo_card(560, 330, 330, 230, ['서로를 아끼며', '저희 두 사람이...', '(다시 쓰기)'], -4)
    + char('bride', 330, 600, 1.0, 'nervous', (8, -8)) + sweat(450, 460),
    '인사말 한 줄을\n몇 번이나 고쳐 썼다.')
# 4 오시는 길
pages[4] = scene(4, 3, '지도를 몇 번씩 눌러 봄', '#EEF6EA',
    floor(900, '#D7E8CF') + big_phone(560, 300, 300, 520, f'<rect x="576" y="340" width="268" height="440" fill="#E6F1DF"/>'
        + f'<path d="M576 480 H 844 M 700 340 V 780 M 576 650 L 844 560" stroke="#fff" stroke-width="18"/>' + pin(710, 600, 1.0))
    + char('groom', 300, 620, .95, 'smug', (8, 120)),
    '오시는 길 링크가\n잘 열리는지 또 눌러 봤다.')
# 5 보내기 버튼
pages[5] = scene(5, 4, '보내기 버튼 앞에서 멈춤', '#E8E4F4',
    floor(900, '#D2CCE0') + big_phone(380, 300, 320, 540, f'<rect x="440" y="700" width="200" height="80" rx="40" fill="{ROSE}" stroke="{INK}" stroke-width="4"/>'
        + T(540, 755, '보내기', 44, 'j', '#fff') + invite_card(440, 400, 200))
    + char('bride', 190, 660, .8, 'nervous', (8, -8)) + char('groom', 880, 660, .8, 'nervous', (8, -8), flip=True) + sweat(290, 520) + sweat(780, 520),
    '단톡방에 보내기 전\n둘 다 숨을 참았다.')
# 6 오타
pages[6] = scene(6, 5, '오타는 보낸 뒤에 보인다', '#FFF0E0',
    speed(300, 560, '#FFE3D2', 30, 260) + floor(880, '#F3E6D6') + big_phone(560, 330, 320, 500, T(720, 540, ['예식 장소', '오타 발견!'], 44, 'j', ROSE))
    + char('bride', 300, 620, .95, 'shock', (8, -8)) + sweat(420, 480),
    '꼼꼼히 봤는데\n보내고 나서야 보였다.')
# 7 축하 답장
pages[7] = scene(7, 6, '축하 답장에 밤샘', '#2E3350',
    f'<circle cx="860" cy="330" r="70" fill="#FFF3B8"/>' + floor(900, '#3E4466') + msg_pile(290, 250, 6)
    + char('bride', 330, 650, .85, 'joy', (8, -8)) + char('groom', 730, 650, .85, 'joy', (8, -8), flip=True) + phone(290, 790, 80, 130) + phone(690, 790, 80, 130),
    '축하 연락에 하나하나\n답하다 보니 새벽이었다.')
# 8 부모님 버전
pages[8] = scene(8, 7, '부모님 버전은 따로', '#FFF5E6',
    floor(900) + sofa(260, 700, 560) + big_phone(450, 300, 180, 320, T(540, 450, ['글씨', '크게!'], 50, 'j', ROSE))
    + char('momG', 310, 560, .9, 'happy', (8, 120)) + char('bride', 760, 580, .85, 'joy', (120, -8), flip=True),
    '부모님 지인분들 보실 건\n문구를 따로 만들었다.')
# 9 마무리
pages[9] = (page_bg('#FFE4E4') + header(9, TOTAL) + hearts(18, (40, 120, 1040, 700), '#FFD0D6', 429)
    + invite_card(150, 200, 180, -10)
    + char('bride', 400, 470, 1.15, 'joy', (6, -40)) + char('groom', 690, 460, 1.15, 'happy', (40, -8))
    + f'<rect x="110" y="820" width="860" height="420" rx="60" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    + T(540, 925, '몇 개 공감했어요?', 76, 'j') + T(540, 1035, '댓글로 번호 남기기', 76, 'j', ROSE)
    + T(540, 1145, '청첩장 만드는 예비 배우자에게 공유!', 46, 'g', '#7A6262')
    + T(540, 1310, '@yebibubu.toon', 40, 'j', '#C49A9A'))

if __name__ == '__main__':
    render(pages, sys.argv[1] if len(sys.argv) > 1 else 'out/ep42')
