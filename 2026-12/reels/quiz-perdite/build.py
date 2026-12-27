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

# Q6 certezza, rischio e perdite. Kahneman e Tversky, "Prospect Theory", Econometrica 47(2), 1979, problemi 3 e 3'
SURE,BIG,PR=3000,4000,0.8
EV=BIG*PR
assert EV==3200 and EV>SURE and -EV<-SURE and (8*BIG+2*0)/10==EV
N1,N2=80,92   # % che scelse il certo (guadagni) e il rischio (perdite), N=95
def assume(d,t="Scelte ipotetiche, non soldi veri"):
    ctext(d,1810,t,34,GREY,"Medium")
def pie(d,cx,cy,r,col,label):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(60,80,140))
    d.pieslice([cx-r,cy-r,cx+r,cy+r],-90,-90+360*PR,fill=col)
    d.ellipse([cx-r*0.55,cy-r*0.55,cx+r*0.55,cy+r*0.55],fill=(15,30,75))
    d.text((cx,cy),label,font=F("Bold",72),fill=WHITE,anchor="mm")
def coins(d,cx,base_y,n,col):
    for k in range(n):
        y=base_y-k*34
        d.ellipse([cx-110,y-30,cx+110,y+30],fill=col,outline=(11,21,48),width=5)
def scene(sec,fn):
    for i in range(int(round(sec*FPS))):
        t=i/FPS; im,d=base(); fn(d,t); frames.append(im)
# 1 gancio
def s1(d,t):
    ctext(d,330,"QUIZ",110,GOLD)
    ctext(d,520,"3.000 €",190,GREEN); ctext(d,680,"sicuri",90)
    coins(d,540,1150,min(9,1+int(t*9)),GREEN); assume(d)
scene(1.8,s1)
def s2(d,t):
    ctext(d,330,"oppure",90,GREY)
    ctext(d,520,"80%",190,GOLD); ctext(d,690,"di vincerne 4.000 €",80)
    if t>0.7: pie(d,540,1130,int(260*ease((t-0.7)/0.4))+1,GOLD,"4.000" if t>1.1 else "")
    if t>1.5: ctext(d,1480,"20%: zero",72,RED)
    assume(d)
scene(2.4,s2)
opts=[("A","3.000 sicuri"),("B","80% di 4.000"),("C","Sono uguali")]
def q(d):
    ctext(d,310,"Quale vale di più,",80); ctext(d,410,"in media?",80,GOLD); assume(d)
def s3(d,t):
    q(d)
    for k,(l,tx) in enumerate(opts):
        a=ease((t-0.45*k)/0.45)
        if a>0: card(d,580+k*250+int((1-a)*120),l,tx,GOLD,a)
scene(1.8,s3)
for n in [4,3,2,1]:
    def s4(d,t,n=n):
        q(d)
        for k,(l,tx) in enumerate(opts): card(d,580+k*250,l,tx,GOLD)
        ctext(d,1520,str(n),int(240*(1.6-0.6*ease(t/0.35))),GOLD if n>2 else RED)
        d.arc([W/2-190,1330,W/2+190,1710],-90,-90+360*(1-t),fill=(60,80,140),width=10)
    scene(1.0,s4)
# 3 rivelazione: 10 giocate
def s5(d,t):
    ctext(d,300,"Risposta B",100,GREEN)
    ctext(d,430,"Immagina di giocarla 10 volte",52,GREY,"Medium")
    n=min(10,int(t/0.25)+1)
    for k in range(n):
        x=100+(k%5)*180; y=560+(k//5)*220
        win=k<8
        d.rounded_rectangle([x,y,x+160,y+180],radius=26,fill=GREEN if win else RED)
        d.text((x+80,y+90),"4.000" if win else "0",font=F("Bold",44),fill=(11,21,48),anchor="mm")
    if t>2.7: ctext(d,1100,"8 x 4.000 = 32.000",72)
    if t>3.7: ctext(d,1220,"32.000 : 10 = 3.200 €",80,GOLD)
    if t>4.7: ctext(d,1400,"3.200 batte 3.000",72,GREEN)
    assume(d)
scene(6.0,s5)
def pctbar(d,y,label,val,col,p):
    d.text((100,y),label,font=F("Bold",52),fill=WHITE,anchor="ls")
    d.rounded_rectangle([100,y+25,980,y+135],radius=28,fill=(24,44,100))
    w=max(60,int(880*val/100*p))
    d.rounded_rectangle([100,y+25,100+w,y+135],radius=28,fill=col)
    d.text((540,y+80),f"{int(round(val*p))}%",font=F("Bold",70),fill=WHITE,anchor="mm")
SRC="Kahneman e Tversky, 1979 (cifre in lire israeliane)"
def s6(d,t):
    ctext(d,360,"Eppure 8 su 10",84); ctext(d,470,"hanno scelto A",100,GOLD)
    p=ease((t-0.3)/1.2)
    pctbar(d,760,"Il certo (3.000)",N1,GOLD,p)
    pctbar(d,1050,"Il rischio (80% di 4.000)",100-N1,GREY,p)
    if t>2.0: ctext(d,1450,"Il sicuro vince, anche se vale meno",48,GREY,"Medium")
    assume(d,SRC)
scene(3.6,s6)
def s7(d,t):
    ctext(d,360,"Ora al contrario.",100,RED)
    if t>0.7: ctext(d,620,"Perdi 3.000",110); ctext(d,740,"di sicuro",70,GREY,"Medium")
    if t>1.8: ctext(d,960,"oppure",70,GREY,"Medium")
    if t>2.3:
        ctext(d,1140,"80% di perderne",80); ctext(d,1260,"4.000",150,RED)
    if t>3.4: ctext(d,1430,"20% di non perdere nulla",56,GREEN)
    assume(d,SRC)
scene(4.8,s7)
def s8(d,t):
    ctext(d,360,"Qui si rischia.",100,GOLD)
    p=ease((t-0.2)/1.2)
    pctbar(d,620,"Il rischio (80% di -4.000)",N2,RED,p)
    pctbar(d,900,"La perdita certa (-3.000)",100-N2,GREY,p)
    if t>1.9: ctext(d,1260,"In media: -3.200 €",84,RED)
    if t>3.0: ctext(d,1390,"Peggio di -3.000 €",64)
    assume(d,SRC)
scene(4.4,s8)
def s9(d,t):
    ctext(d,560,"Quando vinciamo",72); ctext(d,660,"evitiamo il rischio.",72,GREEN)
    if t>1.4: ctext(d,900,"Quando perdiamo",72); ctext(d,1000,"lo cerchiamo.",72,RED)
    if t>2.8:
        ctext(d,1260,"E tu, con un titolo in rosso,",56,GOLD); ctext(d,1345,"cosa fai?",72,GOLD)
    ctext(d,1600,"Kahneman e Tversky, Econometrica 47(2), 1979",30,GREY,"Medium")
    ctext(d,1660,"Contenuto educativo, non è consulenza finanziaria.",34,GREY,"Medium")
scene(5.0,s9)
shutil.rmtree("fr",ignore_errors=True); os.makedirs("fr")
for i,f in enumerate(frames): f.save(f"fr/{i:04d}.png")
dur=len(frames)/FPS; print("dur",dur)
# effetti sonori sui cambi
ev=[(0,520,.1),(1.8,520,.1),(2.5,660,.15),(3.3,440,.15)]
ev+=[(4.2+0.45*k,520,.1) for k in range(3)]
ev+=[(6.0+n,880,.12) for n in range(4)]
ev+=[(10,1320,.6)]+[(10+0.25*k,620 if k<8 else 300,.06) for k in range(10)]
ev+=[(12.7,660,.15),(13.7,880,.2),(14.7,990,.4),(16,520,.1),(18,440,.15),(19.6,300,.3),(20.3,520,.1),(21.9,300,.2),(23,520,.1),(24.4,440,.3),(26.3,300,.3),(27.4,520,.1),(28.8,660,.15),(30.2,440,.2),(31.6,990,.3)]
inputs=[]
for _,fq,du in ev: inputs+=["-f","lavfi","-i",f"sine=frequency={fq}:duration={du}"]
parts="".join(f"[{i}]adelay={int(s*1000)}|{int(s*1000)},volume=0.5[a{i}];" for i,(s,_,_) in enumerate(ev))
mix="".join(f"[a{i}]" for i in range(len(ev)))+f"amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur}[aout]"
subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",parts+mix,"-map","[aout]","audio.wav"],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","fr/%04d.png","-i","audio.wav","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-shortest","quiz_perdite.mp4"],check=True)
shutil.rmtree("fr"); os.remove("audio.wav")
