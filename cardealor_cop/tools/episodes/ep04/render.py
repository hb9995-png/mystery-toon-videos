# EP04 렌더: 배경 + 움직이는 조각(스프라이트) 방식. 실행: 작업 폴더에서 python3 render.py (l00.wav.. 필요)
import numpy as np, subprocess, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile
from lines import L, SUB
W,H=1080,1920; FPS=30; AH=1300; S=2
JUA='/home/claude/mystery-toon-videos/cardealor_cop/tools/fonts/Jua.ttf'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def fJ(s): return ImageFont.truetype(JUA,int(s))
def fS(s): return ImageFont.truetype(SANS,int(s),index=1)
TEAL=(11,94,83); TD=(7,40,38); OR=(217,72,15); INK=(22,30,34); WH=(255,255,255); RED=(214,48,42)
SKIN=(244,205,176); HAIR=(58,38,32); CAR=(232,236,240); CARL=(196,204,212); GL=(86,120,138)
class D:
    """2배로 그려서 줄이는 도화지"""
    def __init__(s,w,h,bg=None):
        s.w,s.h=w,h; s.im=Image.new('RGBA',(w*S,h*S),(bg+(255,)) if bg else (0,0,0,0)); s.d=ImageDraw.Draw(s.im)
    def _b(s,b): return [v*S for v in b]
    def _p(s,p): return [(x*S,y*S) for x,y in p]
    def rr(s,b,r,fill=None,outline=None,width=0): s.d.rounded_rectangle(s._b(b),int(r*S),fill=fill,outline=outline,width=int(width*S))
    def el(s,b,fill=None,outline=None,width=0): s.d.ellipse(s._b(b),fill=fill,outline=outline,width=int(width*S))
    def po(s,p,fill): s.d.polygon(s._p(p),fill=fill)
    def li(s,p,fill,width): s.d.line(s._p(p),fill=fill,width=int(width*S),joint='curve')
    def arc(s,b,a,c,fill,width): s.d.arc(s._b(b),a,c,fill=fill,width=int(width*S))
    def ch(s,b,a,c,fill): s.d.chord(s._b(b),a,c,fill=fill)
    def pie(s,b,a,c,fill): s.d.pieslice(s._b(b),a,c,fill=fill)
    def tx(s,x,y,t,f,fill,anchor='mm'): s.d.text((x*S,y*S),t,font=f(0) if False else f,fill=fill,anchor=anchor)
    def out(s): return s.im.resize((s.w,s.h),Image.LANCZOS)
J=lambda s:fJ(s*S); N_=lambda s:fS(s*S)
def grad(top,bot,h=AH):
    a=np.linspace(0,1,h)[:,None,None]; g=(np.array(top)*(1-a)+np.array(bot)*a); return Image.fromarray(np.broadcast_to(g,(h,W,3)).astype('uint8').copy()).convert('RGBA')

def woman(mood='plain',top=(226,120,92),s=1.0,arm=None):
    c=D(520,760); x,y=260,220
    c.el([x-118,y-130,x+118,y+110],HAIR); c.rr([x-118,y-20,x+118,y+170],50,HAIR)
    c.rr([x-28,y+70,x+28,y+170],20,(228,184,154))
    c.rr([x-150,y+150,x+150,y+700],110,top)
    c.po([(x-46,y+150),(x+46,y+150),(x,y+205)],SKIN)
    c.el([x-92,y-92,x+92,y+104],SKIN)
    c.ch([x-100,y-122,x+100,y+46],188,352,HAIR); c.po([(x-96,y-40),(x+30,y-90),(x-60,y+10)],HAIR)
    for e in (-38,38):
        if mood=='shock':
            c.el([x+e-19,y-12,x+e+19,y+30],WH,INK,3); c.el([x+e-7,y+2,x+e+7,y+16],INK); c.arc([x+e-22,y-46,x+e+22,y-16],190,350,INK,5)
        elif mood=='happy': c.arc([x+e-16,y-4,x+e+16,y+24],190,350,INK,6)
        else: c.el([x+e-9,y+2,x+e+9,y+22],INK); c.li([(x+e-18,y-22+(e<0)*6),(x+e+18,y-22+(e>0)*6)] if mood!='worry' else [(x+e-18,y-(16 if e<0 else 28)),(x+e+18,y-(28 if e<0 else 16))],INK,5)
        c.el([x+e*1.5-14,y+34,x+e*1.5+14,y+52],(246,172,150))
    if mood=='shock': c.el([x-17,y+48,x+17,y+86],(130,42,42))
    elif mood=='happy': c.ch([x-28,y+30,x+28,y+78],0,180,(170,60,56))
    elif mood=='worry': c.arc([x-20,y+56,x+20,y+84],200,340,INK,5)
    else: c.li([(x-16,y+64),(x+16,y+64)],INK,5)
    if arm=='point':
        c.li([(x+120,y+250),(x+215,y+200)],top,62); c.el([x+195,y+165,x+250,y+222],SKIN); c.li([(x+230,y+185),(x+258,y+165)],SKIN,17)
    im=c.out(); return im.resize((int(520*s),int(760*s)),Image.LANCZOS)
def man(s=1.0):
    c=D(520,760); x,y=260,220
    c.rr([x-34,y+70,x+34,y+170],20,(222,176,146)); c.rr([x-165,y+150,x+165,y+700],100,(52,72,108))
    c.po([(x-50,y+150),(x+50,y+150),(x,y+250)],WH); c.po([(x-12,y+165),(x+12,y+165),(x+18,y+245),(x,y+270),(x-18,y+245)],TEAL)
    c.el([x-94,y-96,x+94,y+104],(238,196,166)); c.ch([x-100,y-118,x+100,y+36],184,356,(34,30,32))
    for e in (-38,38): c.el([x+e-9,y+2,x+e+9,y+22],INK); c.li([(x+e-18,y-22),(x+e+18,y-22)],INK,6)
    c.el([x-16,y+50,x+16,y+74],(130,42,42))
    c.arc([x-108,y-112,x+108,y+80],180,360,(70,76,84),10); c.rr([x-118,y-20,x-84,y+40],14,(70,76,84)); c.li([(x-100,y+36),(x-60,y+72)],(70,76,84),7)
    return c.out().resize((int(520*s),int(760*s)),Image.LANCZOS)
def car(col=CAR,dark=False,chip=False,ribbon=False,s=1.0):
    c=D(900,430); sh=tuple(int(v*.86) for v in col)
    g=(40,58,74) if dark else GL
    c.el([60,370,840,420],(0,0,0,60))
    c.po([(215,170),(310,52),(620,52),(760,175)],col); c.rr([40,160,870,330],62,col); c.rr([40,255,870,330],40,sh)
    c.po([(250,168),(325,76),(462,76),(462,168)],g); c.po([(482,168),(482,76),(610,76),(714,168)],g)
    c.li([(472,70),(472,310)],sh,5); c.li([(236,175),(250,310)],sh,5); c.li([(724,175),(700,310)],sh,5)
    c.rr([400,196,446,208],6,(130,140,150)); c.rr([640,196,686,208],6,(130,140,150))
    c.po([(40,205),(98,205),(84,240),(42,240)],(255,226,130)); c.rr([826,196,872,244],10,(206,52,48))
    for wx in (215,705):
        c.el([wx-78,240,wx+78,396],INK); c.el([wx-44,274,wx+44,362],(176,184,192)); c.el([wx-14,304,wx+14,332],INK)
        for a in range(5):
            t=a*2*math.pi/5; c.li([(wx,318),(wx+42*math.cos(t),318+42*math.sin(t))],(110,118,126),8)
    if ribbon:
        c.rr([455,50,489,330],4,RED); c.el([385,2,470,62],RED); c.el([474,2,559,62],RED); c.el([450,18,494,58],(160,26,26))
    if chip: c.po([(575,236),(596,226),(618,238),(610,262),(584,266),(570,252)],(92,70,62))
    return c.out().resize((int(900*s),int(430*s)),Image.LANCZOS)
def frontcar(ribbon=True,w=520):
    c=D(520,440)
    c.po([(120,170),(165,50),(355,50),(400,170)],CAR); c.po([(142,168),(180,72),(340,72),(378,168)],GL)
    c.rr([50,160,470,360],56,CAR); c.rr([60,340,130,420],18,INK); c.rr([390,340,460,420],18,INK)
    c.rr([150,255,370,305],20,(60,68,76)); c.el([74,206,146,262],(255,238,170),CARL,4); c.el([374,206,446,262],(255,238,170),CARL,4)
    c.rr([205,316,315,346],6,WH,(120,130,140),3)
    if ribbon:
        c.rr([248,60,272,250],4,RED); c.el([170,110,256,180],RED); c.el([264,110,350,180],RED); c.el([238,122,282,166],(160,26,26)); c.po([(246,160),(206,240),(236,236),(258,166)],RED); c.po([(274,160),(314,240),(284,236),(262,166)],RED)
    return c.out().resize((w,int(w*440/520)),Image.LANCZOS)
def label(t,size,col,bg,pad=(44,26),r=34,outline=None):
    f=fJ(size); w=int(f.getlength(t))+pad[0]*2; h=int(size*1.15)+pad[1]*2
    c=D(w+12,h+12); c.rr([6,6,w+6,h+6],r,bg,outline,6 if outline else 0); c.tx(w/2+6,h/2+6,t,J(size),col); return c.out()
def txt(t,size,col):
    f=fJ(size); w=int(f.getlength(t))+30; c=D(w,int(size*1.4)); c.tx(w/2,size*.7,t,J(size),col); return c.out()
def blob(w,h,col,blur):
    c=Image.new('RGBA',(w,h),(col[0],col[1],col[2],0)); ImageDraw.Draw(c).ellipse([blur*2,blur*2,w-blur*2,h-blur*2],fill=col); return c.filter(ImageFilter.GaussianBlur(blur))

# 움직임: f(t초, u 0~1) -> (x,y,알파,배율)  x,y 는 가운데 좌표
ease=lambda x:1-(1-min(max(x,0),1))**3
def still(x,y,bob=0,sp=2.2): return lambda t,u:(x,y+bob*math.sin(t*sp),1,1)
def slide(x0,y0,x1,y1,d=.5,t0=0): return lambda t,u:(x0+(x1-x0)*ease((t-t0)/d),y0+(y1-y0)*ease((t-t0)/d),1,1)
def pop(x,y,t0=.2): return lambda t,u:(x,y,min(1,max(0,(t-t0)/.12)),.6+.4*ease((t-t0)/.25)+ .015*math.sin(t*5))
def shake(x,y,a=7): return lambda t,u:(x+a*math.sin(t*38)*max(0,1-t/.8),y+3*math.sin(t*3),1,1)

def doorpanel(closed=False):
    """뒷문 확대"""
    bg=grad((236,240,244),(206,214,222)); c=D(W,AH)
    c.li([(130,0),(130,900),(240,1300)],(160,170,180),12); c.li([(930,0),(930,1300)],(160,170,180),12)
    c.rr([600,250,850,312],30,(188,197,206)); c.rr([610,256,840,290],22,(222,228,234))
    c.li([(130,980),(930,940)],(178,188,198),14)
    c.po([(250,0),(390,0),(180,700),(150,700)],(255,255,255,90))
    bg.alpha_composite(c.out()); return bg
def chip(w=250):
    c=D(250,210); P=[(30,90),(70,30),(130,44),(176,20),(222,80),(206,140),(150,182),(96,168),(48,176)]
    c.po([(x+5,y+6) for x,y in P],(150,160,170)); c.po(P,(255,255,255)); c.po([(125+(x-125)*.86,103+(y-103)*.84) for x,y in P],(98,74,64)); c.po([(90,80),(150,70),(160,110),(110,130)],(122,94,82)); return c.out().resize((w,int(w*210/250)),Image.LANCZOS)
def ring(r,col=RED):
    c=D(r*2+30,r*2+30); c.el([15,15,r*2+15,r*2+15],None,col,14); return c.out()
def lot(night=True):
    bg=grad((20,28,50),(48,58,84)) if night else grad((150,208,240),(222,240,248)); c=D(W,AH)
    if night:
        c.el([820,200,900,280],(250,238,200)); c.el([794,188,874,268],(24,32,55))
        for x,y in ((120,330),(260,420),(420,300),(620,380),(980,460),(720,290)): c.el([x-4,y-4,x+4,y+4],(220,226,240))
    b=(34,42,66) if night else (196,212,220); lit=(250,210,120)
    for k,(x,w,h) in enumerate(((0,240,430),(270,220,540),(520,260,380),(800,280,500))):
        c.rr([x,900-h,x+w,900],6,b)
        for r in range(int(h/90)):
            for q in range(int(w/70)):
                c.rr([x+22+q*68,900-h+30+r*88,x+58+q*68,900-h+76+r*88],4,lit if night and (r*3+q*5+k)%4==0 else ((52,62,90) if night else (226,238,244)))
    c.d.rectangle([0,880*S,W*S,AH*S],fill=(58,64,78) if night else (172,180,184))
    for x in (40,400,760,1120): c.po([(x,1300),(x+18,1300),(x+120,900),(x+110,900)],(120,126,140) if night else (236,240,240))
    bg.alpha_composite(c.out()); return bg
def phone(content):
    c=D(560,900); c.rr([10,10,550,890],64,INK); c.rr([34,34,526,866],44,(246,247,248)); content(c); return c.out()

def scene(i):
    sp=[]
    if i==0:
        bg=doorpanel(); sp+= [(chip(330),shake(690,640,5)),(ring(235),pop(690,640,.05)),(woman('shock',s=1.25,arm='point'),shake(250,960,9)),(txt('!!',190,RED),pop(400,470,.0))]
    elif i==1:
        bg=lot(False); sp+=[(car(ribbon=True,s=1.05),slide(1500,940,650,940,.8)),(woman('happy',s=.95),still(160,1010,6,4)),(label('첫 새 차',84,WH,OR),pop(700,430,.7))]
    elif i==2:
        bg=lot(True); beam=Image.new('RGBA',(700,420),(0,0,0,0)); ImageDraw.Draw(beam).polygon([(700,170),(0,30),(0,400),(700,230)],fill=(255,236,150,120)); beam=beam.filter(ImageFilter.GaussianBlur(14))
        sp+=[(beam,slide(950,1010,60,1010,2.2)),(car((150,160,176),dark=True,s=1.0),slide(1600,1000,690,1000,2.2)),(label('저녁 7시',80,(255,226,140),(16,22,40)),pop(330,300,.5))]
    elif i==3:
        bg=lot(True)
        c=D(620,760); c.rr([10,10,610,750],26,WH); c.rr([210,-20,410,50],20,(130,138,146)); c.tx(310,120,'차량 인수증',J(64),INK)
        for k,t in enumerate(('외관','실내','서류')):
            y=230+k*95; c.rr([60,y-28,116,y+28],10,None,(140,150,158),5); c.tx(150,y,t,N_(44),INK,'lm'); c.li([(290,y+6),(550,y+6)],(222,226,230),12); c.li([(68,y),(86,y+18),(122,y-30)],TEAL,11)
        c.tx(60,600,'서명',N_(44),(120,130,138),'lm'); c.li([(170,660),(550,660)],(170,178,184),5)
        sg=D(380,150); pts=[(10+k*7,75+45*math.sin(k*.75)*(1-.3*math.sin(k*.2))) for k in range(50)]; sg.li(pts,(30,60,170),9)
        sp+=[(c.out(),slide(540,1500,600,760,.45)),('SIGN',sg.out(),(780-0,960)),(woman('happy',s=.75),still(165,1010,8,5))]
    elif i==4:
        bg=lot(False); sun=blob(460,460,(255,224,120,255),40); sp+=[(sun,still(880,360)),(car(chip=True,s=1.12),still(590,930)),(woman('plain',s=.95),slide(-200,1030,130,1010,.6))]
        for k in range(9): 
            b=D(90,90); b.el([5,5,85,85],(255,255,255,170),(150,200,225,255),4); b.el([24,20,42,38],WH); r=40+k*17%50
            sp.append((b.out().resize((r,r)),(lambda k:(lambda t,u:(250+k*90,1000-((t*110+k*71)%420),.95,1)))(k)))
        sp.append((ring(70),pop(590+157,930+34,1.6)))
    elif i==5:
        bg=doorpanel(); sp+=[(chip(330),lambda t,u:(540,660,1,1+.5*u)),(ring(270),pop(540,660,.35)),(label('손톱만 하게',84,WH,RED),pop(540,1090,.6))]
    elif i==6:
        bg=grad((216,236,232),(190,220,214)); b=D(600,420); b.rr([10,10,590,320],54,WH); b.po([(90,300),(40,405),(190,312)],WH); b.tx(300,115,'받으신 날',J(84),INK); b.tx(300,225,'사진은요?',J(96),OR)
        sp+=[(man(1.15),still(300,960,5,3)),(b.out(),pop(700,460,.15))]
    elif i==7:
        bg=grad((250,232,220),(244,214,198))
        def pc(c):
            c.tx(280,96,'받은 날',J(54),INK)
            for k in range(4):
                x=52+(k%2)*234; y=150+(k//2)*340; c.rr([x,y,x+222,y+320],18,[(206,226,236),(222,232,214),(236,224,206),(214,214,234)][k])
        p=phone(pc)
        for k in range(4):
            x=52+(k%2)*234; y=150+(k//2)*340; f=frontcar(True,[200,212,190,206][k]); p.alpha_composite(f,(x+111-f.width//2,y+90+k*8))
        sp+=[(p,slide(600,1700,620,740,.5)),(woman('worry',s=.8),still(170,1000,5,3)),(label('전부 앞모습',72,WH,RED),pop(620,1150,1.3))]
    elif i==8:
        bg=grad((36,44,56),(20,26,34)); c=D(900,640); c.rr([10,10,890,630],40,(12,16,22),(90,100,112),10); c.rr([50,50,850,540],16,(34,42,54))
        for k in range(5): c.li([(50,90+k*100),(850,90+k*100)],(44,54,68),4)
        c.tx(450,250,'영상 없음',J(120),(236,240,244)); c.tx(450,385,'차 받은 날',J(62),(150,162,176)); c.el([70,566,104,600],RED); c.tx(124,583,'REC',N_(38),(230,234,238),'lm')
        sp+=[(c.out(),still(540,600,4,2)),(label('사흘 뒤 설치',80,INK,(255,214,102)),pop(540,1040,1.7))]
    elif i==9:
        bg=grad((44,50,66),(24,28,40)); sp+=[(frontcar(False,470),still(540,870,4,2)),(label('오기 전?',84,WH,(60,90,150)),pop(270,480,.1)),(label('내가?',84,WH,OR),pop(820,480,1.3)),(txt('?',330,(255,214,102)),pop(540,560,2.2))]
    elif i==10:
        bg=grad((216,236,232),(190,220,214)); c=D(700,860); c.rr([16,16,696,856],16,(160,186,180)); c.rr([4,4,684,844],16,WH); c.tx(344,90,'소비자분쟁해결기준',J(62),TEAL); c.tx(344,165,'자동차',N_(44),(120,130,138))
        for k in range(8): c.rr([60,240+k*70,[620,560,620,430,620,600,380,540][k],262+k*70],10,(226,231,233))
        c.rr([60,440,620,570],20,(255,240,190))
        sp+=[(c.out(),slide(540,1600,560,700,.45)),(txt('인수 후  ?일',92,RED),pop(556,778,.9))]
        m=D(330,330); m.el([20,20,230,230],(210,235,245,90),INK,18); m.li([(205,205),(305,305)],INK,34); sp.append((m.out(),lambda t,u:(330+560*u,930-40*math.sin(u*3),1,1)))
    else:
        bg=lot(False); sp+=[(car(s=1.0),still(540,790))]
        ph=phone(lambda c:(c.rr([34,34,526,866],44,(150,208,240)),c.rr([34,520,526,700],0,(172,180,184)),c.im.alpha_composite(frontcar(False,860),(130,470)),c.rr([34,700,526,866],44,(24,30,36)),c.el([220,720,340,840],RED,WH,12))).resize((190,305),Image.LANCZOS); 
        sp+=[(ph,lambda t,u:(540+430*math.cos(math.pi+u*2*math.pi*1.0),800+120*math.sin(math.pi+u*2*math.pi),1,1)),(label('7일 안에',130,WH,RED,(56,30)),pop(540,330,.4)),(label('한 바퀴 찍고 사인',88,WH,TEAL),pop(540,1120,2.2))]
    return bg,sp

def place(fr,im,x,y,a,z):
    if a<=0: return
    if abs(z-1)>.003: im=im.resize((max(1,int(im.width*z)),max(1,int(im.height*z))),Image.BILINEAR)
    if a<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    px,py=int(x-im.width/2),int(y-im.height/2); tmp_box=(max(0,-px),max(0,-py),min(im.width,fr.width-px),min(im.height,fr.height-py))
    if tmp_box[2]<=tmp_box[0] or tmp_box[3]<=tmp_box[1]: return
    fr.alpha_composite(im.crop(tmp_box),(max(0,px),max(0,py)))

voices=[]
for i in range(len(L)):
    SRr,w=wavfile.read(f'l{i:02d}.wav'); voices.append(w.astype(np.float32)/32768)
GAP=.28; LEAD=.05; TAIL=.7
starts=[]; t=LEAD
for w in voices: starts.append(t); t+=len(w)/SRr+GAP
total=t-GAP+TAIL; ends=starts[1:]+[total]
print('total',round(total,2),[round(e-s,2) for s,e in zip(starts,ends)])
vt=np.zeros(int(total*SRr)+10)
for s,w in zip(starts,voices): a=int(s*SRr); vt[a:a+len(w)]+=w*.92
wavfile.write('voice.wav',SRr,(np.clip(vt,-1,1)*32000).astype(np.int16)); open('dur.txt','w').write(str(total))
SC=[scene(i) for i in range(len(L))]
bands=[]
for i,s in enumerate(SUB):
    b=Image.new('RGBA',(W,H-AH),TD+(255,)); d=ImageDraw.Draw(b)
    for k,ln in enumerate(s.split('\n')):
        f=fS(56)
        while d.textlength(ln,font=f)>W-110: f=fS(f.size-2)
        d.text((W//2,95+k*82),ln,font=f,fill=WH,anchor='mm')
    bands.append(b)
def frame(tt):
    i=max([k for k in range(len(L)) if starts[k]<=tt] or [0]); s0=0 if i==0 else starts[i]; e0=ends[i]; t=tt-s0; u=min(1,t/(e0-s0))
    bg,sp=SC[i]; fr=bg.copy()
    for it in sp:
        if it[0]=='SIGN':
            _,im,(x,y)=it; w=int(im.width*min(1,max(0,(t-1.8)/1.4)))
            if w>0: fr.alpha_composite(im.crop((0,0,w,im.height)),(x-im.width//2+20-100,y+60-im.height//2))
            continue
        place(fr,it[0],*it[1](t,u))
    z=1+.07*u if i%2==0 else 1.07-.07*u; cw,ch=W/z,AH/z
    fr=fr.resize((W,AH),Image.BILINEAR,box=((W-cw)/2,(AH-ch)/2,(W+cw)/2,(AH+ch)/2))
    o=Image.new('RGBA',(W,H),TD+(255,)); o.paste(fr,(0,0)); o.paste(bands[i],(0,AH)); d=ImageDraw.Draw(o)
    if i==0:
        d.rectangle([0,0,W,290],fill=TD); d.text((W//2,185),'새 차에 흠집이 있다고?',font=fJ(104),fill=WH,anchor='mm')
    if i==len(L)-1 and tt>total-2.4:
        d.rounded_rectangle([250,1560,830,1665],52,fill=OR); d.text((W//2,1612),'cardealor.com',font=fJ(64),fill=WH,anchor='mm')
    return o.convert('RGB')
if __name__=='__main__':
    if len(sys.argv)>1:   # 확인용 시트
        ims=[]
        for i in range(len(L)):
            s0=0 if i==0 else starts[i]
            for q in (.12,.92): ims.append(frame(s0+(ends[i]-s0)*q).resize((324,576)))
        for h in range(2):
            sh=Image.new('RGB',(324*6,576*2))
            for k,im in enumerate(ims[h*12:h*12+12]): sh.paste(im,(k%6*324,k//6*576))
            sh.save(f'sheet{h}.png')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','video.mp4'],stdin=subprocess.PIPE)
    for n in range(int(total*FPS)): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); p.wait()
