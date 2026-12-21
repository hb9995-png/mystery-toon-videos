"""꿀팁다람 릴스 렌더러: python3 reel.py episode.json out.mp4 [seed]
episode.json: {"slides":[{"tag":"..","title":"..\\n..","body":"..\\n..","bubble":"..", "hook":true|"end":true, "dur":3.6}]}"""
import json, math, os, sys, subprocess, tempfile, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
W,H,FPS=1080,1920,30
def font(bold,s):
    p="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc" if bold else "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    if not os.path.exists(p): p="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    return ImageFont.truetype(p,s,index=1)
CREAM=(255,246,229); BROWN=(92,58,33); ORANGE=(255,159,67); NAVY=(38,52,94)
def ease(t): return 1-(1-min(max(t,0),1))**3
def text_c(d,y,txt,f,fill,gap=14):
    for line in txt.split("\n"):
        w=d.textlength(line,font=f); d.text(((W-w)/2,y),line,font=f,fill=fill); y+=f.size+gap
    return y
def fit(d,txt,bold,size,maxw):
    while size>40:
        f=font(bold,size)
        if max(d.textlength(l,font=f) for l in txt.split("\n"))<=maxw: return f
        size-=4
    return font(bold,size)
def render(ep,outdir):
    char=Image.open(os.path.join(HERE,"..","assets","daram.png"))
    slides=ep["slides"]; n=0
    for si,s in enumerate(slides):
        N=int(s.get("dur",3.2 if s.get("hook") else 3.6)*FPS)
        for i in range(N):
            t=i/FPS; img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
            for yy in range(0,H,90):
                for xx in range((yy//90%2)*45,W,90): d.ellipse([xx-5,yy-5,xx+5,yy+5],fill=(250,232,200))
            hk=bool(s.get("hook"))
            if not hk:
                d.rounded_rectangle([60,110,W-60,200],45,fill=BROWN)
                bf=font(True,44); lab="꿀팁다람 | 중고딩 생활 꿀팁"
                d.text(((W-d.textlength(lab,font=bf))/2,128),lab,font=bf,fill=(255,236,200))
            for k in range(len(slides)):
                cx=W/2+(k-(len(slides)-1)/2)*40
                d.ellipse([cx-9,235,cx+9,253],fill=ORANGE if k<=si else (230,210,180))
            p=1.0 if hk else ease(t/0.35); tf=font(True,50); tw=d.textlength(s["tag"],font=tf); ty=300+(1-p)*40
            d.rounded_rectangle([(W-tw)/2-40,ty,(W+tw)/2+40,ty+90],45,fill=ORANGE); d.text(((W-tw)/2,ty+12),s["tag"],font=tf,fill="white")
            base=150 if hk else 112
            f=fit(d,s["title"],True,int(base*(0.85+0.15*p)),W-120)
            y=text_c(d,520 if hk else 450,s["title"],f,NAVY,18)
            p2=1.0 if hk else ease((t-0.35)/0.35)
            if p2>0 and s.get("body"):
                bfnt=fit(d,s["body"],False,60,W-260); lines=s["body"].split("\n")
                lh=bfnt.size+20; ch=len(lines)*lh+80; top=y+50+(1-p2)*30
                card=Image.new("RGBA",(W,H),(0,0,0,0)); cd=ImageDraw.Draw(card)
                cd.rounded_rectangle([90,top,W-90,top+ch],40,fill=(255,255,255,int(255*p2)),outline=(240,215,175,int(255*p2)),width=5)
                img.paste(card,(0,0),card); d=ImageDraw.Draw(img); yy=top+40
                for line in lines:
                    w=d.textlength(line,font=bfnt); d.text(((W-w)/2,yy),line,font=bfnt,fill=BROWN); yy+=lh
            big=s.get("hook") or s.get("end"); cs=640 if s.get("end") else 560
            c=char.resize((cs,int(cs*char.height/char.width)))
            c=c.rotate(4*math.sin(2*math.pi*t*0.8),resample=Image.BICUBIC,expand=True)
            cx=(W-c.width)//2 if big else W-c.width-30
            img.paste(c,(cx,H-c.height-90+int(14*math.sin(2*math.pi*t*1.6))),c)
            if not big and s.get("bubble"):
                d=ImageDraw.Draw(img); sb=font(True,46); txt=s["bubble"]; sw=d.textlength(txt,font=sb); bx,by=70,H-520
                d.rounded_rectangle([bx,by,bx+sw+60,by+90],45,fill="white",outline=BROWN,width=5)
                d.polygon([(bx+sw+40,by+60),(bx+sw+110,by+120),(bx+sw+20,by+85)],fill="white")
                d.text((bx+30,by+14),txt,font=sb,fill=BROWN)
            img.save(f"{outdir}/{n:05d}.png"); n+=1
    return n/FPS
# ---------- 글자 전용 (2026-12-20 사용자 요청: 그림 전부 금지) ----------
# episode.json 에 "type_only": true. slides[i] = {"tag","title","body","mark":형광 칠할 title 줄 번호,"hook"|"end","dur"}
TYPE_BG=[((24,30,66),(44,58,120)),((255,248,232),(255,232,196)),((232,242,255),(200,222,252)),((255,238,234),(255,212,204)),((18,74,62),(30,116,94)),((24,30,66),(44,58,120))]
def render_type(ep,outdir):
    slides=ep["slides"]; n=0
    for si,s in enumerate(slides):
        a,b=TYPE_BG[-1] if s.get("end") else TYPE_BG[4] if s.get("answer") else TYPE_BG[0] if s.get("hook") else TYPE_BG[1+(si-1)%3]
        dark=sum(a)<380; fg=(255,255,255) if dark else (28,32,60); sub=(226,234,255) if dark else (70,66,84)
        mk=(255,221,64); acc=(255,221,64) if dark else (226,74,40)
        g=np.linspace(0,1,H)[:,None,None]; arr=np.array(a)*(1-g)+np.array(b)*g
        bg=Image.fromarray(np.repeat(arr,W,1).round().astype(np.uint8),"RGB")
        d0=ImageDraw.Draw(bg); hk=bool(s.get("hook")); tl=s["title"].split("\n"); bl=s["body"].split("\n") if s.get("body") else []
        tf=fit(d0,s["title"],True,168 if hk else 132,W-150); bf=fit(d0,s["body"],False,70,W-190) if bl else None; gf=font(True,54)
        th=int(tf.size*1.38); bh=int(bf.size*1.55) if bl else 0; tagh=120 if s.get("tag") else 0
        y=(H-(tagh+th*len(tl)+(70+bh*len(bl) if bl else 0)))//2-60
        items=[]                                   # (종류, y, 글, 글꼴, 색, 등장 시각)
        if tagh: items.append(("tag",y,s["tag"],gf,acc,0.0)); y+=tagh
        for k,l in enumerate(tl): items.append(("mark" if s.get("mark")==k else "t",y,l,tf,fg,0.05+0.14*k)); y+=th
        y+=70
        for k,l in enumerate(bl): items.append(("b",y,l,bf,acc if l.startswith("제일 중요한") else sub,0.40+0.16*k)); y+=bh
        N=int(s.get("dur",2.5)*FPS)
        for i in range(N):
            t=i/FPS; lay=Image.new("RGBA",(W,H),fg+(0,)); 
            for kind,yy,l,f,col,t0 in items:
                p=1.0 if hk else ease((t-t0)/0.28)
                if p<=0: continue
                one=Image.new("RGBA",(W,H),col+(0,)); d=ImageDraw.Draw(one); w=d.textlength(l,font=f); x=(W-w)/2; dy=(1-p)*46; al=int(255*p)
                if kind=="mark":
                    q=ease((t-t0-0.12)/0.35) if not hk else 1.0; pad=24
                    if q>0: d.rectangle([x-pad,yy+dy+f.size*.16,x-pad+(w+2*pad)*q,yy+dy+f.size*1.34],fill=mk+(al,))
                    c=(28,32,60) if q>.5 else col
                else: c=col
                d.text((x,yy+dy),l,font=f,fill=c+(al,))
                lay=Image.alpha_composite(lay,one)
            z=1+0.045*i/max(1,N-1); cx,cy=W/2,H/2      # 천천히 확대
            lay=lay.transform((W,H),Image.AFFINE,(1/z,0,cx-cx/z,0,1/z,cy-cy/z),resample=Image.BICUBIC)
            img=bg.copy(); img.paste(lay,(0,0),lay); img.save(f"{outdir}/{n:05d}.png",compress_level=1); n+=1
    return n/FPS
NOTES={'C3':130.81,'D3':146.83,'E3':164.81,'F3':174.61,'G3':196.0,'A3':220.0,'B3':246.94,'C4':261.63,'D4':293.66,'E4':329.63,'F4':349.23,'G4':392.0,'A4':440.0,'B4':493.88,'C5':523.25,'D5':587.33,'E5':659.25,'F5':698.46,'G5':783.99}
PROGS=[[['C4','E4','G4','C3'],['G3','B3','D4','G3'],['A3','C4','E4','A3'],['F3','A3','C4','F3']],
       [['F3','A3','C4','F3'],['G3','B3','D4','G3'],['E3','G3','B3','E3'],['A3','C4','E4','A3']],
       [['C4','E4','G4','C3'],['A3','C4','E4','A3'],['F3','A3','C4','F3'],['G3','B3','D4','G3']]]
SCALE=['C5','D5','E5','G5','A4','G4','E5','C5','D5']
def music(path,dur,seed):
    rng=random.Random(seed); np.random.seed(seed%2**32)
    SR=44100; bpm=rng.choice([104,110,116,122]); beat=60/bpm; out=np.zeros(int(SR*(dur+0.5)))
    prog=rng.choice(PROGS); mel=[rng.choice(SCALE) for _ in range(16)]; cache={}
    def pluck(n,l,a):
        k=(n,l,a)
        if k in cache: return cache[k]
        fr=NOTES[n]; N=int(SR/fr); buf=np.random.uniform(-1,1,N); m=int(SR*l); y=np.zeros(m)
        for i in range(m): y[i]=buf[i%N]; buf[i%N]=0.996*0.5*(buf[i%N]+buf[(i+1)%N])
        cache[k]=y*a; return cache[k]
    def add(y,t):
        s=int(t*SR); e=min(len(out),s+len(y))
        if s<len(out): out[s:e]+=y[:e-s]
    t=0; bar=0
    while t<dur:
        ch=prog[bar%4]
        for b in range(4):
            tt=t+b*beat
            if b in (0,2): add(pluck(ch[3],beat*2,0.3),tt)
            for k,nn in enumerate(ch[:3]): add(pluck(nn,beat*1.2,0.12),tt+0.015*k+beat*0.5)
            for h in range(2):
                if (b*2+h)%3!=2: add(pluck(mel[(bar*8+b*2+h)%16],beat*0.9,0.16),tt+h*beat/2)
            kl=int(0.12*SR); kt=np.arange(kl)/SR
            if b in (0,2): add(np.sin(2*np.pi*(60+80*np.exp(-kt*30))*kt)*np.exp(-kt*25)*0.35,tt)
            sl=int(0.04*SR); add(np.random.randn(sl)*np.exp(-np.arange(sl)/400)*0.04,tt+beat/2)
        t+=4*beat; bar+=1
    out=out[:int(SR*dur)]; f=int(SR*1.5); out[-f:]*=np.linspace(1,0,f); out[:int(SR*.05)]*=np.linspace(0,1,int(SR*.05))
    out=out/np.max(np.abs(out))*0.8
    with wave.open(path,"w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
# ---------- 내레이션 이야기형 (2026-12-14~18 노출 실험) ----------
# episode.json 에 "cuts" 가 있으면 이야기형: python3 reel.py ep.json out.mp4 seed <wav폴더>
# cuts[i] = {"sub": 내레이션(자막), "tone":.., "scene": {"bg":night|day|tip, "me":표정, "laptop":화면, "clock":"23:00",
#            "cal":"D-7", "usb":true, "phone":[말풍선..], "daram":true, "say":"다람이 말",
#            bg 에 snack(매점)|class(교실)|lunch(급식실), item 에 cake|tray, rooms(채팅방 목록)+pick 추가, "friend":표정, "fsay"/"msay"/"think":말풍선, "item":bread|money|case, "at":me|mid|friend, "typing":"입력 중 글", "anim":true}}
# 컷의 "tts" = 자막과 다르게 읽을 글(숫자 등), "sub" 의 \\n = 자막 줄 나눔
PX,PY,PW,PH=0,230,1080,1350
RED=(214,48,49); INK=(40,36,48)
def wrap(d,s,f,maxw):
    out=[];cur=""
    for w in s.split(" "):
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out
def _ctext(d,cx,y,s,f,col):
    for ln in s.split("\n"):
        d.text((cx-d.textlength(ln,font=f)/2,y),ln,font=f,fill=col); y+=f.size+12
def draw_me(d,cx,cy,expr,friend=False):
    skin=(255,224,196); hair=(58,40,32); hood=(96,128,196)
    if friend: skin=(250,214,182); hair=(112,70,40); hood=(86,160,120)
    d.rounded_rectangle([cx-210,cy+120,cx+210,cy+520],120,fill=hood)            # 몸(후드티)
    d.polygon([(cx-70,cy+130),(cx+70,cy+130),(cx,cy+230)],fill=(240,240,245))   # 셔츠 깃
    d.ellipse([cx-160,cy-170,cx+160,cy+150],fill=skin)                          # 얼굴
    d.chord([cx-175,cy-195,cx+175,cy+(120 if not friend else 50)],180,360,fill=hair)                    # 머리
    if not friend: d.pieslice([cx-180,cy-160,cx-60,cy+120],90,270,fill=hair); d.pieslice([cx+60,cy-160,cx+180,cy+120],270,90,fill=hair)
    else:   # 친구: 짧은 머리 + 앞머리 삐침
        d.ellipse([cx-182,cy-40,cx-140,cy+30],fill=skin); d.ellipse([cx+140,cy-40,cx+182,cy+30],fill=skin)
        d.polygon([(cx-30,cy-185),(cx+20,cy-240),(cx+45,cy-185)],fill=hair)
        for k in range(4): d.polygon([(cx-150+k*75,cy-75),(cx-75+k*75,cy-75),(cx-120+k*75,cy-48)],fill=hair)
    d.ellipse([cx-120,cy+30,cx-70,cy+60],fill=(255,180,170)); d.ellipse([cx+70,cy+30,cx+120,cy+60],fill=(255,180,170))
    ex=[cx-60,cx+60]; ey=cy-10; K=(30,30,40)
    if expr in("shock",):
        for x in ex: d.ellipse([x-32,ey-38,x+32,ey+38],fill="white",outline=K,width=5); d.ellipse([x-9,ey-9,x+9,ey+9],fill=K)
        d.ellipse([cx-28,cy+60,cx+28,cy+120],fill=(120,40,50))
        for k in range(3): d.line([cx+190+k*10,cy-150+k*55,cx+240+k*14,cy-170+k*55],fill=K,width=8)
        d.ellipse([cx-190,cy-90,cx-160,cy-40],fill=(120,190,255))
    elif expr in("happy","relief"):
        for x in ex: d.arc([x-30,ey-25,x+30,ey+25],200,340,fill=K,width=8)
        d.chord([cx-50,cy+45,cx+50,cy+115],0,180,fill=(120,40,50))
        if expr=="relief": d.text((cx+180,cy-200),"휴~",font=font(True,70),fill=(255,255,255))
    elif expr=="smug":
        for x in ex: d.line([x-28,ey,x+28,ey],fill=K,width=8)
        d.arc([cx-45,cy+40,cx+45,cy+100],20,160,fill=K,width=7)
        for sx,sy in((cx+200,cy-140),(cx+240,cy-60)): d.polygon([(sx,sy-26),(sx+8,sy-8),(sx+26,sy),(sx+8,sy+8),(sx,sy+26),(sx-8,sy+8),(sx-26,sy),(sx-8,sy-8)],fill=(255,210,80))
    elif expr=="sleepy":
        for x in ex: d.arc([x-28,ey-10,x+28,ey+25],20,160,fill=K,width=7)
        d.ellipse([cx-15,cy+70,cx+15,cy+95],fill=(120,40,50)); d.text((cx+108,cy-285),"Zzz",font=font(True,66),fill=(220,230,255))
    elif expr in("worry","cry"):
        for x in ex: d.ellipse([x-14,ey-14,x+14,ey+14],fill=K)
        d.line([ex[0]-35,ey-30,ex[0]+25,ey-48],fill=K,width=7); d.line([ex[1]+35,ey-30,ex[1]-25,ey-48],fill=K,width=7)   # 걱정 눈썹(안쪽이 위)
        pts=[(cx-50+k*10,cy+90+(8 if k%2 else -8)) for k in range(11)]; d.line(pts,fill=K,width=6)
        if expr=="cry":
            for x in ex: d.rounded_rectangle([x-12,ey+10,x+12,ey+170],12,fill=(120,190,255))
        else: d.ellipse([cx+150,cy-110,cx+185,cy-55],fill=(120,190,255))
def draw_laptop(d,x0,y0,x1,y1,kind,desk):
    d.rounded_rectangle([x0,y0,x1,y1],22,fill=(60,60,72)); sx0,sy0,sx1,sy1=x0+18,y0+18,x1-18,y1-18
    d.polygon([(x0-40,desk),(x1+40,desk),(x1+10,y1),(x0-10,y1)],fill=(150,150,165))
    if kind in("desktop","empty","update"):
        d.rectangle([sx0,sy0,sx1,sy1],fill=(70,130,220))
    else: d.rectangle([sx0,sy0,sx1,sy1],fill="white")
    f=font(True,40); fs=font(False,30); cx=(sx0+sx1)/2
    if kind=="missing":
        d.ellipse([cx-60,sy0+40,cx+60,sy0+160],fill=RED); d.line([cx-28,sy0+72,cx+28,sy0+128],fill="white",width=12); d.line([cx+28,sy0+72,cx-28,sy0+128],fill="white",width=12)
        _ctext(d,cx,sy0+190,"파일을 찾을 수\n없습니다",f,INK)
    elif kind in("doc","half","blank"):
        d.text((sx0+30,sy0+25),"수행평가 보고서" if kind!="blank" else "",font=f,fill=INK)
        n={"doc":7,"half":3,"blank":0}[kind]
        for k in range(n): d.rounded_rectangle([sx0+30,sy0+95+k*32,sx1-30-(120 if k==n-1 else 0),sy0+111+k*32],8,fill=(200,205,215))
        if kind=="doc": d.text((sx1-130,sy1-50),"5쪽",font=fs,fill=(120,120,130))
        if kind=="half": d.rounded_rectangle([sx0+30,sy1-75,sx1-30,sy1-20],12,fill=(255,236,200)); _ctext(d,cx,sy1-70,"사흘 전 · 절반",fs,RED)
        if kind=="blank": d.rectangle([sx0+30,sy0+40,sx0+36,sy0+95],fill=INK); d.text((sx1-150,sy1-50),"0쪽",font=fs,fill=(120,120,130))
    elif kind in("desktop","empty"):
        for k in range(3):
            ix=sx0+40; iy=sy0+30+k*90; d.rounded_rectangle([ix,iy,ix+55,iy+60],8,fill=(255,214,102)); d.text((ix+70,iy+12),["사진","게임","다운로드"][k],font=fs,fill="white")
        ix=sx1-190; iy=sy0+60
        if kind=="desktop":
            d.rounded_rectangle([ix+40,iy,ix+110,iy+85],8,fill="white"); d.rectangle([ix+52,iy+20,ix+98,iy+26],fill=(160,170,190)); d.rectangle([ix+52,iy+38,ix+98,iy+44],fill=(160,170,190))
            _ctext(d,ix+75,iy+100,"새 문서",fs,"white")
        else:
            d.rounded_rectangle([ix+40,iy,ix+110,iy+85],8,outline="white",width=4); _ctext(d,ix+75,iy+10,"?",font(True,56),"white")
    elif kind=="notice":
        d.rectangle([sx0,sy0,sx1,sy0+70],fill=(70,130,220)); d.text((sx0+24,sy0+14),"학급 공지",font=f,fill="white")
        d.text((sx0+30,sy0+100),"[수학] 시험 범위 변경",font=font(True,36),fill=RED)
        d.text((sx0+30,sy0+160),"3단원 → 4단원까지",font=font(True,36),fill=INK)
        d.text((sx0+30,sy1-60),"7일 전 · 읽지 않음",font=fs,fill=(120,120,130))
    elif kind=="update":
        _ctext(d,cx,sy0+60,"업데이트 중...\n끄지 마세요",f,"white")
        d.rounded_rectangle([sx0+50,sy1-80,sx1-50,sy1-50],15,fill=(40,80,160)); d.rounded_rectangle([sx0+50,sy1-80,sx0+50+(sx1-sx0-100)*.37,sy1-50],15,fill="white")
def _bubble(d,cx,y,s,tail,think=False,size=52):
    f=font(True,size); ls=s.split("\n"); bw=max(d.textlength(l,font=f) for l in ls)+70; bh=len(ls)*(size+12)+46
    bx=min(max(cx-bw/2,24),PW-24-bw)
    if think:
        for q,rr in((.35,20),(.75,12)): x=cx+(tail-cx)*q; yy=y+bh+10+60*q; d.ellipse([x-rr,yy-rr,x+rr,yy+rr],fill="white",outline=INK,width=4)
    d.rounded_rectangle([bx,y,bx+bw,y+bh],60 if think else 36,fill="white",outline=INK,width=5)
    if not think: d.polygon([(tail-26,y+bh-5),(tail+26,y+bh-5),(tail+6,y+bh+50)],fill="white"); d.line([tail-26,y+bh-3,tail+6,y+bh+50,tail+26,y+bh-3],fill=INK,width=5)
    _ctext(d,bx+bw/2,y+18,s,f,INK)
def draw_bg(d,bg,desk):
    if bg=="snack":     # 매점
        d.rectangle([0,0,PW,PH],fill=(255,226,170)); d.rectangle([0,0,PW,120],fill=(226,88,62))
        for k in range(0,12): 
            if k%2: d.rectangle([k*90,120,k*90+90,170],fill="white")
            else: d.rectangle([k*90,120,k*90+90,170],fill=(226,88,62))
        _ctext(d,PW/2,18,"매 점",font(True,74),"white")
        cols=[(255,190,80),(120,190,230),(240,130,140),(150,200,120),(200,160,220)]
        for row in range(3):
            y=400+row*210; d.rectangle([0,y,PW,y+18],fill=(176,124,84))
            for k in range(11): h=80+(k*37+row*53)%60; d.rounded_rectangle([18+k*98,y-h,86+k*98,y],10,fill=cols[(k*3+row)%5]); d.rectangle([28+k*98,y-h+24,76+k*98,y-h+40],fill="white")
    elif bg=="class":   # 교실
        d.rectangle([0,0,PW,PH],fill=(250,240,214)); d.rounded_rectangle([90,70,PW-90,420],14,fill=(52,98,80),outline=(160,112,72),width=18)
        d.rectangle([160,395,260,408],fill="white"); d.rectangle([290,395,350,408],fill=(255,220,120))
    elif bg=="lunch":   # 급식실
        d.rectangle([0,0,PW,PH],fill=(222,240,232)); d.rectangle([0,560,PW,PH],fill=(202,224,214)); d.rounded_rectangle([60,60,360,180],16,fill="white",outline=(120,170,150),width=8); _ctext(d,210,82,"급식실",font(True,60),(60,120,100))
        for k in range(3): d.rounded_rectangle([430+k*215,90,610+k*215,400],14,fill=(170,215,250),outline="white",width=12)
        for k in range(4): d.ellipse([20+k*290,600,190+k*290,650],fill=(150,180,168))
    else: return False
    return True
def draw_item(d,k,x,y):
    if k=="bread": d.rounded_rectangle([x-95,y-60,x+95,y+60],50,fill=(224,158,84),outline=(150,92,44),width=6); [d.line([x-40+q*40,y-34,x-60+q*40,y+10],fill=(150,92,44),width=7) for q in range(3)]
    elif k=="money": d.rounded_rectangle([x-120,y-58,x+120,y+58],12,fill=(255,206,120),outline=(176,112,40),width=6); _ctext(d,x,y-36,"5천 원",font(True,56),(120,70,20))
    elif k=="cake":
        d.rounded_rectangle([x-130,y-70,x+130,y+65],22,fill=(255,236,214),outline=(170,100,70),width=6); d.rounded_rectangle([x-130,y-70,x+130,y-25],22,fill=(255,140,160))
        for q in(-70,0,70): d.rectangle([x+q-7,y-125,x+q+7,y-70],fill=(120,180,240)); d.ellipse([x+q-13,y-165,x+q+13,y-125],fill=(255,190,50))
    elif k=="tray":
        d.rounded_rectangle([x-170,y-50,x+170,y+60],24,fill=(205,212,222),outline=(140,150,165),width=6); d.ellipse([x-145,y-35,x-25,y+45],fill="white"); d.ellipse([x+5,y-35,x+75,y+5],fill=(230,110,80)); d.ellipse([x+85,y-35,x+155,y+5],fill=(120,180,90)); d.rounded_rectangle([x+10,y+15,x+150,y+45],12,fill=(240,200,110))
    elif k=="case":
        d.rounded_rectangle([x-150,y-65,x+150,y+65],36,fill=(255,130,160),outline=(170,50,90),width=6); d.line([x-120,y-20,x+120,y-20],fill="white",width=8); _ctext(d,x+6,y-6,"NEW",font(True,50),"white")
        for sx,sy in((x-175,y-95),(x+180,y-80)): d.polygon([(sx,sy-30),(sx+9,sy-9),(sx+30,sy),(sx+9,sy+9),(sx,sy+30),(sx-9,sy+9),(sx-30,sy),(sx-9,sy-9)],fill=(255,190,40))
def draw_scene(sc,char,t):
    img=Image.new("RGB",(PW,PH)); d=ImageDraw.Draw(img); bg=sc.get("bg","day"); desk=1020
    if bg=="tip":
        for y in range(PH): d.line([0,y,PW,y],fill=(255,int(236-30*y/PH),int(200-60*y/PH)))
    elif not draw_bg(d,bg,desk):
        wall=(48,58,104) if bg=="night" else (255,236,200)
        d.rectangle([0,0,PW,PH],fill=wall)
        d.rounded_rectangle([70,80,400,380],20,fill=(22,28,60) if bg=="night" else (150,205,255),outline=(240,240,240),width=14)
        d.line([235,80,235,380],fill=(240,240,240),width=10)
        if bg=="night":
            d.ellipse([110,120,190,200],fill=(255,240,170)); d.ellipse([135,110,205,185],fill=(22,28,60))
            for sx,sy in((300,140),(330,260),(150,300)): d.ellipse([sx-5,sy-5,sx+5,sy+5],fill="white")
        else: d.ellipse([280,120,370,210],fill=(255,210,80))
    me=sc.get("me"); side=any(k in sc for k in("laptop","phone","usb","daram","paper","rooms"))
    fr=sc.get("friend"); bob=int(7*math.sin(2*math.pi*t*.7)) if sc.get("anim") else 0
    if fr: draw_me(d,800,640-bob,fr,True); side=True
    if me: draw_me(d,(260 if fr else 300) if side else PW//2,(640 if fr else 600)+bob,me)
    if bg!="tip": d.rectangle([0,desk,PW,PH],fill=(170,118,78)); d.rectangle([0,desk,PW,desk+24],fill=(196,140,96))
    if sc.get("item"): draw_item(d,sc["item"],{"me":330,"mid":530,"friend":800}[sc.get("at","friend")],985 if sc.get("at")!="mid" else 960+bob)
    if sc.get("think"): _bubble(d,*((330,sc.get("ty",110)) if side else (PW/2+170,90)),sc["think"],(300 if side else PW/2+60),True)
    if sc.get("fsay"): _bubble(d,790,sc.get("ty",215),sc["fsay"],800)
    if sc.get("msay"): _bubble(d,290,sc.get("ty",215),sc["msay"],280)
    if sc.get("laptop"): draw_laptop(d,520,640,1040,desk-40,sc["laptop"],desk)
    if sc.get("clock"):
        d.rounded_rectangle([700,90,1010,230],24,fill=(30,30,36)); _ctext(d,855,100,sc["clock"],font(True,96),(255,80,80))
    if sc.get("cal"):
        d.rectangle([760,80,1000,320],fill="white"); d.rectangle([760,80,1000,140],fill=RED); _ctext(d,880,160,sc["cal"],font(True,100),INK)
    if sc.get("usb"):
        d.rounded_rectangle([600,560,960,760],40,fill=(80,170,120)); d.rectangle([960,610,1050,710],fill=(200,200,210)); d.rectangle([985,635,1010,655],fill=(120,120,130)); d.rectangle([985,665,1010,685],fill=(120,120,130))
        _ctext(d,780,620,"USB",font(True,80),"white")
        for sx,sy in((620,500),(1000,520)): d.polygon([(sx,sy-30),(sx+9,sy-9),(sx+30,sy),(sx+9,sy+9),(sx,sy+30),(sx-9,sy+9),(sx-30,sy),(sx-9,sy-9)],fill=(255,230,120))
    if sc.get("paper"):
        d.polygon([(540,430),(1040,400),(1060,1000),(560,1030)],fill="white"); fp=font(True,44); fq=font(False,32)
        d.text((600,450),"수학 · 2학기 기말",font=fp,fill=INK)
        for k in range(4):
            y=560+k*105; d.text((600,y),f"{k+11}.",font=fq,fill=INK); d.rounded_rectangle([660,y+8,1000-(60 if k%2 else 0),y+26],8,fill=(200,205,215))
            if sc["paper"]=="new" and k in(1,2): d.rounded_rectangle([880,y-10,1030,y+40],14,fill=RED); d.text((893,y-6),"4단원",font=font(True,32),fill="white")
        if sc["paper"]=="new":
            for sx,sy in((930,300),(1010,300)): _ctext(d,sx,sy,"?",font(True,90),RED)
    if sc.get("phone"):
        d.rounded_rectangle([560,250,1020,1240],50,fill=(30,30,36)); d.rounded_rectangle([585,300,995,1190],30,fill=(186,206,224))
        d.text((610,320),sc.get("room","3반 단톡방"),font=font(True,38),fill=INK); y=440
        for m in sc["phone"]:
            if m.startswith("("): _ctext(d,790,y+10,m.strip("()"),font(False,32),(90,90,100)); y+=70; continue
            if m.startswith("<"):
                m=m[1:]; fm=font(True,38); w=d.textlength(m,font=fm); d.rounded_rectangle([610,y,610+w+40,y+70],30,fill="white"); d.text((630,y+12),m,font=fm,fill=INK); y+=95; continue
            fm=font(True,38); w=d.textlength(m,font=fm); d.rounded_rectangle([970-w-40,y,970,y+70],30,fill=(255,235,51)); d.text((970-w-20,y+12),m,font=fm,fill=INK); y+=95
    if sc.get("rooms"):         # 채팅방 목록: ["이름|마지막 말", ..], "pick" = 손가락이 누른 줄 번호
        d.rounded_rectangle([540,250,1040,1240],50,fill=(30,30,36)); d.rounded_rectangle([565,300,1015,1190],30,fill="white"); d.text((595,325),"채팅",font=font(True,50),fill=INK)
        for k,rm in enumerate(sc["rooms"]):
            nm,ms=rm.split("|"); y=420+k*190
            if sc.get("pick")==k: d.rectangle([565,y-15,1015,y+155],fill=(255,226,150))
            d.ellipse([590,y+10,700,y+120],fill=[(120,190,150),(150,160,230),(240,180,120)][k%3]); _ctext(d,645,y+28,nm[0],font(True,56),"white")
            d.text((722,y+14),nm,font=font(True,44),fill=INK); d.text((722,y+76),ms,font=font(False,32),fill=(120,120,130))
        if sc.get("pick") is not None:
            y=420+sc["pick"]*190+70; q=30+14*math.sin(2*math.pi*t*1.5)
            for rr in(q+26,q): d.ellipse([930-rr,y-rr,930+rr,y+rr],outline=RED,width=8)
    if sc.get("typing"):        # 입력창에 썼다 지웠다
        s0=sc["typing"]; pr=(t%2.0)/2.0; n=int(len(s0)*(min(1,pr/.5) if pr<.6 else max(0,(1-pr)/.4))); n=len(s0) if t<.02 else n
        d.rounded_rectangle([605,1090,975,1170],30,fill="white"); fm=font(False,32); d.text((625,1110),s0[:n]+("|" if int(t*4)%2 else ""),font=fm,fill=INK)
    if sc.get("daram"):
        cs=520 if me else 620; c=char.resize((cs,int(cs*char.height/char.width)))
        c=c.rotate(4*math.sin(2*math.pi*t*0.8),resample=Image.BICUBIC,expand=True)
        x=PW-c.width-20 if me else (PW-c.width)//2; y=PH-c.height-40+int(12*math.sin(2*math.pi*t*1.6))
        img.paste(c,(x,y),c)
        if sc.get("say"):
            fs=fit(d,sc["say"],True,66 if not me else 58,(PW-120) if not me else 470)
            lines=sc["say"].split("\n"); bw=max(d.textlength(l,font=fs) for l in lines)+80; bh=len(lines)*(fs.size+12)+60
            bx=(PW-bw)/2 if not me else PW-bw-40; by=120 if not me else 160
            d.rounded_rectangle([bx,by,bx+bw,by+bh],40,fill="white",outline=BROWN,width=6)
            d.polygon([(bx+bw/2-30,by+bh-3),(bx+bw/2+30,by+bh-3),(bx+bw/2+10,by+bh+60)],fill="white")
            _ctext(d,bx+bw/2,by+30,sc["say"],fs,BROWN)
    return img
def story(ep,vdir,out,seed):
    SR=44100; char=Image.open(os.path.join(HERE,"..","assets","daram.png")); voice=[]; durs=[]
    for i,c in enumerate(ep["cuts"]):
        p=f"{vdir}/{i:02d}.wav" if vdir else ""
        if p and os.path.exists(p):
            w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32767; sr=w.getframerate()
            if sr!=SR: a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a)
        else: a=np.zeros(int(SR*c.get("dur",3.8)))
        dd=min(5.0,max(3.0,len(a)/SR+0.45)); durs.append(dd); voice.append(a)
    total=sum(durs); tmp=tempfile.mkdtemp(); fr=os.path.join(tmp,"f"); os.makedirs(fr); n=0
    for i,c in enumerate(ep["cuts"]):
        N=int(round(durs[i]*FPS)); z0,z1=(1.0,1.08) if i%2==0 else (1.08,1.0); dx=(-1)**i*30
        for k in range(N):
            t=k/FPS; u=k/max(1,N-1); z=z0+(z1-z0)*u
            panel=draw_scene(c["scene"],char,t) if (c["scene"].get("daram") or c["scene"].get("anim") or k==0) else panel0
            if k==0: panel0=panel
            cw,ch=PW/z,PH/z; ox=min(max((PW-cw)/2+dx*(u-.5),0),PW-cw); oy=(PH-ch)/2
            view=panel.crop((int(ox),int(oy),int(ox+cw),int(oy+ch))).resize((PW,PH),Image.BILINEAR)
            img=Image.new("RGB",(W,H),CREAM); img.paste(view,(PX,PY)); d=ImageDraw.Draw(img)
            if i==0:
                hf=fit(d,ep["hook"],True,120,W-80); d.text(((W-d.textlength(ep["hook"],font=hf))/2,(PY-hf.size)/2-14),ep["hook"],font=hf,fill=RED)
            else:
                tf=font(False,40); tg="#"+ep.get("tag",""); d.text((W-50-d.textlength(tg,font=tf),90),tg,font=tf,fill=(150,120,90))
            sf=font(True,58); lines=c["sub"].split("\n") if "\n" in c["sub"] else wrap(d,c["sub"],sf,990)[:2]; y=PY+PH+50+(0 if len(lines)==2 else 45)
            for ln in lines: d.text(((W-d.textlength(ln,font=sf))/2,y),ln,font=sf,fill=INK); y+=86
            img.save(f"{fr}/{n:05d}.png"); n+=1
    total=n/FPS; v=np.zeros(int(SR*(total+.2))); t=0
    for a,dd in zip(voice,durs):
        s=int((t+.1)*SR); L=min(len(a),len(v)-s,int((dd-.12)*SR)); v[s:s+L]+=a[:L]; t+=dd
    mw=os.path.join(tmp,"m.wav"); music(mw,total,seed)
    m=wave.open(mw); bg=np.frombuffer(m.readframes(m.getnframes()),np.int16).astype(np.float64)/32767
    bg=np.pad(bg,(0,max(0,len(v)-len(bg))))[:len(v)]
    env=np.convolve((np.abs(v)>.02).astype(float),np.ones(int(SR*.4))/(SR*.4),"same"); env=np.clip(env*3,0,1)
    mix=v*0.95+bg*(0.30-0.20*env); mix=mix/max(1e-6,np.abs(mix).max())*0.92
    aw=os.path.join(tmp,"a.wav")
    with wave.open(aw,"w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{fr}/%05d.png","-i",aw,"-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-ar","44100","-shortest","-movflags","+faststart",out],check=True)
    return total
if __name__=="__main__":
    ep=json.load(open(sys.argv[1])); out=sys.argv[2]; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
    if "cuts" in ep:
        print("ok",out,round(story(ep,sys.argv[4] if len(sys.argv)>4 else None,out,seed),1)); sys.exit(0)
    tmp=tempfile.mkdtemp(); fr=os.path.join(tmp,"f"); os.makedirs(fr)
    dur=(render_type if ep.get("type_only") else render)(ep,fr); wav=os.path.join(tmp,"m.wav"); music(wav,dur,seed)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",f"{fr}/%05d.png","-i",wav,"-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",out],check=True)
    print("ok",out,round(dur,1))
