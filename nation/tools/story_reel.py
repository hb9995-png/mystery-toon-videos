"""내레이션 이야기 릴스: python3 story_reel.py <ep.json> <카드폴더> <음성도구폴더(tts2.py, prosody.py)> <out.mp4> [목소리번호=6]
ep.json 장면마다 say(읽을 글) tone(prosody 감정) sub(자막 2줄 이하) shake(선택). 첫 장면 title 은 0초부터 보이는 질문."""
import sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import resample_poly
ep=json.load(open(sys.argv[1])); cards,vt,out=sys.argv[2:5]; sid=int(sys.argv[5]) if len(sys.argv)>5 else 6
sys.path.insert(0,vt); import tts2, prosody
SR=tts2.SR; FPS=30; W,H=1080,1920; GAP=.34
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; font=lambda s: ImageFont.truetype(FB,s,index=1)
V=[]
for s in ep:
    w=tts2.synth(s["say"],sid,s.get("speed",1.0),12,seed=3); k=np.where(np.abs(w)>.02*np.abs(w).max())[0]; w=w[max(k[0]-800,0):k[-1]+2500]
    y=prosody.apply(w,s["say"],s["tone"]); V.append(y/np.sqrt((y**2).mean())*.13)
nf=[int(np.ceil((len(v)/SR+(.38 if i==len(V)-1 else GAP))*FPS)) for i,v in enumerate(V)]
T=sum(nf)/FPS; n=int(T*SR); voice=np.zeros(n+SR); t0=0
for v,k in zip(V,nf): a=int((t0+.04)*SR); voice[a:a+len(v)]+=v; t0+=k/FPS
voice=voice[:n]; ans=T-nf[-1]/FPS
# 잔잔한 피아노풍 오리지널 음악: 앞은 단조, 답 장면은 장조
mus=np.zeros(n+6*SR); hz=lambda m:440*2**((m-69)/12)
def pl(m,t,a,d=2.2):
    x=np.arange(int(d*SR))/SR; w=sum(np.sin(2*np.pi*hz(m)*h*x)*g*np.exp(-x*(1.6+h*.9)) for h,g in((1,1),(2,.45),(3,.18),(4,.08)))*np.minimum(1,x/.006); i=int(t*SR); mus[i:i+len(w)]+=w*a
beat=60/84; rng=np.random.default_rng(len(ep)*7+sum(map(ord,ep[0]["title"]))%97)
mi=[(57,60,64),(53,57,60),(50,57,62),(52,56,59)]; ma=[(53,57,60),(55,59,62),(48,55,64),(48,55,64)]
t=0;b=0
while t<T:
    ch=(ma if t>=ans-.2 else mi)[b%4]; pl(ch[0]-12,t,.5,3)
    for q,j in enumerate((0,1,2,1,2,1,2,1)): pl(ch[j]+12,t+q*beat/2,.22)
    if b%2: pl(ch[int(rng.integers(3))]+24,t+beat*1.5,.14)
    t+=4*beat; b+=1
mus=mus[:n]; mus/=np.abs(mus).max()
env=np.convolve(np.abs(voice),np.ones(4410)/4410,'same'); duck=1-.45*np.clip(env/.04,0,1)
mix=voice*1.0+mus*.13*duck; fo=int(.4*SR); mix[-fo:]*=np.linspace(1,0,fo)**.5; mix=np.tanh(mix*1.5); mix*=.89/np.abs(mix).max()
from scipy.io import wavfile; wavfile.write(out+".wav",SR,(np.stack([mix,mix],1)*32767).astype(np.int16))
def overlay(s,first):
    o=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    if first:
        y=230
        for k,ln in enumerate(s["title"].split("\n")): d.text((W/2,y),ln,font=font(132),fill=(244,185,66) if k else "white",anchor="ma",stroke_width=8,stroke_fill=(14,18,36)); y+=168
    elif s.get("sub"):
        L=s["sub"].split("\n"); assert len(L)<=2; sz=62
        while max(d.textlength(l,font=font(sz)) for l in L)>900: sz-=2
        lh=sz*1.3; ww=max(d.textlength(l,font=font(sz)) for l in L); y=1440-lh*len(L)/2
        d.rounded_rectangle([W/2-ww/2-36,y-18,W/2+ww/2+36,y+lh*len(L)+22],28,fill=(12,14,26,225))
        for l in L: d.text((W/2,y),l,font=font(sz),fill="white",anchor="ma"); y+=lh
    return o
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",out+".wav","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart","-t",f"{T:.3f}",out],stdin=subprocess.PIPE)
for i,(s,k) in enumerate(zip(ep,nf)):
    im=Image.open(f"{cards}/{i+1:02d}.jpg").convert("RGB"); ov=overlay(s,i==0); last=i==len(ep)-1
    for f in range(k):
        u=f/max(k-1,1); z=1.01+.085*(u if i%2==0 else 1-u)
        if last: z=1.0+.02*u
        if i and f<5: z+=.05*(1-f/5)
        cx=W/2; cy=H*.47
        if s.get("shake"): cx+=5*np.sin(f*1.9)*np.exp(-f/22); cy+=3*np.cos(f*2.3)*np.exp(-f/22)
        w2,h2=W/z/2,H/z/2; cx=min(max(cx,w2),W-w2); cy=min(max(cy,h2),H-h2)
        g=im.resize((W,H),Image.BICUBIC,box=(cx-w2,cy-h2,cx+w2,cy+h2)); g.paste(ov,(0,0),ov); ff.stdin.write(g.tobytes())
ff.stdin.close(); ff.wait(); print("길이",round(T,2),"답 공개",round(ans,2),"끝 전",round(T-ans,2)); print([round(k/FPS,2) for k in nf])
