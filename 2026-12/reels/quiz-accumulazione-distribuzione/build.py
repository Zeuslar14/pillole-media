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
# Q5 distribuzione contro accumulazione (dati: D.Lgs. 33/2025 art. 59, ritenuta 26%)
P,T=10000,0.26
def acc(n):
    v=P*1.06**n; return v-(v-P)*T
def dist(n):
    v=basis=P
    for _ in range(n):
        dv=v*0.02*(1-T); v=v*1.04+dv; basis+=dv
    return v-(v-basis)*T
ACC,DIS=acc(20),dist(20)
assert round(ACC,-2)==26300 and round(DIS,-2)==25400 and round(ACC-DIS,-1)==880
SUB="10.000 € · 20 anni · stesso indice"
def assume(d):
    ctext(d,1810,"Ipotesi: 6% l'anno (2% dividendi), senza costi",34,GREY,"Medium")
# 1 gancio
for i in range(int(4*FPS)):
    t=i/FPS; im,d=base()
    ctext(d,380,"MITO O REALTÀ?",96,GOLD)
    if t>0.7:
        ctext(d,640,"«Gli ETF a",84); ctext(d,750,"distribuzione",100,GREEN); ctext(d,860,"rendono di più»",84)
    if t>2.0: ctext(d,1120,"10.000 € per 20 anni",72)
    if t>3.0: ctext(d,1240,"Stesso indice, dividendi reinvestiti",48,GREY,"Medium")
    assume(d); frames.append(im)
opts=[("A","Distribuzione"),("B","Accumulazione"),("C","Identici")]
def q(d):
    ctext(d,310,"Chi ti lascia di più?",80); ctext(d,420,SUB,44,GREY,"Medium"); assume(d)
# 2 risposte
for i in range(int(2.5*FPS)):
    t=i/FPS; im,d=base(); q(d)
    for k,(l,tx) in enumerate(opts):
        a=ease((t-0.5*k)/0.5)
        if a>0: card(d,580+k*250+int((1-a)*120),l,tx,GOLD,a)
    frames.append(im)
# conto alla rovescia 6.5-11.5
for n in [5,4,3,2,1]:
    for j in range(FPS):
        t=j/FPS; im,d=base(); q(d)
        for k,(l,tx) in enumerate(opts): card(d,580+k*250,l,tx,GOLD)
        ctext(d,1520,str(n),int(240*(1.6-0.6*ease(t/0.35))),GOLD if n>2 else RED)
        d.arc([W/2-190,1330,W/2+190,1710],-90,-90+360*(1-t),fill=(60,80,140),width=10)
        frames.append(im)
# 3 rivelazione: barre che crescono anno per anno
def eur(v): return f"{int(round(v,-2)):,}".replace(",",".")+" €"
def bars(d,n,final):
    base_y=1280; mx=520
    for x,lab,val,col in [(170,"Accumulazione",acc(n),GREEN),(610,"Distribuzione",dist(n),GOLD)]:
        h=int(mx*val/ACC)
        d.rounded_rectangle([x,base_y-h,x+300,base_y],radius=24,fill=col)
        ctext_x=x+150
        d.text((ctext_x,base_y-h-55),eur(val) if final else f"{int(val):,} €".replace(",","."),font=F("Bold",60),fill=WHITE,anchor="mm")
        d.text((ctext_x,base_y+55),lab,font=F("Bold",44),fill=col,anchor="mm")
for i in range(int(8*FPS)):
    t=i/FPS; im,d=base()
    ctext(d,300,"Risposta B",100,GREEN)
    ctext(d,420,"Netto dopo 20 anni",48,GREY,"Medium")
    p=max(0,min(1,(t-0.2)/2.0)); n=int(round(20*p))
    ctext(d,500,f"anno {n}",44,GREY,"Medium")
    bars(d,n,p>=1)
    if t>2.6: ctext(d,1450,"Il dividendo si tassa subito: 26%",52,GOLD)
    if t>4.2: ctext(d,1545,"Nell'accumulazione la tassa aspetta",48)
    if t>4.2: ctext(d,1610,"fino alla vendita",48)
    if t>5.9: ctext(d,1720,"Differenza: circa 880 €",72,GREEN)
    assume(d); frames.append(im)
# 4 finale
for i in range(int(3.5*FPS)):
    t=i/FPS; im,d=base()
    ctext(d,560,"Mito.",150,RED)
    if t>0.8:
        ctext(d,800,"La distribuzione serve se",60); ctext(d,885,"vuoi incassare.",60)
    if t>1.8:
        ctext(d,1080,"Tu quei dividendi",66,GOLD); ctext(d,1170,"li spendi o li reinvesti?",66,GOLD)
    ctext(d,1600,"Esempio ipotetico. Ritenuta 26%: D.Lgs. 33/2025, art. 59.",30,GREY,"Medium")
    ctext(d,1660,"Contenuto educativo, non è consulenza finanziaria.",34,GREY,"Medium")
    frames.append(im)
shutil.rmtree("fr",ignore_errors=True); os.makedirs("fr")
for i,f in enumerate(frames): f.save(f"fr/{i:04d}.png")
dur=len(frames)/FPS; print("dur",dur, ACC, DIS)
ev=[(0.0,520,.1),(0.7,520,.1),(2.0,520,.1),(3.0,520,.1)]
ev+=[(4+0.5*k,520,.1) for k in range(3)]
ev+=[(6.5+n,880,.12) for n in range(5)]
ev+=[(11.5,1320,.6),(14.1,660,.15),(15.7,660,.15),(17.4,990,.4),(19.5,440,.3),(20.3,520,.1),(21.3,520,.1)]
inputs=[]
for _,fq,du in ev: inputs+=["-f","lavfi","-i",f"sine=frequency={fq}:duration={du}"]
parts="".join(f"[{i}]adelay={int(s*1000)}|{int(s*1000)},volume=0.5[a{i}];" for i,(s,_,_) in enumerate(ev))
mix="".join(f"[a{i}]" for i in range(len(ev)))+f"amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur}[aout]"
subprocess.run(["ffmpeg","-y","-loglevel","error",*inputs,"-filter_complex",parts+mix,"-map","[aout]","audio.wav"],check=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i","fr/%04d.png","-i","audio.wav","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-shortest","quiz_accumulazione_distribuzione.mp4"],check=True)
shutil.rmtree("fr"); os.remove("audio.wav")
