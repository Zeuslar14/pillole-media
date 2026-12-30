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

# Q3 reset giornaliero ETF a leva 2x. Fonti: SEC/FINRA Investor Alert (29/8/2023); justETF (9/3/2026)
def path(moves,lev):
    v=100.0
    for m in moves: v*=1+lev*m
    return v
IDX=path([.1,-.1],1); ETF=path([.1,-.1],2)
I10=path([.1,-.1]*10,1); E10=path([.1,-.1]*10,2)
IU=path([.1,.1],1); EU=path([.1,.1],2)
assert round(IDX,6)==99 and round(ETF,6)==96 and round(I10)==90 and round(E10)==66 and round(IU)==121 and round(EU)==144
def scene(sec,fn):
    for i in range(int(round(sec*FPS))):
        t=i/FPS; im,d=base(); fn(d,t); frames.append(im)
def foot(d,t="Esempio ipotetico, senza costi"):
    ctext(d,1810,t,34,GREY,"Medium")
def bar(d,cx,val,col,label,p=1,maxv=150,show=None):
    base_y=1420; h=int(700*val/maxv*p)
    d.rounded_rectangle([cx-140,base_y-h,cx+140,base_y],radius=30,fill=col)
    d.text((cx,base_y-h-55),show or f"{int(round(val))} €",font=F("Bold",80),fill=WHITE,anchor="mm")
    d.text((cx,base_y+60),label,font=F("Bold",46),fill=col,anchor="mm")
def s1(d,t):
    ctext(d,340,"QUIZ",110,GOLD)
    ctext(d,600,"+10%",230,GREEN)
    if t>0.8: ctext(d,880,"poi",80,GREY,"Medium")
    if t>1.3: ctext(d,1140,"-10%",230,RED)
    foot(d)
scene(2.6,s1)
def s2(d,t):
    ctext(d,340,"Metti 100 € in un",70)
    ctext(d,470,"ETF a leva 2x",120,GOLD)
    if t>0.9: ctext(d,720,"Ogni giorno fa il doppio",62); ctext(d,810,"dell'indice",62)
    if t>2.0: ctext(d,1050,"Giorno 1:  +10%",80,GREEN)
    if t>2.6: ctext(d,1190,"Giorno 2:  -10%",80,RED)
    foot(d)
scene(4.0,s2)
opts=[("A","100 €"),("B","98 €"),("C","96 €")]
def q(d):
    ctext(d,320,"Quanto ti resta?",90); ctext(d,430,"l'indice fa +10%, poi -10%",48,GREY,"Medium"); foot(d)
def s3(d,t):
    q(d)
    for k,(l,tx) in enumerate(opts):
        a=ease((t-0.4*k)/0.4)
        if a>0: card(d,580+k*250+int((1-a)*120),l,tx,GOLD,a)
scene(1.8,s3)
for n in [4,3,2,1]:
    def s4(d,t,n=n):
        q(d)
        for k,(l,tx) in enumerate(opts): card(d,580+k*250,l,tx,GOLD)
        ctext(d,1520,str(n),int(240*(1.6-0.6*ease(t/0.35))),GOLD if n>2 else RED)
        d.arc([W/2-190,1330,W/2+190,1710],-90,-90+360*(1-t),fill=(60,80,140),width=10)
    scene(1.0,s4)
def s5(d,t):
    ctext(d,300,"Risposta C",110,GREEN); ctext(d,420,"Giorno 1",64,GREY,"Medium")
    p=ease(t/0.8)
    bar(d,330,100+10*p,GREY,"Indice"); bar(d,750,100+20*p,GOLD,"ETF 2x")
    foot(d)
scene(2.0,s5)
def s6(d,t):
    ctext(d,300,"Risposta C",110,GREEN); ctext(d,420,"Giorno 2",64,RED)
    p=ease(t/1.0)
    bar(d,330,110-11*p,GREY,"Indice"); bar(d,750,120-24*p,GOLD,"ETF 2x")
    if t>1.6: ctext(d,1600,"Indice -1%.  Leva -4%.",72,RED)
    foot(d)
scene(3.6,s6)
def s7(d,t):
    ctext(d,340,"Perché non -2%?",96,GOLD)
    if t>0.6: ctext(d,600,"Il -20% non si calcola su 100",54)
    if t>1.8: ctext(d,740,"ma su 120",120,RED)
    if t>3.0: ctext(d,980,"120 - 24 = 96",100)
    if t>4.2: ctext(d,1200,"La leva si azzera e riparte",54,GREY,"Medium"); ctext(d,1280,"ogni giorno",54,GREY,"Medium")
    foot(d)
scene(5.6,s7)
def s8(d,t):
    ctext(d,310,"E se si ripete",80); ctext(d,420,"10 volte?",100,RED)
    n=min(10,int(t/0.25)+1)
    moves=[.1,-.1]*n
    bar(d,330,path(moves,1),GREY,"Indice"); bar(d,750,path(moves,2),GOLD,"ETF 2x")
    ctext(d,1580,f"giro {n} di 10",56,GREY,"Medium")
    foot(d)
scene(4.4,s8)
def s9(d,t):
    ctext(d,330,"Se invece sale e basta?",70)
    ctext(d,440,"+10%, poi +10%",90,GREEN)
    p=ease((t-0.4)/1.0)
    if p>0: bar(d,330,IU*p,GREY,"Indice"); bar(d,750,EU*p,GOLD,"ETF 2x")
    if t>1.9: ctext(d,1600,"Più del doppio: +44% contro +21%",52,GREEN)
    foot(d)
scene(3.8,s9)
def s10(d,t):
    ctext(d,560,"La leva 2x vale",90)
    ctext(d,690,"per un giorno.",90,GOLD)
    if t>1.3: ctext(d,900,"Dopo, conta la strada",64); ctext(d,990,"che fa il prezzo.",64)
    if t>2.6: ctext(d,1250,"Tu cosa avevi risposto?",72,GOLD)
    ctext(d,1600,"Fonti: SEC/FINRA (29/8/2023), justETF (9/3/2026)",30,GREY,"Medium")
    ctext(d,1660,"Contenuto educativo, non è consulenza finanziaria.",34,GREY,"Medium")
scene(4.6,s10)
shutil.rmtree("fr",ignore_errors=True); os.makedirs("fr")
for i,f in enumerate(frames): f.save(f"fr/{i:04d}.png")
dur=len(frames)/FPS; print("dur",dur)
# effetti sonori sui cambi
ev=[(0,520,.1),(1.3,300,.15),(2.6,520,.1),(3.5,440,.1),(4.6,660,.1),(5.2,330,.1)]
ev+=[(6.6+0.4*k,520,.1) for k in range(3)]
ev+=[(8.4+n,880,.12) for n in range(4)]
t5=12.4; t6=t5+2.0; t7=t6+3.6; t8=t7+5.6; t9=t8+4.4; t10=t9+3.8
ev+=[(t5,1320,.5),(t6,300,.3),(t6+1.6,220,.3),(t7,520,.1),(t7+1.8,300,.2),(t7+3,660,.2),(t7+4.2,520,.1)]
ev+=[(t8+0.25*k,620-30*k,.07) for k in range(10)]
ev+=[(t9,520,.1),(t9+1.9,990,.3),(t10,660,.15),(t10+1.3,520,.1),(t10+2.6,880,.3)]
inputs=[]
for _,fq,du in ev: inputs+=["-f","lavfi","-i",f"sine=frequency={fq}:duration={du}"]
parts="".join(f"[{i}]adelay={int(s*1000)}|{int(s*1000)},volume=0.5[a{i}];" for i,(s,_,_) in enumerate(ev))
mix="".join(f"[a{i}]" for i in range(len(ev)))+f"amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur}[aout]"
subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",parts+mix,"-map","[aout]","audio.wav"],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","fr/%04d.png","-i","audio.wav","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-shortest","quiz_leva_reset.mp4"],check=True)
shutil.rmtree("fr"); os.remove("audio.wav")
