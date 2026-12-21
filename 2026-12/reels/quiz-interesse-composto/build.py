from PIL import Image, ImageDraw, ImageFont
import os, subprocess, math, shutil
W,H,FPS=1080,1920,15
FD="/usr/share/fonts/truetype/google-fonts/"
def F(n,s): return ImageFont.truetype(FD+f"Poppins-{n}.ttf",s)
NAVY1,NAVY2=(11,21,48),(19,41,107)
GREEN,RED,GOLD,WHITE,GREY=(34,197,94),(248,113,113),(250,204,21),(255,255,255),(160,174,200)
bg=Image.new("RGB",(W,H))
d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(NAVY1[i]+(NAVY2[i]-NAVY1[i])*t) for i in range(3)))
def base():
    im=bg.copy(); d=ImageDraw.Draw(im)
    f=F("Bold",34); t="PILLOLE DI WALL STREET"; w=d.textlength(t,font=f)
    d.rounded_rectangle([(W-w)/2-30,90,(W+w)/2+30,160],radius=35,fill=GREEN)
    d.text((W/2,125),t,font=f,fill=(11,21,48),anchor="mm")
    return im,d
def ctext(d,y,t,size,fill=WHITE,font="Bold"):
    d.text((W/2,y),t,font=F(font,size),fill=fill,anchor="mm")
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def card(d,y,label,text,col,alpha=1,hl=False,dim=False):
    c=tuple(int(v*alpha+ (15)*(1-alpha)) for v in col)
    fill=(24,44,100) if not hl else (20,83,45)
    if dim: fill=(18,30,70)
    d.rounded_rectangle([90,y,W-90,y+190],radius=40,fill=fill,outline=c,width=6)
    d.ellipse([130,y+45,230,y+145],fill=c)
    d.text((180,y+95),label,font=F("Bold",64),fill=(11,21,48),anchor="mm")
    d.text((280,y+95),text,font=F("Bold",70),fill=WHITE if not dim else GREY,anchor="lm")
frames=[]
def add(im,sec):
    for _ in range(max(1,round(sec*FPS))): frames.append(im)
# 1 hook (0-3s) animated build
for i in range(int(3*FPS)):
    t=i/FPS; im,d=base()
    ctext(d,420,"200 € AL MESE",110,GOLD)
    if t>0.5: ctext(d,570,"per 20 anni",80)
    if t>1.2:
        ctext(d,780,"Rendimento ipotetico",58,GREY,"Medium"); ctext(d,860,"5% l'anno",100,GREEN)
    if t>2.0: ctext(d,1100,"Quanto hai alla fine?",78)
    frames.append(im)
opts=[("A","48.000 €"),("B","82.200 €"),("C","120.000 €")]
# 2 answers enter one by one (3s) then countdown 5s
for i in range(int(3*FPS)):
    t=i/FPS; im,d=base()
    ctext(d,330,"Quanto hai alla fine?",76)
    ctext(d,430,"200 €/mese · 20 anni · 5% ipotetico",44,GREY,"Medium")
    for k,(l,tx) in enumerate(opts):
        a=ease((t-0.5*k)/0.5)
        if a>0: card(d,600+k*260+int((1-a)*120),l,tx,GOLD,a)
    frames.append(im)
for n in [5,4,3,2,1]:
    for j in range(FPS):
        t=j/FPS; im,d=base()
        ctext(d,330,"Quanto hai alla fine?",76)
        ctext(d,430,"200 €/mese · 20 anni · 5% ipotetico",44,GREY,"Medium")
        for k,(l,tx) in enumerate(opts): card(d,600+k*260,l,tx,GOLD)
        s=1.6-0.6*ease(t/0.35)
        sz=int(260*s)
        ctext(d,1500,str(n),sz,GOLD if n>2 else RED)
        d.arc([W/2-210,1290,W/2+210,1710],-90,-90+360*(1-t),fill=(60,80,140),width=10)
        frames.append(im)
# 3 reveal (4s)
for i in range(int(4*FPS)):
    t=i/FPS; im,d=base()
    ctext(d,330,"Risposta B",90,GREEN)
    for k,(l,tx) in enumerate(opts):
        card(d,520+k*230,l,tx,GREEN if k==1 else GREY,hl=(k==1),dim=(k!=1))
    d.rounded_rectangle([90,1270,W-90,1760],radius=40,fill=(15,28,70),outline=GOLD,width=4)
    ctext(d,1340,"82.207 € totali",84,GREEN)
    # bar versati vs interessi
    bw=W-260; x0=130; y0=1430
    p=ease((t-0.3)/1.0)
    ver=48000/82207
    d.rounded_rectangle([x0,y0,x0+bw,y0+60],radius=30,fill=(30,50,110))
    d.rounded_rectangle([x0,y0,x0+int(bw*ver*p),y0+60],radius=30,fill=GOLD)
    if p>0.99:
        d.rounded_rectangle([x0+int(bw*ver),y0,x0+bw,y0+60],radius=30,fill=GREEN)
        d.rectangle([x0+int(bw*ver),y0,x0+int(bw*ver)+40,y0+60],fill=GREEN)
    if t>1.0:
        d.text((x0,y0+105),"48.000 € versati",font=F("Bold",46),fill=GOLD,anchor="lm")
        d.text((x0+bw,y0+105),"34.207 € interessi",font=F("Bold",46),fill=GREEN,anchor="rm")
    if t>2.2: ctext(d,1640,"Il tempo lavora quanto i soldi.",50,WHITE,"Medium")
    frames.append(im)
# 4 outro 2s
for i in range(int(2*FPS)):
    im,d=base()
    ctext(d,700,"E se parti 10 anni dopo?",84,GOLD)
    ctext(d,860,"Il conto cambia parecchio.",56,WHITE,"Medium")
    ctext(d,1100,"Esempio ipotetico, tasse escluse.",40,GREY,"Medium")
    ctext(d,1170,"Contenuto educativo, non è consulenza finanziaria.",34,GREY,"Medium")
    frames.append(im)
shutil.rmtree("fr",ignore_errors=True); os.makedirs("fr")
for i,f in enumerate(frames): f.save(f"fr/{i:04d}.png")
dur=len(frames)/FPS; print("dur",dur)
# audio: tick per countdown second (starts at 3+3=6s), chime at 11s, whoosh cards
cd0=6.0; rev=11.0
ins=[]; fl=[]
tick="sine=frequency=880:duration=0.12"
inputs=[]; delays=[]
for n in range(5):
    inputs+=["-f","lavfi","-i",tick]; delays.append(int((cd0+n)*1000))
inputs+=["-f","lavfi","-i","sine=frequency=1320:duration=0.6"]; delays.append(int(rev*1000))
for k in range(3):
    inputs+=["-f","lavfi","-i","sine=frequency=520:duration=0.1"]; delays.append(int((3+0.5*k)*1000))
parts="".join(f"[{i}]adelay={dl}|{dl},volume=0.5[a{i}];" for i,dl in enumerate(delays))
mix="".join(f"[a{i}]" for i in range(len(delays)))+f"amix=inputs={len(delays)}:normalize=0,apad,atrim=0:{dur}[aout]"
subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",parts+mix,"-map","[aout]","audio.wav"],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","fr/%04d.png","-i","audio.wav","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-shortest","quiz_interesse_composto.mp4"],check=True)
shutil.rmtree("fr"); os.remove("audio.wav")
