# EP15 렌더: 글자만 쓰는 타이포 릴스(그림·음성 없음). 실행: python3 render.py <작업폴더>
# 줄 표기: (글, 크기, 스타일)  스타일: silver | white | blue | muted | box(파란 박스) | under(파란 밑줄)
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ep15"
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/noto/"
BLACK = FD + "NotoSansCJK-Black.ttc"
if not os.path.exists(BLACK): BLACK = FD + "NotoSansCJK-Bold.ttc"
BLUE = (64, 140, 255); WH = (250, 251, 253); MU = (160, 168, 180)
F = lambda s: ImageFont.truetype(BLACK, s, index=1)

SCENES = [  # (길이, 줄들, 줄 등장 간격)
 (1.8, [("세무사가 고개를 저었다", 72, "white"), ("다 비용처리 된다며?", 100, "box")], 0),
 (2.6, [("개인사업자 3년 차", 96, "white"), ("업무용으로", 110, "silver"), ("새 차를 계약했다", 110, "silver")], .35),
 (2.6, [("차값은 전부", 108, "white"), ("경비라고 들었는데", 104, "under")], .4),
 (3.0, [("감가상각비는 1년에", 92, "white"), ("800만원까지만", 128, "blue"), ("넘는 금액은 다음 해로 넘어가요", 54, "muted"), ("소득세법 시행령 제78조의3 · 복식부기의무자", 42, "muted")], .4),
 (3.0, [("운행기록이 없으면", 96, "white"), ("차 관련 비용", 104, "silver"), ("연 1,500만원까지", 104, "under")], .4),
 (3.0, [("계약 전에 챙길 것", 84, "white"), ("운행기록", 120, "box"), ("업무전용 자동차보험", 92, "silver"), ("개인으로 쓴 거리는 경비가 안 돼요", 50, "muted")], .4),
 (3.0, [("사업자 차는 견적부터", 84, "white"), ("세금까지 같이 보기", 84, "silver"), ("cardealor.com", 84, "under")], .35),
]

def background():
    y, x = np.mgrid[0:H, 0:W]
    r = np.hypot((x - W * .5) / W, (y - H * .42) / H)
    g = np.clip(1 - r * 1.3, 0, 1)[..., None]
    a = np.array([7, 8, 11]) + g * np.array([15, 18, 26]) + np.random.default_rng(7).normal(0, 1.3, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))

def sprite(t, s, st):
    f = F(s); l, tp, r, b = f.getbbox(t); w, h = r - l, b - tp; px, py = 44, 34
    im = Image.new("RGBA", (w + 2 * px, h + 2 * py), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = (px - l, py - tp)
    assert im.width <= 1040, (t, im.width)
    if st == "box": d.rectangle([0, 0, im.width, im.height], fill=(28, 104, 235, 255))
    if st == "under": d.rectangle([px, h + py + 14, px + w, h + py + 28], fill=BLUE + (255,))
    if st in ("silver", "under"):
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).text(o, t, font=f, fill=255)
        v = np.linspace(255, 158, im.height)[:, None].repeat(im.width, 1)
        g = np.stack([v, np.minimum(v + 3, 255), np.minimum(v + 9, 255)], -1).astype("uint8")
        im.paste(Image.fromarray(g), (0, 0), m)
    else: d.text(o, t, font=f, fill={"blue": BLUE, "muted": MU}.get(st, WH) + (255,))
    return im

def main():
    bg = background()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", OUT + "/video.mp4"], stdin=subprocess.PIPE)
    tot = 0
    for k, (dur, lines, gap) in enumerate(SCENES):
        sp = [sprite(*l) for l in lines]; sep = 26
        y = 860 - (sum(s.height for s in sp) + sep * (len(sp) - 1)) / 2; pos = []
        for s in sp: pos.append(y); y += s.height + sep
        n = round(dur * FPS); tot += n
        for i in range(n):
            t = i / FPS; z = 1 + .055 * i / n; fr = bg.copy()   # 장면 내내 천천히 확대
            for j, (s, y0) in enumerate(zip(sp, pos)):
                p = 1 if gap == 0 else min(max((t - j * gap + .1) / .3, 0), 1)
                if p <= 0: continue
                e = 1 - (1 - p) ** 3; zz = z * (.93 + .07 * e)
                r = s.resize((round(s.width * zz), round(s.height * zz)), Image.BICUBIC)
                if e < 1: r.putalpha(r.getchannel("A").point(lambda v: int(v * e)))
                cy = 860 + (y0 + s.height / 2 - 860) * z + (1 - e) * 60
                fr.paste(r, (round((W - r.width) / 2), round(cy - r.height / 2)), r)
            ff.stdin.write(fr.tobytes())
        fr.save(f"{OUT}/scene{k+1}.png")
    ff.stdin.close(); ff.wait(); open(OUT + "/dur.txt", "w").write(f"{tot/FPS:.3f}"); print(tot / FPS)
main()
