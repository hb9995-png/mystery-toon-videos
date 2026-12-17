import sys, numpy as np, time
sys.path.insert(0,'/home/claude/vtools')
import tts2, prosody
from scipy.io import wavfile
from lines import L
SR=tts2.SR; out=[]
for i,(sc,sp,t,tone,sid) in enumerate(L):
    t0=time.time()
    w=tts2.synth(t,sid=sid,speed=1.22 if i==len(L)-1 else (1.0 if sp=='아버지' else 1.12),steps=10,seed=51+i)
    try: w=prosody.apply(w,t,tone)
    except Exception as e: print('prosody fail',e)
    w=w/np.abs(w).max()*0.9
    wavfile.write(f'l{i:02d}.wav',SR,(w*32000).astype(np.int16))
    print(i,round(len(w)/SR,2),round(time.time()-t0,1),flush=True)
