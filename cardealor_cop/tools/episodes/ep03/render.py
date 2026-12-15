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


def bubble(d,x0,y0,x1,y1,tip,col=TEAL):
    d.rounded_rectangle([x0,y0,x1,y1],radius=50,fill=WH,outline=col,width=6)
    d.polygon(tip,fill=WH)
def chain(d,x0,y0,x1,y1,col=(110,115,120)):
    n=8
    for k in range(n):
        x=x0+(x1-x0)*k/n; y=y0+(y1-y0)*k/n
        d.ellipse([x-30,y-20,x+30,y+20],outline=col,width=10)
def scene(i):
    im,d=canvas(); cx=AW//2
    if i==0:
        im,d=canvas((252,233,223))
        person(d,cx-200,640,1.3,mood='shock')
        paper(d,cx+250,760,380,520)
        d.text((cx+250,580),'반납 정산서',font=fS(44),fill=INK,anchor='mm')
        for k in range(4): d.rounded_rectangle([cx+100,650+k*60,cx+(400 if k%2 else 330),672+k*60],radius=10,fill=(225,230,228))
        d.rounded_rectangle([cx+110,900,cx+390,980],radius=20,outline=RED,width=8); d.text((cx+250,940),'추가 정산',font=fJ(52),fill=RED,anchor='mm')
        sweat(d,cx-340,500,1.4); sweat(d,cx-60,480,1.1)
        for a in range(3): d.text((cx-420+a*45,440-a*25),'!',font=fJ(120),fill=RED,anchor='mm')
    elif i==1:
        im,d=canvas((223,239,235))
        person(d,cx-300,380,1.0,mood='smile')
        car(d,cx+120,1050,1.05,col=(40,120,170))
        d.rounded_rectangle([cx+80,250,cx+460,420],radius=40,fill=OR); d.text((cx+270,335),'첫 차',font=fJ(90),fill=WH,anchor='mm')
        d.text((cx+270,500),'리스 계약',font=fS(56),fill=TEAL,anchor='mm')
    elif i==2:
        paper(d,cx,700,660,900)
        d.text((cx,330),'자동차 리스 계약서',font=fS(50),fill=INK,anchor='mm')
        d.rounded_rectangle([cx-280,420,cx+280,540],radius=24,fill=(252,233,223)); d.text((cx,480),'매달 내는 돈',font=fJ(70),fill=OR,anchor='mm')
        d.ellipse([cx+300,380,cx+460,540],fill=(40,170,90)); d.line([(cx+335,460),(cx+370,500),(cx+430,420)],fill=WH,width=14)
        for k,t in enumerate(('계약 기간','약정 거리')):
            y=660+k*130; d.text((cx-260,y),t,font=fS(48),fill=(190,195,193),anchor='lm'); d.rounded_rectangle([cx+20,y-14,cx+260,y+14],radius=10,fill=(232,236,234))
        for k in range(3): d.rounded_rectangle([cx-260,960+k*60,cx+(260 if k%2 else 120),982+k*60],radius=10,fill=(225,230,228))
    elif i==3:
        im,d=canvas((223,239,235))
        d.line([(cx-380,1150),(cx-200,900),(cx+100,960),(cx+200,700),(cx+290,560)],fill=(150,160,158),width=40,joint='curve')
        for (x,y) in ((cx-420,1150),(cx-200,900),(cx+150,960),(cx+250,650)): d.ellipse([x-20,y-20,x+20,y+20],fill=(150,160,158))
        d.rounded_rectangle([cx-480,1150,cx-280,1300],radius=20,fill=TEAL); d.text((cx-380,1225),'집',font=fJ(70),fill=WH,anchor='mm')
        d.rectangle([cx+200,340,cx+380,560],fill=(80,90,100))
        for r in range(3):
            for c in range(2): d.rectangle([cx+225+c*80,365+r*60,cx+275+c*80,405+r*60],fill=(200,225,235))
        d.text((cx+290,290),'회사',font=fJ(70),fill=INK,anchor='mm')
        d.text((cx-180,520),'몇 배',font=fJ(130),fill=OR,anchor='mm')
    elif i==4:
        im,d=canvas((30,40,48))
        d.ellipse([cx-420,300,cx+420,1140],fill=(20,26,32),outline=(90,100,110),width=14)
        for a in range(0,181,15):
            import math as m
            ang=m.radians(200-a*220/180); r1,r2=360,(310 if a%45 else 290)
            d.line([(cx+r1*m.cos(ang),720-r1*m.sin(ang)),(cx+r2*m.cos(ang),720-r2*m.sin(ang))],fill=WH,width=8)
        d.line([(cx,720),(cx+250,480)],fill=OR,width=18); d.ellipse([cx-40,680,cx+40,760],fill=OR)
        d.rounded_rectangle([cx-230,880,cx+230,990],radius=16,fill=(10,14,18),outline=(90,100,110),width=4)
        d.text((cx+170,935),'km',font=fS(44),fill=WH,anchor='mm')
        for k in range(5): d.rectangle([cx-205+k*62,900,cx-155+k*62,970],fill=(60,70,80))
        for (x,y) in ((cx-430,420),(cx+430,540)): d.polygon([(x,y-90),(x-60,y),(x+60,y)],fill=RED); d.rectangle([x-22,y,x+22,y+90],fill=RED)
    elif i==5:
        person(d,cx-280,640,1.1,shirt=(70,90,140),mood='plain',long=True)
        bubble(d,cx-110,280,cx+430,640,[(cx-70,560),(cx-170,690),(cx+10,600)])
        d.text((cx+160,390),'약정 거리 초과',font=fJ(72),fill=INK,anchor='mm')
        d.text((cx+160,530),'반납 때 정산',font=fJ(80),fill=OR,anchor='mm')
    elif i==6:
        car(d,cx-60,560,0.95,col=(40,120,170))
        d.polygon([(cx,760),(cx-80,870),(cx+80,870)],fill=OR); d.rectangle([cx-30,690,cx+30,770],fill=OR)
        car(d,cx,1140,0.6,col=(240,180,60))
        d.text((cx+330,960),'작은 차로',font=fJ(70),fill=TEAL,anchor='mm')
    elif i==7:
        im,d=canvas((252,233,223))
        person(d,cx-280,640,1.1,shirt=(70,90,140),mood='plain',long=True)
        bubble(d,cx-110,280,cx+430,640,[(cx-70,560),(cx-170,690),(cx+10,600)],col=RED)
        d.text((cx+160,390),'기간 전 해지',font=fJ(76),fill=INK,anchor='mm')
        d.text((cx+160,530),'중도해지 수수료',font=fJ(64),fill=RED,anchor='mm')
    elif i==8:
        d.line([(cx-440,1150),(cx+440,1150)],fill=INK,width=8)
        for k,(h1,h2) in enumerate(((180,150),(460,380))):
            x=cx-250+k*500
            d.rectangle([x-170,1150-h1,x-20,1150],fill=TEAL); d.rectangle([x+20,1150-h2,x+170,1150],fill=RED)
            d.text((x,1230),'남은 기간 '+('짧게' if k==0 else '길게'),font=fS(46),fill=INK,anchor='mm')
        d.text((cx-200,360),'■ 남은 기간',font=fS(48),fill=TEAL,anchor='lm'); d.text((cx-200,440),'■ 수수료',font=fS(48),fill=RED,anchor='lm')
    elif i==9:
        im,d=canvas((40,46,52))
        paper(d,cx,700,700,760)
        d.text((cx,400),'자동차 등록 정보',font=fS(52),fill=INK,anchor='mm')
        d.text((cx-280,560),'소유자',font=fS(50),fill=MU,anchor='lm'); d.text((cx+260,560),'리스회사',font=fJ(76),fill=RED,anchor='rm')
        d.line([(cx-280,620),(cx+280,620)],fill=(220,224,222),width=4)
        d.text((cx-280,720),'나',font=fS(50),fill=MU,anchor='lm'); d.text((cx+260,720),'이용자',font=fJ(76),fill=TEAL,anchor='rm')
        for k in range(3): d.rounded_rectangle([cx-280,820+k*60,cx+(280 if k%2 else 140),842+k*60],radius=10,fill=(225,230,228))
    elif i==10:
        car(d,cx,800,1.0,col=(40,120,170))
        chain(d,cx-520,520,cx-160,760); chain(d,cx+520,520,cx+160,760)
        d.rounded_rectangle([cx-540,360,cx-260,480],radius=30,fill=TEAL); d.text((cx-400,420),'기간',font=fJ(76),fill=WH,anchor='mm')
        d.rounded_rectangle([cx+260,360,cx+540,480],radius=30,fill=OR); d.text((cx+400,420),'거리',font=fJ(76),fill=WH,anchor='mm')
    elif i==11:
        im,d=canvas((223,239,235))
        paper(d,cx,640,660,800)
        d.text((cx,330),'계약 전에 물어볼 것',font=fS(52),fill=TEAL,anchor='mm')
        d.text((cx,470),'월 금액',font=fS(54),fill=MU,anchor='mm'); d.line([(cx-130,470),(cx+130,470)],fill=RED,width=8)
        d.rounded_rectangle([cx-260,560,cx+260,700],radius=30,fill=(252,233,223)); d.text((cx,630),'몇 년?',font=fJ(96),fill=OR,anchor='mm')
        d.rounded_rectangle([cx-260,740,cx+260,880],radius=30,fill=(252,233,223)); d.text((cx,810),'몇 km?',font=fJ(96),fill=OR,anchor='mm')
    return im

voices=[]; SRr=None
for i in range(len(L)):
    sr,w=wavfile.read(f'l{i:02d}.wav'); SRr=sr; voices.append(w.astype(np.float32)/32768)
GAP=0.3; LEAD=0.12; TAIL=0.8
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
        d.rectangle([0,0,W,250],fill=TD); d.text((W//2,140),'반납하는데 돈을 더 내라고?',font=fhook,fill=WH,anchor='mm')
    if i==len(L)-1 and tt>ends[i]-TAIL-1.0:
        d.rounded_rectangle([190,1235,890,1365],radius=65,fill=OR); d.text((W//2,1300),'cardealor.com',font=furl,fill=WH,anchor='mm')
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
