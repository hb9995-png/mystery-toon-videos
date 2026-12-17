"""나랏돈 내레이션 이야기용 그림 장면(1080x1920). 글자 카드 대신 인물이 나오는 장면을 도형으로 그린다.
cards.py 가 type "toon" 으로 부른다: {"type":"toon","scene":"bed", ...}. 자막은 reel 합성 때 얹는다(y 1370~1560)."""
from PIL import Image, ImageDraw, ImageFont
W, H, K = 1080, 1920, 2
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
NAVY=(18,38,74); GOLD=(244,185,66); RED=(226,74,60); SKIN=(250,212,180); LINE=(40,34,44); WHITE=(255,255,255); HAIR=(52,42,44)
font = lambda s: ImageFont.truetype(FB, int(s*K), index=1)

class P:
    """1080x1920 좌표로 쓰고 2배로 그리는 붓"""
    def __init__(s, bg): s.im=Image.new("RGB",(W*K,H*K),bg); s.d=ImageDraw.Draw(s.im)
    def _b(s,b): return [v*K for v in b]
    def rect(s,*b,fill=None,r=0,line=None,w=6): s.d.rounded_rectangle(s._b(b),r*K,fill=fill,outline=line,width=w*K)
    def oval(s,*b,fill=None,line=None,w=6): s.d.ellipse(s._b(b),fill=fill,outline=line,width=w*K)
    def poly(s,pts,fill,line=None,w=6):
        q=[(x*K,y*K) for x,y in pts]; s.d.polygon(q,fill=fill)
        if line: s.line(pts+[pts[0]],line,w)
    def line(s,pts,fill=LINE,w=6):
        q=[(x*K,y*K) for x,y in pts]; s.d.line(q,fill=fill,width=int(w*K),joint="curve"); r=w*K/2
        for x,y in (q[0],q[-1]): s.d.ellipse([x-r,y-r,x+r,y+r],fill=fill)
    def arc(s,b,a0,a1,fill=LINE,w=6): s.d.arc(s._b(b),a0,a1,fill=fill,width=w*K)
    def text(s,cx,y,t,size,fill=LINE,gap=1.25):
        f=font(size)
        for ln in t.split("\n"): s.d.text((cx*K,y*K),ln,font=f,fill=fill,anchor="ma"); y+=size*gap
        return y
    def limb(s,pts,col,w=62): s.line(pts,LINE,w+12); s.line(pts,col,w)

def face(p,x,y,r=130,mood="flat",hair="short",look=0,band=None,flip=1):
    """정면 얼굴. mood: flat worry pain shock smile tired"""
    if hair=="long": p.rect(x-r*1.12,y-r*.9,x+r*1.12,y+r*1.25,fill=(92,58,44),r=r*.8,line=LINE)
    for s in(-1,1): p.oval(x+s*r-24,y-18,x+s*r+24,y+42,fill=SKIN,line=LINE)
    p.oval(x-r,y-r,x+r,y+r*1.08,fill=SKIN,line=LINE)
    hc={"short":HAIR,"long":(92,58,44),"gray":(150,150,158)}[hair]
    p.d.chord(p._b([x-r-4,y-r-10,x+r+4,y+r*1.02]),198,342,fill=hc)
    p.poly([(x-r*.99,y-r*.1),(x-r*.86,y-r*.42),(x-r*.4,y-r*.46),(x-r*.1,y-r*.34),(x+r*.3,y-r*.48),(x+r*.86,y-r*.42),(x+r*.99,y-r*.1),(x+r*.9,y-r*.6),(x-r*.9,y-r*.6)],hc)
    if band:
        p.poly([(x-r*.98,y-r*.42),(x+r*.98,y-r*.42),(x+r*.9,y-r*.66),(x-r*.9,y-r*.66)],band,LINE,5)
    ex=r*.4; ey=y+r*.14
    for s in(-1,1):
        cx=x+s*ex+look
        if mood=="pain": p.line([(cx-20*s*-1-0,ey-16),(cx-18*s,ey),(cx+20*s,ey+16)] if False else [(cx+s*20,ey-18),(cx-s*18,ey),(cx+s*20,ey+18)],LINE,8)
        elif mood=="smile": p.arc([cx-24,ey-14,cx+24,ey+30],190,350,LINE,9)
        elif mood=="shock": p.oval(cx-27,ey-32,cx+27,ey+32,fill=WHITE,line=LINE,w=5); p.oval(cx-8,ey-8,cx+8,ey+8,fill=LINE)
        else:
            p.oval(cx-13,ey-17,cx+13,ey+17,fill=LINE); p.oval(cx-7,ey-11,cx+1,ey-3,fill=WHITE)
            if mood=="tired": p.arc([cx-24,ey+12,cx+24,ey+40],20,160,(190,140,130),5)
        by=ey-r*.36
        if mood in("worry","pain","tired"): p.line([(cx-s*26,by-14),(cx+s*24,by+10)],LINE,9)
        elif mood=="shock": p.line([(cx-24,by-22),(cx+24,by-22)],LINE,9)
        else: p.line([(cx-24,by+2),(cx+24,by+2)],LINE,9)
        if mood=="smile": p.oval(x+s*r*.66-20,y+r*.38,x+s*r*.66+20,y+r*.38+22,fill=(246,170,150))
    p.line([(x+look,ey+14),(x+look+8,ey+30)],(205,150,120),6)
    my=y+r*.64
    if mood=="smile": p.d.chord(p._b([x-42,my-34,x+42,my+30]),5,175,fill=(170,50,50),outline=LINE,width=5*K)
    elif mood=="shock": p.oval(x-20,my-20,x+20,my+26,fill=(130,40,40),line=LINE,w=5)
    elif mood=="pain": p.rect(x-40,my-14,x+40,my+16,fill=WHITE,r=12,line=LINE,w=5); p.line([(x-34,my+1),(x+34,my+1)],LINE,4)
    elif mood in("worry","tired"): p.arc([x-34,my-2,x+34,my+40],200,340,LINE,8)
    else: p.line([(x-24,my+4),(x+24,my+4)],LINE,8)
def sweat(p,x,y): p.poly([(x,y-30),(x+16,y+4),(x-16,y+4)],(120,190,235)); p.oval(x-16,y-10,x+16,y+22,fill=(120,190,235))
def body(p,x,y,col,apron=None,h=520,w=175):
    """머리 중심 x,y 아래 상체"""
    b=y+165+h
    if b<H:
        for q in(-1,1):
            p.limb([(x+q*78,b-60),(x+q*78,b+170)],(70,78,100),92); p.rect(x+q*78-62+q*14,b+160,x+q*78+62+q*14,b+222,fill=(50,44,50),r=28,line=LINE)
    p.rect(x-34,y+100,x+34,y+190,fill=SKIN,line=LINE)
    p.rect(x-w,y+165,x+w,y+165+h,fill=col,r=90,line=LINE)
    if apron:
        p.line([(x-85,y+175),(x-85,y+300)],apron,22); p.line([(x+85,y+175),(x+85,y+300)],apron,22)
        p.rect(x-118,y+285,x+118,y+165+h,fill=apron,r=24,line=LINE); p.rect(x-62,y+430,x+62,y+520,r=14,line=LINE,w=5)
def bubble(p,x0,y0,x1,y1,t,size,tail,fill=WHITE,col=LINE):
    p.rect(x0,y0,x1,y1,fill=fill,r=46,line=LINE,w=7)
    tx,ty=tail; mx=min(max(tx,x0+90),x1-90); b=y1 if ty>y1 else y0; k=-5 if ty>y1 else 5
    p.poly([(mx-32,b+k),(mx+32,b+k),(tx,ty)],fill); p.line([(mx-32,b),(tx,ty),(mx+32,b)],LINE,7)
    n=t.count("\n")+1; p.text((x0+x1)/2,(y0+y1)/2-size*(1.25*n+.2)/2,t,size,col)
def floor(p,y,c): p.rect(0,y,W,H,fill=c); p.line([(0,y),(W,y)],LINE,6)
BLUE=(86,128,176); AP=(226,96,70); BAND=(244,185,66); GOWN=(176,214,226)

def bed(p,dark=True,mood="worry"):
    floor(p,1230,(34,42,70) if dark else (206,214,214))
    p.rect(640,560,960,850,fill=(60,84,140) if dark else (190,226,244),r=10,line=LINE); p.oval(820,600,900,680,fill=(250,236,180)) if dark else None
    p.line([(800,560),(800,850)],LINE,6)
    p.line([(150,620),(150,1290)],(170,176,190),14); p.line([(90,620),(210,620)],(170,176,190),14)
    p.rect(92,640,178,790,fill=(206,232,244),r=24,line=LINE); p.line([(135,790),(150,930),(330,1040)],(206,232,244),7)
    p.rect(210,830,262,1330,fill=(150,156,172),r=20,line=LINE); p.rect(880,1010,930,1330,fill=(150,156,172),r=20,line=LINE)
    p.rect(240,1120,910,1240,fill=(238,240,246),r=30,line=LINE)
    p.rect(262,950,560,1130,fill=WHITE,r=60,line=LINE)
    face(p,440,935,135,mood)
    p.poly([(400,1085),(560,1050),(905,1090),(905,1235),(330,1235)],GOWN,LINE)
    p.poly([(520,1075),(905,1085),(905,1240),(480,1240)],(120,160,200),LINE)
    sweat(p,610,880)
def s_hook(s):
    p=P((24,30,56)); bed(p); return p
def s_shop(s):
    p=P((252,232,204)); floor(p,1240,(214,190,160))
    p.rect(110,440,970,1240,fill=(240,222,190),line=LINE); p.rect(230,330,850,470,fill=NAVY,r=18,line=LINE); p.text(540,342,"작은 국숫집",74,GOLD)
    for k in range(8):
        x=90+k*112.5; c=RED if k%2==0 else WHITE; p.rect(x,490,x+112.5,610,fill=c,line=LINE,w=5); p.d.pieslice(p._b([x,555,x+112.5,665]),0,180,fill=c,outline=LINE,width=5*K)
    p.rect(160,700,470,1050,fill=(176,214,230),r=8,line=LINE); p.line([(315,700),(315,1050)]); p.rect(190,760,290,830,fill=WHITE,line=LINE,w=4); p.text(240,768,"영업중",28,RED)
    p.rect(700,700,920,1240,fill=(150,104,70),r=8,line=LINE); p.rect(730,740,890,960,fill=(176,214,230),r=6,line=LINE)
    body(p,560,830,BLUE,AP,h=440); p.limb([(415,1060),(440,1160),(540,1130)],SKIN); p.limb([(705,1060),(680,1160),(580,1130)],SKIN)
    face(p,560,830,135,"smile",band=BAND); return p
def s_kitchen(s):
    p=P((58,56,84)); floor(p,1250,(80,74,96))
    for k in range(6): p.rect(60+k*165,360,60+k*165+150,500,line=(84,82,112),w=4); p.rect(60+k*165,515,60+k*165+150,655,line=(84,82,112),w=4)
    p.oval(120,250,290,420,fill=(236,232,220),line=LINE); p.line([(205,335),(205,400)],LINE,8); p.line([(205,335),(250,320)],LINE,8)
    p.rect(40,1010,560,1250,fill=(150,156,168),r=10,line=LINE)
    p.rect(90,790,480,1010,fill=(198,204,214),r=24,line=LINE); p.oval(90,750,480,830,fill=(238,214,160),line=LINE)
    for x in(190,290,390):
        p.line([(x,720),(x+26,670),(x-10,610),(x+22,550)],(200,204,222),12)
    body(p,760,790,BLUE,AP,h=470)
    p.limb([(620,1010),(590,1140),(730,1180)],BLUE,66); p.limb([(905,1010),(930,1140),(800,1190)],BLUE,66); p.oval(700,1140,780,1220,fill=SKIN,line=LINE); p.oval(760,1150,840,1230,fill=SKIN,line=LINE)
    face(p,745,800,140,"pain",band=BAND); sweat(p,905,700); sweat(p,600,740)
    for a,b in(((640,1060),(600,1020)),((880,1060),(920,1020))): p.line([a,b],RED,12)
    return p
def s_doctor(s):
    p=P((214,234,234)); floor(p,1250,(186,206,206))
    p.rect(90,380,500,830,fill=(30,44,70),r=14,line=LINE); p.text(295,400,"검사 결과",46,WHITE)
    p.arc([180,500,410,760],180,480,(170,200,230),34); p.line([(250,745),(236,800)],(240,110,90),26); p.oval(188,730,300,822,line=RED,w=9)
    body(p,730,740,WHITE,h=560); p.poly([(690,905),(770,905),(730,1010)],(120,170,200),LINE,5); p.line([(660,910),(690,1080),(740,1110)],(70,76,90),10); p.oval(722,1092,776,1146,fill=(180,186,196),line=LINE)
    p.limb([(585,980),(540,1120),(420,1120)],WHITE,66)
    p.rect(230,960,480,1270,fill=(176,130,86),r=14,line=LINE); p.rect(250,990,460,1250,fill=WHITE); p.text(355,1005,"수술 동의서",36,RED)
    for k in range(4): p.line([(275,1080+k*38),(435-(k%2)*40,1080+k*38)],(200,204,212),8)
    p.oval(425,1080,500,1155,fill=SKIN,line=LINE)
    face(p,730,740,135,"flat",hair="gray"); 
    for q in(-1,1): p.oval(730+q*54-42,722,730+q*54+42,798,line=LINE,w=6)
    p.line([(718,760),(742,760)],LINE,6); return p
def s_face(s):
    p=P((170,206,220)); p.rect(40,620,1040,1330,fill=WHITE,r=140,line=(150,170,190)); body(p,540,950,GOWN,h=1400,w=300)
    face(p,540,880,230,"shock"); sweat(p,810,740); sweat(p,270,790); sweat(p,850,880)
    bubble(p,150,290,930,540,"선생님, 저 내일\n장사해야 되는데요",78,(560,640)); return p
def s_phone(s):
    p=P((250,236,214)); p.rect(230,300,850,1330,fill=(30,30,38),r=80,line=LINE); p.rect(262,340,818,1290,fill=(178,202,222),r=54)
    p.rect(262,340,818,450,fill=(150,178,204),r=54); p.text(540,360,"회사 다니는 친구",46,LINE)
    def c(x0,y,x1,t,col,n=1): p.rect(x0,y,x1,y+60+62*n,fill=col,r=34); p.text((x0+x1)/2,y+14,t,48,LINE)
    p.oval(285,500,365,580,fill=(236,150,120),line=LINE,w=4); c(385,500,720,"수술했다며?",WHITE)
    c(460,660,790,"가게 어쩌지",(255,224,80)); p.oval(285,820,365,900,fill=(236,150,120),line=LINE,w=4); c(385,820,740,"병가 쓰면 되지",WHITE)
    c(560,980,790,"병가?",(255,224,80)); p.oval(285,1130,365,1210,fill=(236,150,120),line=LINE,w=4); c(385,1130,780,"넌 병가도 없어?",WHITE)
    p.limb([(180,1480),(190,1180),(250,1060)],SKIN,90); p.limb([(900,1480),(890,1180),(836,1080)],SKIN,90); return p
def s_closed(s):
    p=P((44,52,78)); floor(p,1240,(62,68,92)); p.rect(110,440,970,1240,fill=(96,98,118),line=LINE); p.rect(230,330,850,470,fill=(30,38,62),r=18,line=LINE); p.text(540,342,"작은 국숫집",74,(150,140,110))
    for k in range(12): p.line([(160,550+k*56),(920,550+k*56)],(70,72,92),8)
    p.poly([(300,640),(790,620),(800,900),(310,920)],WHITE,LINE); p.text(548,665,"며칠만 쉽니다",70,LINE); p.text(548,775,"죄송합니다",62,(110,110,120))
    p.rect(360,980,740,1180,fill=(250,247,240),r=20,line=LINE); p.text(550,992,"오늘 매출",44,(110,118,135)); p.text(550,1050,"0원",88,RED)
    for x,y in((180,250),(420,200),(700,240),(930,300)): p.oval(x,y,x+8,y+8,fill=(230,230,200))
    return p
def s_back(s):
    p=P((246,222,190)); floor(p,1250,(206,170,130)); p.rect(60,330,1020,430,fill=(150,104,70),line=LINE)
    for k,t in enumerate(("잔치국수","비빔국수","콩국수")): p.rect(120+k*300,450,360+k*300,540,fill=WHITE,r=10,line=LINE,w=5); p.text(240+k*300,460,t,46,LINE)
    body(p,540,790,BLUE,AP,h=500); p.limb([(395,1010),(350,1150),(430,1180)],BLUE,66); p.limb([(690,1010),(760,1120),(700,1010)],BLUE,66)
    p.oval(400,1140,484,1224,fill=SKIN,line=LINE); p.oval(660,950,740,1030,fill=SKIN,line=LINE)
    for a,b in(((330,1070),(280,1040)),((330,1190),(276,1210))): p.line([a,b],RED,12)
    face(p,540,790,140,"tired",band=BAND); sweat(p,705,690); return p
def s_customer(s):
    p=P((250,228,190)); p.rect(0,330,W,400,fill=(150,104,70)); 
    body(p,690,760,(120,160,120),h=560); face(p,690,760,140,"flat",hair="long",look=-14)
    p.rect(-20,1150,W+20,H+40,fill=(186,134,88),line=LINE); p.line([(0,1215),(W,1215)],(160,110,70),8); p.d.chord(p._b([300,990,620,1230]),0,180,fill=WHITE,outline=LINE,width=6*K); p.oval(300,1070,620,1150,fill=(244,222,160),line=LINE)
    for k in range(4): p.arc([340+k*55,1082,410+k*55,1136],180,360,(252,246,220),8)
    p.limb([(560,1010),(600,1110),(700,1120)],(120,160,120),62); p.line([(640,1130),(500,940)],(140,80,50),12); p.line([(655,1120),(530,930)],(140,80,50),12); p.oval(610,1070,690,1150,fill=SKIN,line=LINE)
    bubble(p,90,420,640,640,"그때 그 돈,\n신청했어요?",76,(580,720)); return p
def s_shock(s):
    p=P((120,40,48)); 
    import math
    for k in range(24):
        a=k*math.pi/12; p.poly([(540,950),(540+1500*math.cos(a),950+1500*math.sin(a)),(540+1500*math.cos(a+.13),950+1500*math.sin(a+.13))],(140,52,58))
    body(p,540,950,BLUE,AP,h=1400,w=250); face(p,540,890,200,"shock",band=BAND); sweat(p,790,790); sweat(p,290,800)
    bubble(p,190,300,890,540,"180일 지나면\n못 받아요",88,(800,660),col=RED); return p
def s_calendar(s):
    p=P((236,228,212)); p.rect(130,320,950,1290,fill=WHITE,r=30,line=LINE); p.rect(130,320,950,490,fill=RED,r=30,line=LINE); p.text(540,338,"퇴원한 날부터",80,WHITE)
    for x in(300,780): p.rect(x-14,270,x+14,370,fill=(90,90,100),r=14,line=LINE,w=4)
    for r in range(5):
        for c in range(6):
            x=175+c*122; y=530+r*145; last=r*6+c
            p.rect(x,y,x+112,y+130,fill=(250,247,240),r=10,line=(206,200,190),w=4)
            if last<24: p.line([(x+28,y+36),(x+84,y+94)],(150,160,180),9); p.line([(x+84,y+36),(x+28,y+94)],(150,160,180),9)
    p.oval(330,690,750,1110,fill=GOLD,line=LINE,w=10); p.text(540,745,"오늘",70,NAVY); p.text(540,840,"170일째",98,RED); return p
def s_ten(s):
    p=P((16,24,46)); p.oval(90,360,990,1260,fill=(28,44,80)); p.oval(200,470,880,1150,fill=(44,68,112))
    body(p,540,780,BLUE,AP,h=1400,w=220); face(p,540,750,165,"shock",band=BAND)
    p.poly([(250,1060),(830,1060),(890,1310),(190,1310)],(70,78,100),LINE); p.oval(510,1160,570,1220,fill=(190,220,240))
    p.rect(320,300,760,450,fill=RED,r=74,line=LINE); p.text(540,312,"D-10",98,WHITE); return p
def s_answer(s):
    p=P(NAVY); p.oval(-100,830,1180,2110,fill=(28,56,104))
    p.text(540,250,s["name"],112,GOLD); p.text(540,405,s["sum"],84,WHITE); y=p.text(540,530,s["cond"],44,(206,216,234),1.35)
    body(p,540,960,BLUE,AP,h=1400,w=190); p.limb([(395,1180),(300,1090),(290,980)],BLUE,66); p.limb([(690,1180),(780,1090),(790,980)],BLUE,66); p.oval(246,900,330,984,fill=SKIN,line=LINE); p.oval(750,900,834,984,fill=SKIN,line=LINE)
    face(p,540,950,145,"smile",band=BAND)
    p.rect(210,1400,870,1510,fill=GOLD,r=55); p.text(540,1415,"프로필 링크 → 무료 확인",54,NAVY); return p
# ---- EP65 빵집 사장(잘못 보낸 돈)
MINT=(120,176,150); CREAM=(255,246,228); CRUST=(222,160,88)
def baker(p,x,y,r=135,mood="flat",h=520,w=175,look=0):
    body(p,x,y,CREAM,MINT,h=h,w=w); face(p,x,y,r,mood,look=look)
    p.rect(x-r*.82,y-r*1.02,x+r*.82,y-r*.56,fill=WHITE,r=14,line=LINE)
    for dx,q in((-.55,.5),(.55,.5),(0,.62)): p.oval(x+dx*r-q*r,y-r*1.02-q*r*1.25,x+dx*r+q*r,y-r*1.02+q*r*.35,fill=WHITE,line=LINE)
    p.rect(x-r*.78,y-r*1.06,x+r*.78,y-r*.62,fill=WHITE,r=10)
def bread(p,x,y,w=110):
    p.rect(x-w,y-w*.55,x+w,y+w*.45,fill=CRUST,r=w*.5,line=LINE)
    for k in(-1,0,1): p.line([(x+k*w*.45-10,y-w*.3),(x+k*w*.45+14,y+w*.02)],(176,112,56),9)
def phone(p,x0,y0,x1,y1,fill=WHITE):
    p.rect(x0,y0,x1,y1,fill=(30,30,38),r=60,line=LINE); p.rect(x0+26,y0+32,x1-26,y1-32,fill=fill,r=40)
def s_b_hook(s):
    p=P((54,24,36)); 
    import math
    for k in range(24):
        a=k*math.pi/12; p.poly([(700,1000),(700+1700*math.cos(a),1000+1700*math.sin(a)),(700+1700*math.cos(a+.13),1000+1700*math.sin(a+.13))],(74,32,46))
    baker(p,740,960,165,"shock",h=1400,w=215); sweat(p,950,880); sweat(p,965,1010)
    phone(p,80,690,520,1330); p.oval(240,750,360,870,fill=(80,170,120)); p.line([(272,812),(295,836),(334,786)],WHITE,14)
    p.text(300,890,"이체 완료",60,LINE); p.text(300,985,"320만 원",84,RED); p.text(300,1115,"받는 분",40,(120,126,140)); p.text(300,1170,"모르는 이름",56,LINE)
    p.limb([(600,1330),(560,1260),(500,1200)],CREAM,70); p.oval(450,1140,545,1235,fill=SKIN,line=LINE); return p
def s_b_shop(s):
    p=P((214,234,228)); floor(p,1240,(190,206,196)); p.rect(110,440,970,1240,fill=(250,238,214),line=LINE); p.rect(230,330,850,470,fill=(110,70,50),r=18,line=LINE); p.text(540,342,"동네 빵집",84,CREAM)
    for k in range(8):
        x=90+k*112.5; c=MINT if k%2==0 else WHITE; p.rect(x,490,x+112.5,610,fill=c,line=LINE,w=5); p.d.pieslice(p._b([x,555,x+112.5,665]),0,180,fill=c,outline=LINE,width=5*K)
    p.rect(150,710,420,1080,fill=(255,250,232),r=8,line=LINE)
    for y in(810,920,1030): bread(p,285,y,86); p.line([(152,y+42),(418,y+42)],(150,104,70),8)
    p.rect(740,710,930,1240,fill=(150,104,70),r=8,line=LINE); p.rect(768,750,902,960,fill=(176,214,230),r=6,line=LINE)
    baker(p,580,850,130,"smile",h=440); p.limb([(435,1080),(450,1160),(560,1150)],CREAM,60); p.limb([(725,1080),(710,1160),(600,1150)],CREAM,60); bread(p,580,1130,95); return p
def s_b_dough(s):
    p=P((50,54,84)); floor(p,1330,(70,70,96)); p.oval(110,330,310,530,fill=(240,236,224),line=LINE); p.line([(210,430),(270,480)],LINE,10); p.line([(210,430),(210,355)],LINE,7); p.text(210,545,"새벽 4시",56,GOLD)
    p.rect(620,330,960,600,fill=(24,30,58),r=10,line=LINE); p.oval(830,370,900,440,fill=(250,236,180)); p.line([(790,330),(790,600)],LINE,6)
    baker(p,560,790,140,"tired",h=480)
    p.rect(-20,1170,W+20,1340,fill=(196,150,104),line=LINE); p.oval(330,1050,700,1230,fill=(250,236,206),line=LINE); p.limb([(420,1000),(390,1090),(440,1130)],CREAM,66); p.oval(400,1090,490,1170,fill=SKIN,line=LINE)
    p.limb([(700,1000),(800,1080),(820,1010)],CREAM,66); phone(p,760,820,930,1080,(210,240,226)); p.text(845,900,"송금",54,(40,120,90)); p.oval(800,1020,890,1105,fill=SKIN,line=LINE)
    p.rect(70,940,270,1200,fill=(240,232,214),r=20,line=LINE); p.text(170,1030,"밀가루",54,(120,80,50)); return p
def s_b_send(s):
    p=P((198,224,214)); phone(p,210,330,870,1330); p.text(540,410,"이체하기",60,LINE); p.line([(270,510),(810,510)],(220,224,230),6)
    p.text(540,560,"밀가루 · 버터 대금",56,(110,118,135)); p.text(540,670,"3,200,000원",86,NAVY); p.rect(290,850,790,960,fill=(240,243,247),r=24); p.text(540,868,"한 달 재료값",56,(90,98,116))
    p.rect(290,1090,790,1220,fill=(60,150,110),r=40); p.text(540,1108,"보내기",68,WHITE)
    p.limb([(1060,1500),(900,1330),(760,1220)],SKIN,84); p.oval(712,1160,800,1248,fill=SKIN,line=LINE); return p
def s_b_call(s):
    p=P((250,226,196)); floor(p,1250,(214,180,146)); baker(p,540,880,160,"shock",h=1400,w=205)
    p.limb([(720,1160),(820,1080),(720,950)],CREAM,70); p.rect(676,810,750,1010,fill=(30,30,38),r=22,line=LINE); p.oval(690,900,780,985,fill=SKIN,line=LINE); sweat(p,330,800)
    bubble(p,130,330,950,590,"사장님, 아직\n입금 안 하셨는데요?",76,(740,700)); return p
def s_b_digit(s):
    p=P((120,40,48)); 
    for q,(y,t,c,l) in enumerate(((430,"맞는 계좌",(60,150,110),"7"),(850,"보낸 계좌",RED,"1"))):
        p.rect(90,y,990,y+340,fill=WHITE,r=40,line=LINE); p.rect(130,y+36,440,y+120,fill=c,r=40); p.text(285,y+44,t,52,WHITE)
        for k,ch in enumerate("123-●●-4●●"+l):
            x=160+k*76; col=LINE
            if k==10: p.rect(x-42,y+150,x+42,y+290,fill=GOLD,r=16,line=RED if q else LINE,w=8); col=c
            if ch=="●": p.oval(x-18,y+204,x+18,y+240,fill=(170,176,190))
            else: p.text(x,y+150,ch,92,col)
    p.poly([(905,1290),(935,1230),(965,1290)],GOLD,LINE); return p
def s_b_bank(s):
    p=P((208,220,238)); p.rect(0,330,W,420,fill=(70,100,160)); p.text(540,338,"은행 창구",62,WHITE)
    body(p,690,760,(70,90,140),h=560); face(p,690,760,135,"worry",hair="long",look=-10); p.poly([(650,925),(730,925),(690,1000)],WHITE,LINE,5)
    p.rect(-20,1130,W+20,H+40,fill=(232,236,244),line=LINE); p.line([(0,1195),(W,1195)],(170,180,200),8)
    p.rect(130,1010,400,1130,fill=(60,66,84),r=12,line=LINE); p.limb([(560,1010),(520,1090),(440,1100)],(70,90,140),60); p.oval(400,1060,480,1140,fill=SKIN,line=LINE)
    bubble(p,70,470,600,740,"받은 분이\n연락을 안 받아요",64,(570,810)); return p
def s_b_wall(s):
    p=P((58,64,92)); floor(p,1250,(44,48,72)); p.rect(170,380,910,900,fill=(84,92,124),r=20,line=LINE); p.rect(210,420,870,860,fill=(150,156,172),r=12,line=LINE)
    p.oval(400,500,680,780,fill=(196,202,214),line=LINE,w=10); 
    import math
    for k in range(8): a=k*math.pi/4; p.line([(540,640),(540+118*math.cos(a),640+118*math.sin(a))],(110,116,134),12)
    p.oval(500,600,580,680,fill=(110,116,134),line=LINE); p.rect(255,600,370,700,fill=RED,r=14,line=LINE); p.text(312,614,"잠김",46,WHITE)
    baker(p,540,1090,125,"pain",h=1400,w=170); sweat(p,720,1030); return p
def s_b_twice(s):
    p=P((236,224,206)); floor(p,1250,(206,188,164))
    for k,(y,t) in enumerate(((380,"잘못 보낸 돈"),(610,"다시 보낸 돈"))):
        p.rect(110,y,970,y+190,fill=WHITE,r=30,line=LINE); p.text(350,y+58,t,56,LINE); p.text(745,y+46,"-320만 원",76,RED)
    baker(p,540,1010,135,"tired",h=1400,w=185); sweat(p,715,930)
    p.poly([(250,1180),(470,1180),(450,1330),(270,1330)],(150,100,64),LINE); p.poly([(830,1180),(610,1180),(630,1330),(810,1330)],(150,100,64),LINE); return p
def s_b_neighbor(s):
    p=P((250,228,190)); floor(p,1250,(214,186,146)); body(p,310,830,(226,130,90),h=430); face(p,310,830,130,"flat",hair="long",look=12)
    baker(p,780,850,130,"worry",h=410); p.limb([(440,1040),(530,1100),(590,1010)],(226,130,90),60); p.oval(548,950,628,1030,fill=SKIN,line=LINE)
    p.text(850,345,"11개월 뒤",58,(150,90,50)); bubble(p,70,430,790,650,"그 돈, 1년 지나면\n신청도 못 해요",72,(330,690)); return p
def s_b_cal(s):
    p=P((236,228,212)); p.rect(130,320,950,1245,fill=WHITE,r=30,line=LINE); p.rect(130,320,950,490,fill=RED,r=30,line=LINE); p.text(540,342,"잘못 보낸 날부터",76,WHITE)
    for x in(300,780): p.rect(x-14,270,x+14,370,fill=(90,90,100),r=14,line=LINE,w=4)
    for r in range(3):
        for c in range(4):
            x=165+c*190; y=520+r*236; k=r*4+c; on=k<11
            p.rect(x,y,x+176,y+222,fill=(250,247,240) if on else GOLD,r=16,line=(206,200,190) if on else LINE,w=5); p.text(x+88,y+14,f"{k+1}달",50,(150,150,160) if on else NAVY)
            if on: p.line([(x+48,y+104),(x+128,y+190)],(170,178,196),11); p.line([(x+128,y+104),(x+48,y+190)],(170,178,196),11)
            else: p.text(x+88,y+86,"3주\n남음",54,RED,1.15)
    return p
def s_b_hope(s):
    p=P((16,24,46)); p.oval(90,400,990,1300,fill=(28,44,80)); p.oval(200,510,880,1190,fill=(44,68,112)); baker(p,540,880,165,"shock",h=1400,w=215)
    p.rect(200,330,880,490,fill=GOLD,r=76,line=LINE); p.text(540,352,"돌려받게 도와준다?",72,NAVY)
    p.poly([(250,1180),(830,1180),(890,1340),(190,1340)],(70,78,100),LINE); p.oval(510,1230,570,1290,fill=(190,220,240)); return p
def s_b_answer(s):
    p=P(NAVY); p.oval(-100,830,1180,2110,fill=(28,56,104)); p.text(540,240,s["name"],112,GOLD); p.text(540,400,s["sum"],72,WHITE); y=p.text(540,515,s["cond"],46,(206,216,234),1.35)
    baker(p,540,1010,140,"smile",h=1400,w=190); p.limb([(395,1230),(300,1140),(290,1030)],CREAM,66); p.limb([(690,1230),(780,1140),(790,1030)],CREAM,66); p.oval(246,950,330,1034,fill=SKIN,line=LINE); p.oval(750,950,834,1034,fill=SKIN,line=LINE)
    p.rect(210,1400,870,1510,fill=GOLD,r=55); p.text(540,1415,"프로필 링크 → 무료 확인",54,NAVY); return p
SC={k[2:]:v for k,v in list(globals().items()) if k.startswith("s_")}
def toon(s,i=0,n=0): return SC[s["scene"]](s).im
