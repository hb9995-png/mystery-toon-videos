# -*- coding: utf-8 -*-
# 합성 음성의 높낮이 조절 (TD-PSOLA). 길이는 유지하고 음높이만 바꾼다
import numpy as np
from scipy.signal import medfilt, butter, sosfiltfilt

SR = 44100
# 감정: 억양 폭 배율, 기본 음높이 배율, 끝 내림 폭, 첫머리 올림, 떨림
TONES = dict(
    narr=(1.3, 1.00, .12, .07, 0),       # 이야기하듯 오르내림
    tense=(1.15, .97, .15, .04, 0),      # 낮게 깔리는 긴장
    plain=(1.25, 1.02, .10, .08, 0),     # 평범한 대화
    bright=(1.25, 1.07, .07, .11, 0),    # 밝고 친절한 말투
    soft=(1.2, 1.02, .09, .06, 0),       # 다정한 말투
    relief=(1.3, 1.05, .12, .1, 0),      # 안도
    scared=(1.35, 1.1, .04, .1, .014),   # 놀람, 떨림
    cold=(1.05, .95, .14, .02, 0),       # 서늘하고 낮게
    sweet=(1.25, 1.0, .13, .1, 0),       # 다정한 척 소름 끼치게
    whisper=(1.1, .98, .09, .03, .01),
)


def f0_track(x):
    hop = 441; win = 1764; n = max(1, (len(x) - win) // hop)
    lo, hi = SR // 420, SR // 70; f = np.zeros(n)
    sos = butter(2, 900, 'low', fs=SR, output='sos'); y = sosfiltfilt(sos, x)
    gate = .03 * np.abs(x).max()
    for i in range(n):
        fr = y[i * hop:i * hop + win]; fr = fr - fr.mean()
        if np.sqrt((fr ** 2).mean()) < gate * .5: continue
        ac = np.fft.irfft(np.abs(np.fft.rfft(fr, 2 * win)) ** 2)[:hi + 1]
        if ac[0] <= 0: continue
        ac = ac / ac[0]; k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > .42: f[i] = SR / k
    v = f > 0
    if v.sum() < 3: return f, hop
    m = np.median(f[v]); f[(f > m * 1.9) | (f < m * .5)] = 0     # 옥타브 오류 제거
    return medfilt(f, 5), hop


def marks(x, f, hop):
    t = 0; o = []; n = len(x)
    while t < n - 1:
        i = min(int(t / hop), len(f) - 1); F = f[i]
        if F > 0:
            p = SR / F; a, b = int(t), min(int(t + p), n - 1)
            if b > a: t2 = a + int(np.argmax(np.abs(x[a:b])))
            else: t2 = a
            t2 = max(t2, int(t + 1) if o and t2 <= o[-1][0] else t2)
            o.append((t2, p, True)); t = t2 + p * .92
        else:
            o.append((int(t), 220.0, False)); t += 220
    return o


def contour(n, text, tone, pauses):
    """문장 전체의 높낮이 곡선 (반음 단위가 아닌 배율)"""
    rng, base, fall, lift, _ = TONES[tone]
    u = np.linspace(0, 1, n); c = np.ones(n) * base
    # 쉼표로 나뉜 구마다 첫머리 올림, 뒤로 갈수록 내림
    edges = [0] + [p for p in pauses] + [n]
    for j in range(len(edges) - 1):
        a, b = edges[j], edges[j + 1]
        if b <= a + 2: continue
        v = np.linspace(0, 1, b - a); last = j == len(edges) - 2
        c[a:b] *= 1 + lift * np.exp(-((v - .14) / .16) ** 2) - (lift * .6 + .03) * v
        if not last:
            c[a:b] *= 1 + .07 * np.clip((v - .78) / .22, 0, 1)      # 쉼표 앞은 살짝 올려 이어 간다
    e = text.strip()[-1]
    if e == '?':
        wh = any(k in text for k in ('누구', '뭐', '어디', '왜', '몇', '무슨'))
        amt = .12 if wh else .24
        c *= 1 + amt * np.clip((u - .72) / .28, 0, 1) ** 1.4
    elif e in '.!':
        c *= 1 - fall * np.clip((u - .66) / .34, 0, 1) ** 1.2
    return c


def apply(x, text, tone='narr'):
    rng, base, fall, lift, trem = TONES[tone]
    x = x.astype(np.float64); f, hop = f0_track(x)
    v = f > 0
    if v.sum() < 8: return x
    m = np.exp(np.mean(np.log(f[v])))
    # 쉼 위치 찾기
    e = np.array([np.abs(x[i * hop:i * hop + hop]).mean() for i in range(len(f))])
    quiet = e < .04 * e.max(); pauses = []; run = 0
    for i, q in enumerate(quiet):
        run = run + 1 if q else 0
        if run == 6 and 8 < i < len(f) - 8: pauses.append(i)
    if ',' in text and not pauses:
        pauses = [int(len(f) * text.index(',') / len(text))]
    C = contour(len(f), text, tone, pauses)
    t = np.arange(len(f)) * hop / SR
    target = np.where(v, m * (np.maximum(f, 1) / m) ** rng * C * (1 + trem * np.sin(2 * np.pi * 6.2 * t)), 0)
    target = np.where(v, np.clip(target, m * .55, m * 1.9), 0)
    # 음성 구간 안에서 곡선을 매끄럽게
    tr = target.copy(); idx = np.where(v)[0]
    tr[idx] = np.convolve(np.pad(target[idx], 2, mode='edge'), np.ones(5) / 5, 'valid')
    A = marks(x, f, hop); pos = np.array([a[0] for a in A])
    out = np.zeros(len(x) + 4000); wt = np.zeros(len(x) + 4000); s = 0.0
    while s < len(x) - 2:
        i = min(int(s / hop), len(tr) - 1); k = int(np.argmin(np.abs(pos - s))); a, p, voiced = A[k]
        if voiced and tr[i] > 0:
            L = int(p); w = np.hanning(2 * L + 1); seg = x[max(a - L, 0):a + L + 1]
            if len(seg) < 2 * L + 1: seg = np.pad(seg, (0, 2 * L + 1 - len(seg)))
            c = int(s) + 2000 - L; out[c:c + 2 * L + 1] += seg * w; wt[c:c + 2 * L + 1] += w; s += SR / tr[i]
        else:
            L = 220; w = np.hanning(2 * L + 1); seg = x[int(s) - L:int(s) + L + 1] if s > L else np.zeros(2 * L + 1)
            if len(seg) < 2 * L + 1: seg = np.pad(seg, (0, 2 * L + 1 - len(seg)))
            c = int(s) + 2000 - L; out[c:c + 2 * L + 1] += seg * w; wt[c:c + 2 * L + 1] += w; s += L
    y = out / np.maximum(wt, .35); y = y[2000:2000 + len(x)]
    return y / (np.abs(y).max() + 1e-6)


def stats(x):
    f, _ = f0_track(x); v = f[f > 0]
    if len(v) < 5: return 0, 0
    st = 12 * np.log2(v / np.median(v))
    return float(np.std(st)), float(np.percentile(st, 95) - np.percentile(st, 5))
