from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
B="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
R="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F=lambda p,s:ImageFont.truetype(p,s)
G=(34,197,94);RD=(248,113,113);GR=(148,163,184);WH=(255,255,255)
BOX=(23,36,110);PAN=(23,41,82);PILL=(22,40,84)
im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
for y in range(H):
    t=y/H;d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip((11,21,48),(19,41,107))))
def c(x,y,s,f,col): d.text((x,y),s,font=f,fill=col,anchor="mm")
d.rounded_rectangle([345,40,735,95],27,fill=PILL);c(540,68,"PILLOLE DI WALL STREET",F(B,26),G)
c(540,170,"Il recap della settimana",F(B,74),WH)
c(540,233,"21 - 24 dicembre 2026 (il 25 borsa chiusa)",F(B,34),GR)
for (x,y,n,v) in [(60,272,"S&P 500 (ETF SPY)","+1,77%"),(555,272,"Nasdaq 100 (ETF QQQ)","+0,43%"),(60,422,"Dow Jones (ETF DIA)","+1,86%"),(555,422,"Russell 2000 (ETF IWM)","+0,47%")]:
    d.rounded_rectangle([x,y,x+466,y+136],30,fill=BOX);c(x+232,y+34,n,F(B,28),GR);c(x+232,y+93,v,F(B,68),G)
c(540,607,"IL TEMA: TRE SEDUTE E MEZZO",F(B,28),GR)
for i,(n,v,col) in enumerate([("Martedì 22 (QQQ)","-1,30%",RD),("Mercoledì 23 (QQQ)","+1,21%",G),("Vigilia (SPY)","+0,79%",G)]):
    x=60+i*328;d.rounded_rectangle([x,628,x+306,757],30,fill=BOX);c(x+153,663,n,F(B,26),WH);c(x+153,720,v,F(B,52),col)
def panel(y,col,title,lines):
    d.rounded_rectangle([60,y,1020,y+222],30,fill=PAN);d.rounded_rectangle([60,y+30,73,y+192],6,fill=col)
    d.text((96,y+18),title,font=F(B,35),fill=col)
    for i,l in enumerate(lines): d.text((96,y+72+i*44),l,font=F(B,32),fill=WH)
panel(776,RD,"Il fatto: USA e Cina",["Il 23/12 gli USA annunciano la proroga","della tregua commerciale con la Cina","fino al 10 luglio 2027."])
panel(1012,G,"La lezione",["Il Nasdaq 100 (QQQ) perde l'1,3% in un giorno","e lo recupera quasi tutto il giorno dopo.","A fine settimana è comunque in verde."])
for i,l in enumerate(["Variazioni di prezzo: chiusura 24/12 vs 18/12/2026, ETF proxy in dollari (non gli indici).","Fonti: Twelve Data, ANSA e CNBC (23/12/2026), calendario NYSE.","Contenuto educativo, non è consulenza finanziaria."]):
    c(540,1250+i*32,l,F(R,22),GR)
im.save("recap-settimanale-26-12.png");im.save("recap-settimanale-26-12.jpg",quality=92)
