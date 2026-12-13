import sys, time, numpy as np
from scipy.io import wavfile
import importlib
sys.path.insert(0,'.')
import tts2, prosody
mod = importlib.import_module(sys.argv[1]); out = sys.argv[2]
import os; os.makedirs(out, exist_ok=True)
for i,(cut,sp,txt,tone) in enumerate(mod.LINES):
    sid,spd = mod.VOICE[sp]; t=time.time()
    w = tts2.synth(txt, sid, speed=spd, steps=10, seed=i+1)
    try: w = prosody.apply(w, txt, tone)
    except Exception as e: print('prosody fail', e)
    w = w/ (np.abs(w).max()+1e-6) * 0.9
    wavfile.write(f'{out}/{i:02d}.wav', tts2.SR, (w*32767).astype(np.int16))
    print(i, round(len(w)/tts2.SR,2), round(time.time()-t,1), flush=True)
