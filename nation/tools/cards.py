import json, sys, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"; FR="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
if not os.path.exists(FR): FR="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
f=lambda p,s: ImageFont.truetype(p,s,index=1)
NAVY=(18,38,74); GOLD=(244,185,66); IVORY=(250,247,240); RED=(226,74,60); GRAY=(110,118,135); GREEN=(46,160,110)
BRAND="나랏돈사용설명서"
def wrap_center(d,y,txt,font,fill,gap=16):
    for line in txt.split("\n"):
        w=d.textlength(line,font=font); d.text(((W-w)/2,y),line,font=font,fill=fill); y+=font.size+gap
    return y
def left(d,x,y,txt,font,fill,gap=14):
    for line in txt.split("\n"): d.text((x,y),line,font=font,fill=fill); y+=font.size+gap
    return y
def footer(d,i,n,dark):
    c=(200,205,215) if dark else GRAY
    d.text((70,H-95),BRAND,font=f(FB,34),fill=GOLD if dark else NAVY)
    t=f"{i}/{n}"; ft=f(FB,34); d.text((W-70-d.textlength(t,font=ft),H-95),t,font=ft,fill=c)
def cover(s,i,n):
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,18],fill=GOLD)
    tag=s["tag"]; tf=f(FB,44); tw=d.textlength(tag,font=tf)
    d.rounded_rectangle([(W-tw)/2-36,200,(W+tw)/2+36,290],45,fill=GOLD); d.text(((W-tw)/2,212),tag,font=tf,fill=NAVY)
    y=wrap_center(d,370,s["title"],f(FB,104),"white",22)
    d.line([(W/2-80,y+40),(W/2+80,y+40)],fill=GOLD,width=8)
    wrap_center(d,y+90,s["sub"],f(FR,56),(220,226,238),16)
    d.text(((W-d.textlength("밀어서 확인 →",font=f(FB,40)))/2,H-230),"밀어서 확인 →",font=f(FB,40),fill=GOLD)
    footer(d,i,n,True); return im
def warn(s,i,n):
    im=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,18],fill=NAVY)
    d.text((70,50),s["num"],font=f(FB,130),fill=GOLD)
    d.rounded_rectangle([70,300,W-70,560],36,fill="white",outline=RED,width=6)
    pf=f(FB,38); pw=d.textlength("이런 말 조심",font=pf)
    d.rounded_rectangle([110,272,110+pw+60,334],31,fill=RED); d.text((140,276),"이런 말 조심",font=pf,fill="white")
    qn=s["quote"].count("\n")+1; wrap_center(d,430-(qn*90-16)//2-12,s["quote"],f(FB,74),RED,16)
    d.text((70,620),"사실은",font=f(FB,46),fill=NAVY)
    d.line([(70,690),(W-70,690)],fill=(225,220,205),width=4)
    y=left(d,70,725,s["fact"],f(FR,54),NAVY,18)
    if s.get("note"):
        d.rounded_rectangle([70,H-300,W-70,H-150],28,fill=(236,232,220))
        left(d,105,H-275,s["note"],f(FR,38),GRAY,12)
    footer(d,i,n,False); return im
def todo(s,i,n):
    im=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(im); d.rectangle([0,0,W,18],fill=NAVY)
    wrap_center(d,110,s["title"],f(FB,82),NAVY,16)
    y=330
    for k,(h,b) in enumerate(s["items"]):
        d.rounded_rectangle([70,y,W-70,y+230],30,fill="white",outline=(225,220,205),width=4)
        d.ellipse([105,y+40,185,y+120],fill=GREEN); d.text((131,y+46),str(k+1),font=f(FB,52),fill="white")
        d.text((215,y+40),h,font=f(FB,54),fill=NAVY)
        left(d,215,y+115,b,f(FR,40),GRAY,10); y+=265
    footer(d,i,n,False); return im
def cta(s,i,n):
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im); d.rectangle([0,0,W,18],fill=GOLD)
    y=wrap_center(d,260,s["title"],f(FB,90),"white",20)
    y=wrap_center(d,y+50,s["sub"],f(FR,52),(220,226,238),14)
    bt=s["button"]; bf=f(FB,52); bw=d.textlength(bt,font=bf)
    d.rounded_rectangle([(W-bw)/2-60,y+80,(W+bw)/2+60,y+200],60,fill=GOLD); d.text(((W-bw)/2,y+108),bt,font=bf,fill=NAVY)
    wrap_center(d,y+290,s["foot"],f(FR,40),(170,180,200),12)
    footer(d,i,n,True); return im
def info(s,i,n):
    im=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(im); d.rectangle([0,0,W,18],fill=NAVY)
    d.text((70,50),s["num"],font=f(FB,130),fill=GOLD)
    y=left(d,70,240,s["title"],f(FB,76),NAVY,14)
    d.line([(70,y+20),(W-70,y+20)],fill=(225,220,205),width=4)
    y=left(d,70,y+60,s["body"],f(FR,52),NAVY,20)
    if s.get("note"):
        d.rounded_rectangle([70,H-300,W-70,H-150],28,fill=(236,232,220))
        left(d,105,H-275,s["note"],f(FR,38),GRAY,12)
    footer(d,i,n,False); return im
def todo4(s,i,n):
    im=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(im); d.rectangle([0,0,W,18],fill=NAVY)
    y=wrap_center(d,90,s["title"],f(FB,76),NAVY,14)
    items=s["items"]; k=len(items); top=max(y+40,300); avail=H-150-top; hh=avail//k-20
    for j,(h,b) in enumerate(items):
        yy=top+j*(hh+20)
        d.rounded_rectangle([70,yy,W-70,yy+hh],30,fill="white",outline=(225,220,205),width=4)
        d.ellipse([105,yy+30,175,yy+100],fill=GREEN); d.text((128,yy+33),str(j+1),font=f(FB,46),fill="white")
        d.text((205,yy+30),h,font=f(FB,50),fill=NAVY)
        left(d,205,yy+98,b,f(FR,38),GRAY,8)
    footer(d,i,n,False); return im
def hook(s,i,n):
    # 12/1 규칙: 첫 화면은 질문 한 줄만. 로고·계정명·EP·쪽번호 없음.
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
    lines=s["title"].split("\n"); hf=f(FB,s.get("size",120)); gap=30
    th=len(lines)*hf.size+(len(lines)-1)*gap; y=(H-th)//2-60
    for k,line in enumerate(lines):
        w=d.textlength(line,font=hf); d.text(((W-w)/2,y),line,font=hf,fill=GOLD if k==len(lines)-1 else "white"); y+=hf.size+gap
    if s.get("sub"): wrap_center(d,y+50,s["sub"],f(FR,54),(220,226,238),14)
    return im
def _prop(d,kind,txt,dark):
    # 12/14 내레이션 이야기용 소품 그림(도형으로 단순하게)
    cx,top=W//2,330
    if kind in("shop","closed"):
        d.rectangle([200,top+120,880,top+640],fill=(236,228,210)); d.rectangle([200,top+120,880,top+150],fill=(120,90,60))
        for k in range(8):
            d.rectangle([200+k*85,top+150,200+(k+1)*85,top+250],fill=RED if k%2==0 else (250,250,250))
        d.rectangle([260,top+300,560,top+640],fill=(150,190,215)); d.rectangle([620,top+330,820,top+640],fill=(120,90,60))
        sf=f(FB,64); sw=d.textlength(txt,font=sf); d.rounded_rectangle([cx-sw/2-30,top+20,cx+sw/2+30,top+110],20,fill=NAVY); d.text((cx-sw/2,top+26),txt,font=sf,fill=GOLD)
        if kind=="closed":
            d.line([(200,top+640),(880,top+120)],fill=(90,90,90),width=10)
            d.rectangle([290,top+360,530,top+520],fill="white",outline=GRAY,width=4)
            t2=f(FB,70); d.text((410-d.textlength("임대",font=t2)/2,top+395),"임대",font=t2,fill=RED)
    elif kind=="paper":
        d.polygon([(250,top),(830,top),(830,top+680),(250,top+680)],fill="white"); d.rectangle([250,top,830,top+680],outline=(200,200,200),width=4)
        hf=f(FB,54); d.text((cx-d.textlength(txt,font=hf)/2,top+50),txt,font=hf,fill=NAVY)
        for k in range(7): d.rectangle([310,top+170+k*60,770-(k%3)*80,top+190+k*60],fill=(220,220,225))
        d.ellipse([600,top+500,770,top+660],outline=RED,width=10)
    elif kind in("phone","bank"):
        d.rounded_rectangle([330,top-20,750,top+700],50,fill=(30,30,36)); d.rounded_rectangle([355,top+40,725,top+640],24,fill=(245,245,250))
        bf=f(FB,44); lines=txt.split("\n"); y=top+120
        if kind=="bank":
            d.rectangle([355,top+40,725,top+120],fill=NAVY); d.text((385,top+60),"은행 알림",font=f(FB,38),fill="white"); y=top+200
            for ln in lines: d.text((cx-d.textlength(ln,font=bf)/2,y),ln,font=bf,fill=RED); y+=70
        else:
            for ln in lines:
                w=d.textlength(ln,font=bf); d.rounded_rectangle([385,y-14,385+w+40,y+62],26,fill=(255,224,80)); d.text((405,y),ln,font=bf,fill=(30,30,36)); y+=110
    elif kind=="book":
        d.rounded_rectangle([280,top+60,800,top+640],24,fill=(242,196,60)); d.rectangle([280,top+60,330,top+640],fill=(200,150,30))
        hf=f(FB,60); d.text((565-d.textlength(txt,font=hf)/2,top+300),txt,font=hf,fill=NAVY)
    elif kind=="answer":
        top=200
        d.ellipse([cx-210,top,cx+210,top+420],fill=GOLD); d.polygon([(cx-210,top+210),(cx+210,top+210),(cx,top+120)],fill=GOLD)
        d.rectangle([cx-200,top+210,cx+200,top+430],fill=NAVY if dark else IVORY); d.line([(cx,top+200),(cx,top+520)],fill=(90,70,40),width=14)
        d.arc([cx-60,top+470,cx,top+560],0,180,fill=(90,70,40),width=14)
def scene(s,i,n):
    # 장면 카드: 위 라벨(때·곳) + 소품 그림 + 아래 큰 한 줄. 글자 카드 목록·표 없음
    dark=s.get("dark",False); bg=(14,22,40) if dark else IVORY
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    if s.get("label"):
        lf=f(FB,46); lw=d.textlength(s["label"],font=lf)
        d.rounded_rectangle([70,110,70+lw+60,186],38,fill=GOLD if dark else NAVY); d.text((100,118),s["label"],font=lf,fill=NAVY if dark else "white")
    _prop(d,s.get("prop",""),s.get("ptxt",""),dark)
    if s.get("big"):
        bf=f(FB,s.get("size",70)); y=1120 if s.get("prop") else 520
        if s.get("prop")=="answer": y=880
        wrap_center(d,y,s["big"],bf,(GOLD if dark else NAVY),18)
    if s.get("button"):
        bt=s["button"]; btf=f(FB,44); bw=d.textlength(bt,font=btf)
        d.rounded_rectangle([(W-bw)/2-40,1130,(W+bw)/2+40,1220],45,fill=GOLD); d.text(((W-bw)/2,1145),bt,font=btf,fill=NAVY)
    return im
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from toon import toon as _toon
# 12/16: 인물 그림 장면(1080x1920). 그림은 toon.py, 영상 합성은 story_reel.py
toon=lambda s,i,n: _toon(s).resize((1080,1920),Image.LANCZOS)
R=dict(toon=toon,hook=hook,cover=cover,warn=warn,todo=todo,cta=cta,info=info,list=todo4,scene=scene)
data=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
n=len(data)
for i,s in enumerate(data,1): R[s["type"]](s,i,n).convert("RGB").save(f"{out}/{i:02d}.jpg",quality=92)
print("done",n)
