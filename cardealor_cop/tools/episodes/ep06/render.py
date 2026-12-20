# EP06 렌더: 글자 릴스(음성 없음). 실행: python3 render.py <작업폴더>
# 장면 이미지(2배 크기) → 살짝 확대·이동하는 프레임 → video.mp4, 장면 png 는 확인용으로 남긴다.
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ep06"
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
JUA = os.path.join(HERE, "..", "..", "fonts", "Jua.ttf")
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
TEAL = (11, 94, 83); TD = (7, 52, 47); OR = (217, 72, 15); INK = (20, 30, 30)
WH = (255, 255, 255); BG = (238, 242, 240); RED = (214, 48, 42); MUTED = (96, 110, 106)
SKIN = (244, 205, 176); HAIR = (44, 36, 36)
J = lambda s: ImageFont.truetype(JUA, int(s))
N = lambda s: ImageFont.truetype(SANS, int(s), index=1)


def grad(top, bot):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        a = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] * (1 - a) + bot[i] * a) for i in range(3)))
    return im


def text_c(d, y, lines, font, fill, gap=1.28):
    s = font.size
    for k, t in enumerate(lines):
        d.text((W / 2, y + k * s * gap), t, font=font, fill=fill, anchor="mm")


def paper(d, x, y, w, rows, marks=(), qmarks=False):
    d.rounded_rectangle([x + 10, y + 14, x + w + 10, y + 120 + len(rows) * 96 + 14], 22, fill=(170, 180, 176))
    d.rounded_rectangle([x, y, x + w, y + 120 + len(rows) * 96], 22, fill=WH)
    d.text((x + w / 2, y + 58), "신차 견적서", font=J(60), fill=INK, anchor="mm")
    d.line([(x + 40, y + 104), (x + w - 40, y + 104)], fill=TEAL, width=6)
    for k, r in enumerate(rows):
        yy = y + 150 + k * 96
        d.text((x + 50, yy), r, font=J(54), fill=INK, anchor="lm")
        d.rounded_rectangle([x + w - 250, yy - 16, x + w - 50, yy + 16], 12, fill=(222, 229, 226))
        if k in marks:
            d.rounded_rectangle([x + 22, yy - 40, x + w - 22, yy + 40], 30, outline=RED, width=7)
            if qmarks:
                d.text((x + w + 18 - (k % 2) * (w + 90), yy), "?", font=J(90), fill=RED, anchor="mm")


def person(d, cx, cy, mood="plain", top=(58, 104, 168), s=1.0):
    r = 100 * s
    d.rounded_rectangle([cx - 160 * s, cy + 150 * s, cx + 160 * s, cy + 700 * s], int(110 * s), fill=top)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.chord([cx - r - 6, cy - r - 24, cx + r + 6, cy + 40 * s], 186, 354, fill=HAIR)
    for e in (-40, 40):
        ex = cx + e * s
        if mood == "shock":
            d.ellipse([ex - 20 * s, cy - 12 * s, ex + 20 * s, cy + 30 * s], fill=WH, outline=INK, width=4)
            d.ellipse([ex - 7 * s, cy + 2 * s, ex + 7 * s, cy + 16 * s], fill=INK)
        elif mood == "happy":
            d.arc([ex - 17 * s, cy - 4 * s, ex + 17 * s, cy + 24 * s], 190, 350, fill=INK, width=7)
        else:
            d.ellipse([ex - 9 * s, cy + 2 * s, ex + 9 * s, cy + 22 * s], fill=INK)
            if mood == "worry":
                d.line([(ex - 20 * s, cy - 20 * s - (e > 0) * 12 * s), (ex + 20 * s, cy - 20 * s - (e < 0) * 12 * s)], fill=INK, width=6)
    if mood == "shock":
        d.ellipse([cx - 18 * s, cy + 46 * s, cx + 18 * s, cy + 88 * s], fill=(130, 42, 42))
    elif mood == "happy":
        d.chord([cx - 30 * s, cy + 30 * s, cx + 30 * s, cy + 80 * s], 0, 180, fill=(170, 60, 56))
    elif mood == "worry":
        d.arc([cx - 22 * s, cy + 56 * s, cx + 22 * s, cy + 86 * s], 200, 340, fill=INK, width=6)
    else:
        d.line([(cx - 16 * s, cy + 64 * s), (cx + 16 * s, cy + 64 * s)], fill=INK, width=6)


def car(d, cx, cy, s=1.0, col=(232, 236, 240)):
    sh = tuple(int(v * .86) for v in col); g = (86, 120, 138)
    P = lambda pts: [(cx + (px - 450) * s, cy + (py - 215) * s) for px, py in pts]
    B = lambda b: [cx + (b[0] - 450) * s, cy + (b[1] - 215) * s, cx + (b[2] - 450) * s, cy + (b[3] - 215) * s]
    d.ellipse(B([60, 370, 840, 420]), fill=(170, 180, 176))
    d.polygon(P([(215, 170), (310, 52), (620, 52), (760, 175)]), fill=col)
    d.rounded_rectangle(B([40, 160, 870, 330]), int(62 * s), fill=col)
    d.rounded_rectangle(B([40, 255, 870, 330]), int(40 * s), fill=sh)
    d.polygon(P([(250, 168), (325, 76), (462, 76), (462, 168)]), fill=g)
    d.polygon(P([(482, 168), (482, 76), (610, 76), (714, 168)]), fill=g)
    d.polygon(P([(40, 205), (98, 205), (84, 240), (42, 240)]), fill=(255, 226, 130))
    d.rounded_rectangle(B([826, 196, 872, 244]), int(10 * s), fill=(206, 52, 48))
    for wx in (215, 705):
        d.ellipse(B([wx - 78, 240, wx + 78, 396]), fill=INK)
        d.ellipse(B([wx - 44, 274, wx + 44, 362]), fill=(176, 184, 192))


def piggy(d, cx, cy, s=1.0, col=(246, 170, 180)):
    d.ellipse([cx - 200 * s, cy - 150 * s, cx + 200 * s, cy + 150 * s], fill=col)
    d.ellipse([cx + 150 * s, cy - 50 * s, cx + 250 * s, cy + 50 * s], fill=col)
    d.ellipse([cx + 205 * s, cy - 15 * s, cx + 220 * s, cy + 0 * s], fill=(180, 90, 100))
    d.polygon([(cx - 80 * s, cy - 130 * s), (cx - 30 * s, cy - 210 * s), (cx + 10 * s, cy - 140 * s)], fill=col)
    d.ellipse([cx + 90 * s, cy - 50 * s, cx + 112 * s, cy - 28 * s], fill=INK)
    for lx in (-120, 80):
        d.rounded_rectangle([cx + lx * s, cy + 110 * s, cx + (lx + 60) * s, cy + 200 * s], 14, fill=col)
    d.rounded_rectangle([cx - 60 * s, cy - 156 * s, cx + 60 * s, cy - 138 * s], 8, fill=(150, 80, 90))


def coin(d, cx, cy, r=46):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 190, 60), outline=(206, 140, 30), width=6)
    d.text((cx, cy), "원", font=J(r), fill=(160, 100, 16), anchor="mm")


def pill(d, cx, cy, t, size, fg, bg):
    f = J(size); w = f.getlength(t) + 80; h = size * 1.15 + 44
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(h / 2), fill=bg)
    d.text((cx, cy), t, font=f, fill=fg, anchor="mm")


ROWS = ["차량 가격", "취득세", "공채", "탁송료", "번호판, 등록"]


def s1():  # 0초: 가장 당황한 순간 + 질문
    im = grad((255, 244, 236), (250, 226, 214)); d = ImageDraw.Draw(im)
    text_c(d, 250, ["견적서 아래", "이 줄들, 뭐죠?"], J(118), INK)
    paper(d, 150, 520, 780, ROWS, marks=(1, 2, 3, 4), qmarks=True)
    person(d, 540, 1430, "shock", s=0.62)
    pill(d, 540, 1790, "차값만 모았는데...", 56, WH, OR)
    return im


def s2():
    im = grad((226, 240, 236), (206, 228, 222)); d = ImageDraw.Draw(im)
    text_c(d, 300, ["입사 2년 차,", "첫 차를 사기로 했다"], J(96), INK)
    piggy(d, 540, 900, 1.1)
    for k, (x, y) in enumerate(((330, 620), (540, 560), (750, 630))):
        coin(d, x, y, 50)
    person(d, 540, 1300, "happy", s=0.55)
    text_c(d, 1760, ["모은 돈 = 딱 차값만큼"], J(76), TEAL)
    return im


def s3():
    im = grad((255, 244, 236), (250, 226, 214)); d = ImageDraw.Draw(im)
    text_c(d, 260, ["계약하려는데", "견적서 아래에 줄이 더"], J(92), INK)
    paper(d, 150, 520, 780, ROWS, marks=(1, 2, 3, 4))
    text_c(d, 1430, ["취득세, 공채, 탁송료,", "번호판과 등록 비용까지"], J(74), RED)
    text_c(d, 1720, ["차값 말고도 돈이 붙어 있었다"], J(64), MUTED)
    return im


def s4():
    im = grad((232, 236, 248), (212, 218, 238)); d = ImageDraw.Draw(im)
    text_c(d, 300, ["게다가 보험료는", "견적서에 없었다"], J(100), INK)
    # 휴대폰 화면
    d.rounded_rectangle([300, 560, 780, 1340], 60, fill=INK)
    d.rounded_rectangle([324, 584, 756, 1316], 42, fill=(246, 247, 248))
    d.text((540, 680), "자동차보험", font=J(60), fill=TEAL, anchor="mm")
    for k in range(4):
        d.rounded_rectangle([370, 770 + k * 110, 710, 820 + k * 110], 14, fill=(222, 229, 226))
    d.text((540, 1230), "첫 가입", font=J(58), fill=RED, anchor="mm")
    text_c(d, 1520, ["첫 보험은 경력, 나이, 특약에", "따라 금액 차이가 컸다"], J(66), MUTED)
    return im


def s5():
    im = grad((40, 48, 70), (64, 74, 100)); d = ImageDraw.Draw(im)
    text_c(d, 300, ["다시 계산하니", "예산이 모자랐다"], J(104), WH)
    car(d, 540, 950, 0.95)
    person(d, 540, 1330, "worry", s=0.5)
    text_c(d, 1760, ["한 등급 낮춰야 하나...?"], J(76), (255, 210, 150))
    return im


def s6():  # 답 공개
    im = grad((226, 240, 236), (200, 226, 218)); d = ImageDraw.Draw(im)
    pill(d, 540, 250, "이렇게 하면 됐다", 60, WH, TEAL)
    text_c(d, 470, ["견적은 차값 말고", "'도로에 나가기까지", "드는 총액'으로 받기"], J(96), TD)
    d.rounded_rectangle([90, 900, 990, 1290], 36, fill=WH)
    text_c(d, 990, ["세금, 공채, 탁송, 등록 항목을", "견적서에서 하나씩 확인하고", "보험료는 따로 알아보기"], J(62), INK)
    d.rounded_rectangle([90, 1360, 990, 1700], 36, fill=(252, 233, 223))
    text_c(d, 1450, ["직접 인수하면 탁송료는 줄 수 있지만", "시간과 이동 부담은 내 몫"], J(56), OR)
    text_c(d, 1610, ["모든 항목이 줄어드는 건 아니에요"], J(50), MUTED)
    return im


def s7():
    im = grad((11, 94, 83), (7, 60, 54)); d = ImageDraw.Draw(im)
    text_c(d, 560, ["첫 차 예산은", "총액부터"], J(130), WH)
    car(d, 540, 1080, 0.8, col=(250, 250, 248))
    text_c(d, 1460, ["견적 받기 전에 한 번 더 계산하기"], J(62), (200, 232, 224))
    pill(d, 540, 1680, "cardealor.com", 76, TEAL, WH)
    return im


SCENES = [(s1, 1.8), (s2, 2.8), (s3, 2.9), (s4, 2.8), (s5, 2.8), (s6, 3.6), (s7, 3.2)]


def main():
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "19", "-pix_fmt", "yuv420p", os.path.join(OUT, "video.mp4")], stdin=subprocess.PIPE)
    total = 0
    for k, (fn, dur) in enumerate(SCENES):
        im = fn(); im.save(os.path.join(OUT, f"scene{k + 1}.png"))
        n = int(round(dur * FPS)); total += n
        dx = (1 if k % 2 == 0 else -1)
        for i in range(n):
            u = i / max(n - 1, 1)
            z = 1.02 + 0.04 * u if k != 0 else 1.02 + 0.04 * u  # 첫 장면도 0초부터 움직인다(페이드 없음)
            cw, ch = W / z, H / z
            x0 = (W - cw) / 2 + dx * 12 * (u - 0.5); y0 = (H - ch) / 2
            x0 = min(max(x0, 0), W - cw)
            fr = im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
            ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()
    open(os.path.join(OUT, "dur.txt"), "w").write(f"{total / FPS:.3f}")
    print("frames", total, "sec", total / FPS)


if __name__ == "__main__":
    main()
