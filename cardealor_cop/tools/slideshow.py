"""카드뉴스(1080x1350) → 릴스(1080x1920) 변환
사용: python3 tools/slideshow.py <카드폴더> <out.mp4> [시드]

- 카드 폴더에는 01.jpg, 02.jpg ... 가 있어야 한다(cards.py 출력).
- 카드 위아래 여백은 카드 배경색으로 채워 화면이 끊기지 않게 한다.
- 길이: 첫 장 1.8초, 중간 2.6초, 마지막 3.2초 (2026-12-01 짧은 훅 규칙).
- 음악은 bgm.py 가 시드마다 새로 만든다.
"""
import glob
import os
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SW, SH = 1080, 1920


def main():
    src, out = sys.argv[1], sys.argv[2]
    seed = sys.argv[3] if len(sys.argv) > 3 else "7"
    imgs = sorted(glob.glob(f"{src}/*.jpg"))
    if not imgs:
        raise SystemExit("카드 이미지가 없습니다: " + src)
    tmp = tempfile.mkdtemp(prefix="cardealor_")
    frames = os.path.join(tmp, "f")
    os.makedirs(frames)
    for i, p in enumerate(imgs):
        im = Image.open(p).convert("RGB")
        paper = im.getpixel((6, im.height // 2))  # 위쪽 띠(브랜드 컬러) 대신 카드 바탕색
        canvas = Image.new("RGB", (SW, SH), paper)
        im = im.resize((SW, int(im.height * SW / im.width)), Image.LANCZOS)
        canvas.paste(im, (0, (SH - im.height) // 2))
        canvas.save(f"{frames}/{i:02d}.png")
    n = len(imgs)
    if n == 1:
        durs = [3.0]
    else:
        durs = [1.8] + [2.6] * (n - 2) + [3.2]
    total = round(sum(durs), 2)
    wav = os.path.join(tmp, "bgm.wav")
    subprocess.run([sys.executable, os.path.join(HERE, "bgm.py"), wav, str(total + 1), str(seed)], check=True)
    lines = "".join(f"file '{frames}/{i:02d}.png'\nduration {d}\n" for i, d in enumerate(durs))
    lines += f"file '{frames}/{n - 1:02d}.png'\n"
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write(lines)
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
        "-i", wav, "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "20", "-c:a", "aac", "-b:a", "160k",
        "-af", f"afade=t=out:st={max(total - 1.5, 0)}:d=1.5", "-t", str(total),
        "-movflags", "+faststart", out,
    ], check=True)
    print(out, total)


if __name__ == "__main__":
    main()
