"""내레이션 wav 만들기: python3 voice_build.py episodes/epNN.json <tts폴더(tts2.py,prosody.py)> <출력폴더> [목소리번호] [속도]
컷마다 sub 문장(숫자 등은 say 로 읽는 글 따로)을 1인칭 화자 목소리로 읽는다(tone: prosody 감정)."""
import sys, os, json, time, numpy as np
from scipy.io import wavfile
ep = json.load(open(sys.argv[1], encoding='utf-8')); sys.path.insert(0, sys.argv[2]); out = sys.argv[3]
sid = int(sys.argv[4]) if len(sys.argv) > 4 else 1; spd = float(sys.argv[5]) if len(sys.argv) > 5 else 1.1
import tts2, prosody
os.makedirs(out, exist_ok=True)
for i, c in enumerate(ep['cuts']):
    t = time.time(); say = (c.get('say') or c['sub']).replace('\n', ' '); w = tts2.synth(say, sid, speed=spd, steps=10, seed=i + 1)
    try: w = prosody.apply(w, say, c.get('tone', 'narr'))
    except Exception as e: print('prosody fail', e)
    w = w / (np.abs(w).max() + 1e-6) * 0.9
    wavfile.write(f'{out}/{i:02d}.wav', tts2.SR, (w * 32767).astype(np.int16))
    print(i, round(len(w) / tts2.SR, 2), round(time.time() - t, 1), flush=True)
