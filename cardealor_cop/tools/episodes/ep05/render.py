# EP05 렌더: 배경 + 움직이는 조각(스프라이트) 방식. 실행: 작업 폴더에서 python3 render.py (l00.wav.. 필요)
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


GRAY=(176,180,186)
def P(kind='dad',mood='plain',top=(58,104,168),s=1.0,phone_=False):
    """kind: dad 나 / wife 아내 / gran 아버지 / staff 직원 / kid, baby 아이"""
    c=D(520,760); x,y=260,220; hair={'dad':(44,36,36),'wife':(92,58,40),'gran':GRAY,'staff':(34,30,36),'kid':(60,40,34),'baby':(84,60,48)}[kind]
    if kind=='wife': c.el([x-118,y-130,x+118,y+110],hair); c.rr([x-118,y-20,x+118,y+190],50,hair)
    if kind=='staff': c.el([x-112,y-128,x+112,y+110],hair); c.el([x+70,y-150,x+150,y-70],hair)
    c.rr([x-30,y+70,x+30,y+170],20,(224,178,148)); c.rr([x-155,y+150,x+155,y+700],105,top)
    if kind=='staff': c.po([(x-50,y+150),(x+50,y+150),(x,y+240)],WH); c.rr([x+50,y+250,x+120,y+286],6,WH,(150,160,170),2)
    elif kind=='gran': c.po([(x-60,y+150),(x+60,y+150),(x,y+270)],(240,236,224)); c.li([(x,y+270),(x,y+700)],(80,66,50),6)
    else: c.po([(x-46,y+150),(x+46,y+150),(x,y+200)],SKIN)
    c.el([x-94,y-94,x+94,y+104],SKIN); c.el([x-108,y-10,x-80,y+36],SKIN); c.el([x+80,y-10,x+108,y+36],SKIN)
    if kind in('dad','gran','kid'): c.ch([x-102,y-122,x+102,y+(40 if kind!='gran' else 16)],186,354,hair)
    if kind=='dad': c.po([(x-70,y-60),(x+90,y-70),(x+20,y-104)],hair); c.po([(x-30,y-118),(x+40,y-142),(x+30,y-100)],hair)
    if kind in('wife','staff'): c.ch([x-100,y-122,x+100,y+46],188,352,hair)
    if kind=='baby': c.arc([x-20,y-130,x+24,y-80],90,300,hair,9); c.ch([x-70,y-100,x+70,y-30],200,340,hair)
    for e in (-38,38):
        if mood=='shock':
            c.el([x+e-19,y-12,x+e+19,y+30],WH,INK,3); c.el([x+e-7,y+2,x+e+7,y+16],INK); c.arc([x+e-22,y-46,x+e+22,y-16],190,350,INK,6)
        elif mood=='happy': c.arc([x+e-16,y-4,x+e+16,y+24],190,350,INK,6)
        else:
            c.el([x+e-9,y+2,x+e+9,y+22],INK); dy=(0 if mood=='plain' else 12)*(1 if e<0 else -1)
            c.li([(x+e-18,y-22+dy*.6),(x+e+18,y-22-dy*.6)],INK if kind!='gran' else (130,134,140),6)
        if kind!='gran': c.el([x+e*1.5-14,y+34,x+e*1.5+14,y+52],(246,176,152))
        else: c.arc([x+e*1.3-26,y+30,x+e*1.3+20,y+70],230,310,(206,160,130),4); 
    if kind=='gran': c.rr([x-70,y-10,x-12,y+34],14,None,(90,90,96),4); c.rr([x+12,y-10,x+70,y+34],14,None,(90,90,96),4); c.li([(x-12,y+8),(x+12,y+8)],(90,90,96),4)
    if mood=='shock': c.el([x-17,y+48,x+17,y+86],(130,42,42))
    elif mood=='happy': c.ch([x-28,y+32,x+28,y+80],0,180,(170,60,56))
    elif mood=='worry': c.arc([x-20,y+58,x+20,y+86],200,340,INK,5)
    else: c.li([(x-16,y+64),(x+16,y+64)],INK,5)
    if phone_: c.li([(x+130,y+330),(x+150,y+170),(x+112,y+70)],top,50); c.rr([x+84,y-40,x+122,y+80],10,INK); c.el([x+86,y+20,x+140,y+76],SKIN)
    return c.out().resize((int(520*s),int(760*s)),Image.LANCZOS)
def suv(col=(70,120,150),s=1.0):
    c=D(960,480); sh=tuple(int(v*.82) for v in col); c.el([50,415,910,468],(0,0,0,60))
    c.po([(170,190),(270,42),(800,42),(880,190)],col); c.rr([30,165,925,370],56,col); c.rr([30,290,925,370],38,sh)
    for p in ([(215,182),(292,66),(440,66),(440,182)],[(462,182),(462,66),(640,66),(640,182)],[(662,182),(662,66),(785,66),(838,182)]): c.po(p,(196,224,236))
    c.li([(290,30),(780,30)],(60,66,72),9); c.li([(451,60),(451,350)],sh,5); c.li([(651,60),(651,350)],sh,5)
    for a in (385,585): c.rr([a,212,a+46,224],6,(230,234,238))
    c.po([(32,215),(94,215),(80,255),(34,255)],(255,232,150)); c.rr([886,200,928,260],10,(206,52,48))
    for wx in (215,735):
        c.el([wx-86,272,wx+86,444],INK); c.el([wx-50,308,wx+50,408],(180,188,196)); c.el([wx-15,343,wx+15,373],INK)
    return c.out().resize((int(960*s),int(480*s)),Image.LANCZOS)
def office(sign=False):
    bg=grad((214,226,232),(236,240,240)); c=D(W,AH)
    if sign: c.rr([60,330,1020,440],18,TEAL); c.tx(540,385,'차량 등록 창구',J(58),WH)
    for k in range(3): c.rr([90+k*320,500,350+k*320,760],10,(198,214,222)); c.li([(220+k*320,500),(220+k*320,760)],(222,232,236),8)
    bg.alpha_composite(c.out()); return bg
def counter():
    c=D(W,330); c.d.rectangle([0,0,W*S,40*S],fill=(150,112,80)); c.d.rectangle([0,40*S,W*S,330*S],fill=(186,146,108))
    for k in range(6): c.li([(90+k*180,60),(90+k*180,330)],(172,132,96),4)
    return c.out()
def room(top=(252,236,212),bot=(244,216,190)):
    bg=grad(top,bot); c=D(W,AH); c.d.rectangle([0,1060*S,W*S,AH*S],fill=(206,166,128)); c.rr([640,330,960,640],10,(190,222,238),WH,14); c.li([(800,330),(800,640)],WH,10)
    c.rr([110,400,330,560],8,(250,250,246),(170,130,96),10); c.el([175,440,225,490],(240,170,140)); c.el([225,450,268,494],(150,190,210)); bg.alpha_composite(c.out()); return bg
def bubble(lines,size=78,w=620,tail=-1):
    h=90+len(lines)*int(size*1.3); c=D(w,h+80); c.rr([6,6,w-6,h],50,WH,(60,66,72),5)
    tx=w*.2 if tail<0 else w*.8; c.po([(tx-34,h-6),(tx+40,h-6),(tx+tail*50,h+70)],WH); c.li([(tx-34,h),(tx+tail*50,h+70),(tx+40,h)],(60,66,72),5); 
    for k,(t,col) in enumerate(lines): c.tx(w/2,60+size*.45+k*size*1.3,t,J(size),col)
    return c.out()
def seat():
    c=D(420,520); c.rr([60,10,360,420],90,(70,78,92)); c.rr([100,50,320,360],70,OR); c.rr([60,300,360,470],60,(70,78,92)); c.rr([110,310,310,420],40,(240,120,70)); c.li([(150,80),(205,330)],INK,16); c.li([(270,80),(215,330)],INK,16); c.rr([185,310,235,360],10,(220,40,40)); c.rr([90,470,330,505],14,INK); return c.out()
def coin(r=60):
    c=D(r*2,r*2); c.el([2,2,r*2-2,r*2-2],(246,190,60),(206,140,30),6); c.tx(r,r,'원',J(r),(160,100,16)); return c.out()
def paper(names=True,mask=False):
    c=D(760,820); c.rr([16,16,756,816],16,(150,130,110)); c.rr([4,4,744,804],16,WH); c.tx(372,90,'자동차 등록 서류',J(66),INK); c.li([(60,150),(684,150)],TEAL,8)
    for k in range(3): c.rr([60,195+k*56,[600,480,560][k],217+k*56],10,(226,231,233))
    c.tx(70,430,'명의',N_(50),(110,120,128),'lm'); 
    for y in (520,680): c.li([(70,y+52),(680,y+52)],(190,198,204),5)
    return c.out()
def hand(): 
    c=D(260,330); c.li([(30,30),(120,190)],(40,60,150),26); c.li([(18,10),(34,38)],INK,14); c.rr([80,130,220,260],56,SKIN); c.rr([120,210,250,330],30,(58,104,168)); return c.out()
def wipe(im,x,y,t0,d): return ('WIPE',im,(x,y,t0,d))
def pie(share):
    c=D(600,600); c.el([20,30,590,596],(0,0,0,40)); c.el([10,10,580,580],(58,104,168)); c.pie([10,10,580,580],-90-360*share,-90,OR); c.el([10,10,580,580],None,WH,10); return c.out()
def scene(i):
    sp=[]
    if i==0:
        bg=office(); b=D(440,540); b.rr([6,6,434,534],18,WH,(160,170,178),4); b.tx(220,80,'취득세 감면',J(64),INK)
        for k in range(4): b.rr([50,150+k*62,[380,320,390,280][k],174+k*62],10,(224,230,232))
        st=label('불가',128,RED,WH,(34,18),18,RED).rotate(14,expand=True,resample=Image.BICUBIC)
        sp+=[(P('dad','shock',s=1.45),shake(330,1010,10)),(b.out(),still(790,830,5,3)),(st,lambda t,u:(800,930,1,1.5-.5*ease(t/.18)+.02*math.sin(t*6))),(txt('!!',170,RED),pop(590,520,0)),(counter(),still(540,1200))]
    elif i==1:
        bg=lot(False); sp+=[(suv(s=1.02),slide(1600,820,590,820,1.0)),(P('dad','happy',s=.62),still(200,1120,5,3)),(P('kid','happy',(250,196,70),.46),still(420,1150,9,5)),(P('baby','happy',(240,150,160),.4),still(610,1175,8,6)),(P('wife','happy',(226,120,92),.6),still(820,1120,5,3.4)),(label('다섯 살, 그리고 돌쟁이',72,WH,OR),pop(540,420,.9))]
    elif i==2:
        bg=room(); sp+=[(P('wife','happy',(226,120,92),1.25),still(330,1000,8,5)),(P('dad','happy',s=.9),slide(1300,1100,850,1100,.5,.8)),(bubble([('아이 둘이면',INK),('취득세 감면!',OR)],96,700),pop(640,430,.1))]
    elif i==3:
        bg=room((226,240,236),(204,226,220)); sp+=[(seat(),lambda t,u:(680,830+10*math.sin(t*4),1,1+.06*u)),(P('dad','happy',s=1.0),still(240,1040,7,4)),(label('이걸로 사자',80,WH,TEAL),pop(680,440,.4))]
        for k in range(5): sp.append((coin(46),(lambda k:(lambda t,u:(330+min(1,max(0,(t-.5-k*.35)/.6))*330,760-260*math.sin(math.pi*min(1,max(0,(t-.5-k*.35)/.6)))+60*min(1,max(0,(t-.5-k*.35)/.6)),1 if .5+k*.35<t<1.1+k*.35 else 0,1)))(k)))
    elif i==4:
        bg=room((244,228,196),(226,200,160)); sp+=[(P('gran','happy',(122,98,72),1.3,True),still(330,1000,6,2.6)),(bubble([('차값 보태 주마',INK)],84,640),pop(690,390,.1)),(label('이름도 같이 올리자',72,WH,OR),pop(690,620,1.9))]
    elif i==5:
        bg=grad((178,138,102),(140,102,74)); sp+=[(paper(),still(540,720,3,2)),wipe(txt('나',104,(40,60,150)),600,800,.9,.5),wipe(txt('아버지',104,(40,60,150)),600,960,2.0,1.0),(hand(),lambda t,u:(620+90*min(1,max(0,(t-.9)/.5)) if t<1.7 else 560+230*min(1,max(0,(t-2.0)/1.0)),(890 if t<1.7 else 1050)+6*math.sin(t*22),1,1))]
    elif i==6:
        bg=office(); sp+=[(P('staff','worry',(36,74,92),1.25),lambda t,u:(340+16*math.sin(t*5),930,1,1)),(bubble([('이대로는',INK),('감면이 어려워요',RED)],82,680),pop(680,430,.1)),(counter(),still(540,1200))]
    elif i==7:
        bg=grad((70,80,104),(36,42,62)); sp+=[(P('dad','worry',s=1.35),still(540,1010,6,2))]
        for k,(t_,cl) in enumerate((('아이 나이 맞고',TEAL),('서류도 다 있고',(58,104,168)))): sp.append((label(t_,74,WH,cl),pop([350,750][k],[470,600][k],.1+k*1.1)))
        sp+=[(txt('?',300,(255,214,102)),lambda t,u:(900,880+10*math.sin(t*4),min(1,max(0,(t-2.8)/.15)),.8+.2*ease((t-2.8)/.3)))]
    elif i==8:
        bg=grad((216,236,232),(190,220,214)); sp+=[('PIE',),(label('내 지분',64,WH,(40,78,134)),still(540,820)),(label('아주 조금',64,WH,OR),pop(300,400,.9)),(label('똑같습니다',120,WH,RED),pop(540,1130,3.3))]
    elif i==9:
        bg=grad((52,58,84),(26,30,48)); c=D(560,600); c.rr([10,40,550,590],36,WH); c.rr([10,40,550,180],36,RED); c.d.rectangle([10*S,130*S,550*S,180*S],fill=RED)
        for q in (150,410): c.rr([q-14,4,q+14,90],12,(210,214,220))
        c.tx(280,112,'등록 후',J(70),WH); c.tx(280,380,'1년 안',J(170),INK)
        sp+=[(c.out(),still(540,690,5,2)),(P('dad','shock',s=.7),still(150,1010,5,4)),(label('깎은 세금, 도로 낸다',84,WH,OR),pop(560,1150,3.2))]
        for k in range(9): sp.append((coin(50),(lambda k:(lambda t,u:(300+((t*300+k*150)%1100)-200,430-80*math.sin(((t*300+k*150)%1100)/1100*math.pi),1 if t>2.4 else 0,1)))(k)))
    elif i==10:
        bg=grad((178,138,102),(140,102,74)); m=D(470,470); m.el([20,20,330,330],(255,250,200,70),INK,22); m.li([(300,300),(430,430)],INK,44)
        sp+=[(paper(),lambda t,u:(540,720,1,1)),(txt('나',104,(40,60,150)),still(600,800)),(txt('아버지',104,(40,60,150)),still(600,960)),(m.out(),lambda t,u:(660+170*math.cos(t*1.6)*(1-ease(t/2.4)),700+315*ease(t/2.4),1,1)),(ring(1),still(-50,-50))]
    else:
        bg=lot(False); sp+=[(suv(s=1.0),still(540,800,3,3)),(P('dad','happy',s=.78),still(260,1080,6,4)),(P('wife','happy',(226,120,92),.78),still(820,1080,6,4.4)),(label('명의는 부부까지만',112,WH,RED,(50,30)),pop(540,370,1.0)),(P('kid','happy',(250,196,70),.42),still(470,1150,9,5)),(P('baby','happy',(240,150,160),.38),still(620,1170,8,6))]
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
        if isinstance(it[0],str) and it[0]=='WIPE':
            _,im,(x,y,t0,d_)=it; w=int(im.width*min(1,max(0,(t-t0)/d_)))
            if w>0: fr.alpha_composite(im.crop((0,0,w,im.height)),(x-im.width//2,y-im.height//2))
            continue
        if isinstance(it[0],str) and it[0]=='PIE':
            place(fr,pie(.5-.46*ease((t-.5)/1.8)),540,760,1,1); continue
        place(fr,it[0],*it[1](t,u))
    z=1+.07*u if i%2==0 else 1.07-.07*u; cw,ch=W/z,AH/z
    fr=fr.resize((W,AH),Image.BILINEAR,box=((W-cw)/2,(AH-ch)/2,(W+cw)/2,(AH+ch)/2))
    o=Image.new('RGBA',(W,H),TD+(255,)); o.paste(fr,(0,0)); o.paste(bands[i],(0,AH)); d=ImageDraw.Draw(o)
    if i==0:
        d.rectangle([0,0,W,400],fill=TD); d.text((W//2,175),'애 둘인데',font=fJ(120),fill=(255,214,102),anchor='mm'); d.text((W//2,310),'감면이 안 된다고?',font=fJ(120),fill=WH,anchor='mm')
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
