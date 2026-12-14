import numpy as np, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile
from lines import L, SUB
W,H=1080,1920; FPS=30
JUA='/home/claude/mystery-toon-videos/cardealor_cop/tools/fonts/Jua.ttf'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(p,s): return ImageFont.truetype(p,s,index=0) if p.endswith('ttc') else ImageFont.truetype(p,s)
TEAL=(11,94,83); TD=(7,52,46); OR=(217,72,15); BG=(238,242,240); INK=(15,28,26); WH=(255,255,255); MU=(120,135,130); RED=(200,40,40)
SKIN=(240,200,170); HAIR=(40,32,28)
# 그림 영역: 1080x1300 (위쪽), 자막: 아래
AW,AH=1188,1430  # 확대 여유
def canvas(bg=BG):
    im=Image.new('RGB',(AW,AH),bg); return im,ImageDraw.Draw(im)
def person(d,x,y,s=1.0,shirt=TEAL,hair=HAIR,mood='plain',long=False):
    r=int(70*s)
    d.rounded_rectangle([x-int(110*s),y+int(85*s),x+int(110*s),y+int(400*s)],radius=int(90*s),fill=shirt)
    if long:
        d.ellipse([x-r-14*s,y-r-14*s,x+r+14*s,y+r*0.3],fill=hair); d.rounded_rectangle([x-r-16*s,y-20*s,x-r+26*s,y+r+70*s],radius=int(20*s),fill=hair); d.rounded_rectangle([x+r-26*s,y-20*s,x+r+16*s,y+r+70*s],radius=int(20*s),fill=hair)
    d.ellipse([x-r,y-r,x+r,y+r],fill=SKIN)
    d.chord([x-r,y-r-6,x+r,y+r*0.5],180,360,fill=hair)
    ey=y+int(10*s)
    if mood=='shock':
        for ex in (-25,25): d.ellipse([x+ex*s-11*s,ey-11*s,x+ex*s+11*s,ey+11*s],fill=WH,outline=INK,width=3); d.ellipse([x+ex*s-4*s,ey-4*s,x+ex*s+4*s,ey+4*s],fill=INK)
        d.ellipse([x-12*s,y+35*s,x+12*s,y+60*s],fill=(120,40,40))
    else:
        for ex in (-25,25): d.ellipse([x+ex*s-6*s,ey-6*s,x+ex*s+6*s,ey+6*s],fill=INK)
        if mood=='smile': d.arc([x-22*s,y+20*s,x+22*s,y+50*s],20,160,fill=INK,width=4)
        elif mood=='worry': d.arc([x-20*s,y+40*s,x+20*s,y+62*s],200,340,fill=INK,width=4)
        else: d.line([x-15*s,y+42*s,x+15*s,y+42*s],fill=INK,width=4)
def car(d,x,y,s=1.0,col=TEAL,label=None,f=None):
    d.rounded_rectangle([x-300*s,y-60*s,x+300*s,y+90*s],radius=int(50*s),fill=col)
    d.polygon([(x-180*s,y-60*s),(x-110*s,y-170*s),(x+130*s,y-170*s),(x+210*s,y-60*s)],fill=col)
    d.polygon([(x-150*s,y-70*s),(x-95*s,y-150*s),(x+5*s,y-150*s),(x+5*s,y-70*s)],fill=(200,225,235))
    d.polygon([(x+25*s,y-70*s),(x+25*s,y-150*s),(x+120*s,y-150*s),(x+180*s,y-70*s)],fill=(200,225,235))
    for wx in (-170,170):
        d.ellipse([x+wx*s-62*s,y+40*s,x+wx*s+62*s,y+164*s],fill=INK); d.ellipse([x+wx*s-28*s,y+74*s,x+wx*s+28*s,y+130*s],fill=(180,180,180))
    if label: d.text((x,y+15*s),label,font=f,fill=WH,anchor='mm')
def phone(d,x,y,w=420,h=780):
    d.rounded_rectangle([x-w//2,y-h//2,x+w//2,y+h//2],radius=60,fill=INK)
    d.rounded_rectangle([x-w//2+22,y-h//2+22,x+w//2-22,y+h//2-22],radius=44,fill=(30,40,48))
def paper(d,x,y,w,h,ang=0):
    d.rectangle([x-w//2+14,y-h//2+14,x+w//2+14,y+h//2+14],fill=(205,212,210)); d.rectangle([x-w//2,y-h//2,x+w//2,y+h//2],fill=WH,outline=(200,205,203),width=3)
def cal(d,x,y,month,circle=None,f1=None,f2=None,cross=False):
    d.rounded_rectangle([x-330,y-300,x+330,y+330],radius=30,fill=WH,outline=(200,205,203),width=4)
    d.rounded_rectangle([x-330,y-300,x+330,y-170],radius=30,fill=OR); d.rectangle([x-330,y-200,x+330,y-170],fill=OR)
    d.text((x,y-235),month,font=f1,fill=WH,anchor='mm')
    days=list(range(1,32)); start=2
    for k,dd in enumerate(days):
        c=(k+start)%7; r=(k+start)//7; cx=x-270+c*90; cy=y-115+r*88
        d.text((cx,cy),str(dd),font=f2,fill=INK if c else RED,anchor='mm')
        if circle and dd==circle: d.ellipse([cx-40,cy-40,cx+40,cy+40],outline=RED,width=8)
def sweat(d,x,y,s=1):
    d.polygon([(x,y),(x-14*s,y+30*s),(x+14*s,y+30*s)],fill=(120,190,230)); d.ellipse([x-14*s,y+18*s,x+14*s,y+46*s],fill=(120,190,230))
fJ=lambda s:F(JUA,s); fS=lambda s:F(SANS,s)

def scene(i):
    im,d=canvas()
    cx=AW//2
    if i==0:
        im,d=canvas((252,233,223))
        person(d,cx-60,650,1.35,mood='shock'); phone(d,cx+250,700,200,360)
        d.text((cx+250,700),'1월?',font=fJ(70),fill=WH,anchor='mm')
        sweat(d,cx-190,520,1.4); sweat(d,cx+70,500,1.1)
        for a in range(3): d.text((cx-360+a*45,470-a*25),'!',font=fJ(120),fill=RED,anchor='mm')
    elif i==1:
        im,d=canvas((223,239,235))
        phone(d,cx,730)
        d.text((cx,520),'영업 담당자',font=fS(52),fill=WH,anchor='mm'); d.text((cx,590),'수신 전화',font=fS(34),fill=(170,190,190),anchor='mm')
        for r in (70,110,150): d.arc([cx-r,880-r,cx+r,880+r],200,340,fill=OR,width=8)
        d.ellipse([cx-50,960,cx+50,1060],fill=(40,170,90)); d.text((cx,1010),'☎',font=fS(56),fill=WH,anchor='mm')
        d.text((cx-380,330),'12월',font=fJ(110),fill=TEAL,anchor='mm')
    elif i==2:
        im,d=canvas((223,239,235))
        person(d,cx-240,620,1.1,mood='worry'); phone(d,cx-120,720,120,220)
        d.rounded_rectangle([cx-40,260,cx+520,620],radius=50,fill=WH,outline=TEAL,width=6)
        d.polygon([(cx+20,600),(cx-60,700),(cx+120,610)],fill=WH)
        d.text((cx+240,370),'출고 예정',font=fS(54),fill=MU,anchor='mm'); d.text((cx+240,500),'1월',font=fJ(150),fill=OR,anchor='mm')
    elif i==3:
        person(d,cx-170,330,0.95,shirt=TEAL,mood='smile'); person(d,cx+130,350,0.9,shirt=OR,mood='smile',long=True)
        d.ellipse([cx+20,560,cx+110,650],fill=SKIN); d.rounded_rectangle([cx-10,630,cx+140,760],radius=50,fill=(250,230,150))
        car(d,cx,1150,1.15,col=(40,120,170),label='HYBRID',f=fJ(60))
    elif i==4:
        paper(d,cx,700,640,860)
        d.text((cx,360),'자동차 매매 계약서',font=fS(50),fill=INK,anchor='mm')
        for k in range(7): d.rounded_rectangle([cx-250,450+k*62,cx+(250 if k%3 else 120),474+k*62],radius=10,fill=(225,230,228))
        d.text((cx-250,960),'계약일  11월',font=fS(48),fill=TEAL,anchor='lm')
        d.line([(cx+40,1040),(cx+90,1000),(cx+130,1050),(cx+190,990),(cx+240,1030)],fill=(30,60,160),width=7)
        d.ellipse([cx-470,150,cx-290,330],fill=(40,170,90)); d.line([(cx-430,240),(cx-390,285),(cx-320,195)],fill=WH,width=16)
    elif i==5:
        cal(d,cx,730,'12월',circle=31,f1=fJ(80),f2=fS(44))
        d.rounded_rectangle([cx-330,1110,cx+330,1230],radius=60,fill=RED); d.text((cx,1170),'감면 기한',font=fJ(64),fill=WH,anchor='mm')
    elif i==6:
        for k,(t,col,x0) in enumerate((('계약일',MU,cx-250),('출고일',OR,cx+250))):
            d.rounded_rectangle([x0-200,420,x0+200,900],radius=40,fill=WH,outline=col,width=10)
            d.text((x0,560),t,font=fJ(84),fill=col,anchor='mm')
            d.text((x0,720),'11월' if k==0 else '1월',font=fJ(110),fill=INK,anchor='mm')
        d.line([(cx-420,430),(cx-80,890)],fill=RED,width=16); d.line([(cx-80,430),(cx-420,890)],fill=RED,width=16)
        d.text((cx+250,1000),'기준',font=fJ(90),fill=OR,anchor='mm')
        car(d,cx,1260,0.55,col=(40,120,170))
    elif i==7:
        paper(d,cx,700,700,900)
        d.rectangle([cx-350,250,cx+350,380],fill=INK); d.text((cx,315),'NEWS',font=fJ(80),fill=WH,anchor='mm')
        d.text((cx,520),'감면 연장?',font=fJ(110),fill=INK,anchor='mm')
        for k in range(6): d.rounded_rectangle([cx-290,640+k*70,cx+(290 if k%2 else 150),666+k*70],radius=10,fill=(225,230,228))
        for (x,y,s) in ((cx-430,300,140),(cx+430,450,120),(cx+400,1080,160)): d.text((x,y),'?',font=fJ(s),fill=OR,anchor='mm')
    elif i==8:
        im,d=canvas((252,233,223))
        person(d,cx-200,560,1.15,shirt=OR,mood='worry',long=True)
        d.rounded_rectangle([cx-60,220,cx+520,520],radius=50,fill=WH,outline=OR,width=6)
        d.polygon([(cx-10,450),(cx-120,560),(cx+60,500)],fill=WH)
        sw=[(40,120,170),(170,40,50),(240,240,240),(60,60,60)]
        for k,c in enumerate(sw): d.ellipse([cx-20+k*130,310,cx+90+k*130,420],fill=c,outline=(180,180,180),width=3)
        d.line([(cx-30,300),(cx+100,430)],fill=RED,width=12)
    elif i==9:
        car(d,cx,560,0.8,col=(120,125,128),label='연내 출고',f=fS(46))
        car(d,cx,1110,0.8,col=(40,120,170),label='원하던 차',f=fS(46))
        ov=Image.new('RGBA',(AW,AH),(0,0,0,0)); od=ImageDraw.Draw(ov); od.rectangle([cx-330,900,cx+330,1300],fill=(238,242,240,150)); im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
        d.text((cx+330,860),'1월',font=fJ(80),fill=RED,anchor='mm')
    elif i==10:
        im,d=canvas((223,239,235))
        paper(d,cx,640,640,760)
        d.text((cx,360),'계약 전에 물어볼 것',font=fS(50),fill=TEAL,anchor='mm')
        d.rounded_rectangle([cx-260,470,cx+260,620],radius=30,fill=(252,233,223))
        d.text((cx,545),'출고 예정일?',font=fJ(84),fill=OR,anchor='mm')
        d.text((cx,820),'세금 조건은?',font=fJ(72),fill=TEAL,anchor='mm')
    return im

voices=[]; SRr=None
for i in range(len(L)):
    sr,w=wavfile.read(f'l{i:02d}.wav'); SRr=sr; voices.append(w.astype(np.float32)/32768)
GAP=0.35; LEAD=0.12; TAIL=2.0
starts=[]; t=LEAD
for w in voices: starts.append(t); t+=len(w)/SRr+GAP
total=t-GAP+TAIL
ends=starts[1:]+[total]
print('total',round(total,2),[round(e-s,2) for s,e in zip(starts,ends)])
# 음성 트랙
vt=np.zeros(int(total*SRr)+10)
for s,w in zip(starts,voices): a=int(s*SRr); vt[a:a+len(w)]+=w*0.92
wavfile.write('voice.wav',SRr,(np.clip(vt,-1,1)*32000).astype(np.int16))
open('dur.txt','w').write(str(total))
# 자막
fsub=fS(58); fhook=fJ(96); furl=fJ(64)
def subtitle(fr,txt):
    d=ImageDraw.Draw(fr)
    d.rectangle([0,1430,W,H],fill=TD)
    lines=txt.split('\n')
    for k,ln in enumerate(lines):
        y=1600+(k-(len(lines)-1)/2)*90
        f=fsub
        while d.textlength(ln,font=f)>W-100: f=fS(f.size-2)
        d.text((W//2,y),ln,font=f,fill=WH,anchor='mm')
imgs=[scene(i) for i in range(len(L))]
for i,im in enumerate(imgs): im.save(f'sc{i:02d}.png')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','video.mp4'],stdin=subprocess.PIPE)
N=int(total*FPS)
for n in range(N):
    tt=n/FPS; i=max(k for k in range(len(L)) if starts[k]<=tt or k==0)
    s0=0 if i==0 else starts[i]; e0=ends[i]; u=(tt-s0)/max(e0-s0,.1)
    im=imgs[i]
    z=1.0+0.08*u if i%2==0 else 1.08-0.08*u
    cw,ch=AW/ z*0.909, AH/ z*0.909  # 1.0일 때 1080x1300
    pxs=(i%3-1)*30*u
    x0=(AW-cw)/2+pxs; y0=(AH-ch)/2
    crop=im.resize((W,1430),Image.BILINEAR,box=(x0,y0,x0+cw,y0+ch))
    fr=Image.new('RGB',(W,H),TD); fr.paste(crop,(0,0))
    subtitle(fr,SUB[i])
    d=ImageDraw.Draw(fr)
    if i==0:
        d.rectangle([0,0,W,250],fill=TD); d.text((W//2,140),'계약했는데 혜택이 없다고?',font=fhook,fill=WH,anchor='mm')
    if i==len(L)-1 and tt>ends[i]-TAIL-0.3:
        d.rounded_rectangle([190,1235,890,1365],radius=65,fill=OR); d.text((W//2,1300),'cardealor.com',font=furl,fill=WH,anchor='mm')
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
