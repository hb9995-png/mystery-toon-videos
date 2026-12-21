"""글자 전용 릴스(1080x1920): python3 nation/tools/type_reel.py ep.json out.mp4 [seed]
그림·아이콘 없이 큰 글씨, 단색 배경, 형광 박스, 밑줄만 쓴다. 첫 장은 0초부터 글자가 다 보인다.
배경음악은 townreport/tools/bgm.py 의 오리지널 음악(목소리 없음)."""
import json, sys, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
F=lambda s: ImageFont.truetype(FB,s,index=1)
NAVY=(18,38,74); GOLD=(244,185,66); IVORY=(250,247,240); RED=(226,74,60); GRAY=(96,104,122); WHITE=(255,255,255); PALE=(205,213,228)
data=json.load(open(sys.argv[1])); out=sys.argv[2]; seed=sys.argv[3] if len(sys.argv)>3 else "7"
M=dict(measure=ImageDraw.Draw(Image.new("RGB",(8,8))))["measure"]
def rows(s):
    """(글자, 크기, 글자색, 형광 박스색, 다음 줄까지 여백, 등장 묶음)"""
    t=s["type"]; r=[]
    def add(txt,size,col,box=None,gap=26,g=0):
        L=txt.split("\n")
        for k,l in enumerate(L): r.append((l,size,col,box,gap if k==len(L)-1 else int(size*.28),g))
    if t=="hook":
        a,b=s["title"].split("\n"); add(a,s.get("size",104),WHITE,None,44); add(b,s.get("size",104),NAVY,GOLD)
    elif t=="info":
        add(s["title"],72,NAVY,GOLD,80,0); add(s["body"],98,NAVY,None,0,1)
    elif t=="warn":
        add(s["quote"],96,RED,None,90,0); add(s["fact"],76,NAVY,GOLD,100,1)
        if s.get("note"): add(s["note"],58,GRAY,None,0,2)
    elif t=="list":
        add(s["title"],92,NAVY,GOLD,90,0)
        for k,(h,b) in enumerate(s["items"],1): add(h,54,GRAY,None,16,k); add(b,78,NAVY,None,64,k)
    elif t=="cta":
        add(s["title"],100,WHITE,None,60,0); add(s["sub"],62,PALE,None,90,0); add(s["button"],68,NAVY,GOLD,90,0); add(s["foot"],48,PALE,None,0,0)
    return r
def frame(s,t):
    dark=s["type"] in("hook","cta"); im=Image.new("RGB",(W,H),NAVY if dark else IVORY); d=ImageDraw.Draw(im); r=rows(s)
    bh=lambda x: x[1]+(48 if x[3] else 0)
    y=(H-sum(bh(x)+x[4] for x in r)+r[-1][4])//2-60
    # 첫 장만 글자가 아주 조금 커진다. 나머지는 묶음별로 옆에서 밀려 들어온다
    z=1+.05*min(1,t/2) if s["type"]=="hook" else 1
    for txt,size,col,box,gap,g in r:
        f=F(size); w=M.textlength(txt,font=f); assert w<=W-90,(txt,w)
        p=1 if s["type"]=="hook" else max(0,min(1,(t-g*.28)/.22)); e=1-(1-p)**3
        if p>0 or g==0:
            x=(W-w)/2+(1-e)*160
            if box: d.rounded_rectangle([x-30,y,x+w+30,y+size+48],14,fill=box); d.text((x,y+size/2+24),txt,font=f,fill=col,anchor="lm")
            else: d.text((x,y+size/2),txt,font=f,fill=col,anchor="lm")
        y+=size+(48 if box else 0)+gap
    if z>1:
        w2,h2=W/z,H/z; im=im.transform((W,H),Image.AFFINE,(1/z,0,(W-w2)/2,0,1/z,(H-h2)/2),Image.BICUBIC)
    return im
durs=[2.0]+[2.6]*(len(data)-2)+[3.0]; durs[-2]=3.0; durs[-3]=2.8; total=round(sum(durs),2)
tmp=tempfile.mkdtemp(); wav=tmp+"/bgm.wav"
bgm=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../townreport/tools/bgm.py")
subprocess.run(["python3",bgm,wav,str(total+1),seed],check=True)
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",wav,
 "-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-af",f"afade=t=out:st={total-1.5}:d=1.5","-t",str(total),"-movflags","+faststart",out],stdin=subprocess.PIPE)
for s,dur in zip(data,durs):
    n=round(dur*FPS); last=None
    for i in range(n):
        t=i/FPS
        if s["type"]=="hook" or t<1.4 or last is None: last=frame(s,t).tobytes()
        p.stdin.write(last)
p.stdin.close(); assert p.wait()==0; print(out,total)
