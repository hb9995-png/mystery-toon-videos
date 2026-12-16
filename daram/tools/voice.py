"""이야기형 내레이션 음성: python3 voice.py ep.json <wav폴더> <tts2.py·prosody.py 폴더> [목소리번호=1]
음성 모델은 /home/claude/voice_model (미스테리툰 GUIDE.md 방식). 컷마다 4.5초 이하로 맞춘다."""
import sys, json, os, wave
import numpy as np
sys.path.append(sys.argv[3]); import tts2, prosody
ep=json.load(open(sys.argv[1])); o=sys.argv[2]; os.makedirs(o,exist_ok=True); sid=int(sys.argv[4]) if len(sys.argv)>4 else 1
for i,c in enumerate(ep["cuts"]):
    tx=c.get("tts",c["sub"].replace("\n"," ")); sp=1.08; w=tts2.synth(tx,sid,speed=sp,seed=i+1)
    if len(w)/tts2.SR>4.45: sp*=len(w)/tts2.SR/4.4; w=tts2.synth(tx,sid,speed=sp,seed=i+1)
    w=prosody.apply(w,tx,c.get("tone","narr")); w=w/(np.abs(w).max()+1e-6)*.9
    with wave.open(f"{o}/{i:02d}.wav","w") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(tts2.SR); f.writeframes((w*32767).astype(np.int16).tobytes())
    print(i,round(len(w)/tts2.SR,2),round(sp,2),tx,flush=True)
