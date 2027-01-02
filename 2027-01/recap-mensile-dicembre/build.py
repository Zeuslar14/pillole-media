from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
B="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
R="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F=lambda s,p=B:ImageFont.truetype(p,s)
G=(34,197,94);RD=(248,113,113);GR=(148,163,184);WH=(255,255,255)
BOX=(23,36,110);PAN=(23,41,82);PILL=(22,40,84)

# variazioni dicembre: chiusura 31/12 vs 30/11/2026 (Twelve Data)
closes={"QQQ":(658.15,662.52),"URTH":(198.25,195.79),"SPY":(732.92,723.41),"GLD":(332.15,326.88),
"VGK":(85.46,83.82),"IEF":(91.63,89.62),"DIA":(507.43,494.26),"IWM":(273.60,259.94),"EEM":(59.76,56.42)}
perf={k:(b/a-1)*100 for k,(a,b) in closes.items()}
def pc(v,d=1): return f"{v:+.{d}f}%".replace(".",",")
four=(723.41/767.05-1)*100
bond=40*(1-1.05**-10)/0.05+1000/1.05**10
print({k:round(v,2) for k,v in perf.items()},"4 mesi SPY",round(four,2),"bond",round(bond,2))

def base():
    im=Image.new("RGB",(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H;d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip((11,21,48),(19,41,107))))
    d.rounded_rectangle([345,40,735,95],27,fill=PILL);c(d,540,68,"PILLOLE DI WALL STREET",26,G)
    return im,d
def c(d,x,y,s,size,col,font=B):
    f=F(size,font)
    assert d.textlength(s,font=f)<=1040,(s,d.textlength(s,font=f))
    d.text((x,y),s,font=f,fill=col,anchor="mm")
def foot(d,lines):
    for i,l in enumerate(lines): c(d,540,1305-(len(lines)-1-i)*32,l,22,GR,R)
def lines(d,y,ls,size=38,col=WH,step=54,font=R):
    for i,l in enumerate(ls): c(d,540,y+i*step,l,size,col,font)
def save(im,n): im.save(f"slide-{n}.png");im.save(f"slide-{n}.jpg",quality=92)

# 1 copertina
im,d=base()
for i,l in enumerate(["Quattro mesi","di fila in calo.","L'ultima volta: 2011"]): c(d,540,310+i*115,l,88 if i<2 else 78,WH)
c(d,540,690,"S&P 500, dicembre 2026:",40,GR,R);c(d,540,742,"cosa è successo e perché",40,GR,R)
d.rounded_rectangle([200,830,880,1080],34,fill=BOX);c(d,540,925,"+6,1%",110,G)
c(d,540,1025,"il 2026 dell'S&P 500, nonostante tutto",31,WH,R)
c(d,540,1180,"Scorri →",34,WH)
foot(d,["Fonti: AP, Twelve Data (dati al 31/12/2026)."]); save(im,1)

# 2 classifica
names={"QQQ":"Nasdaq 100","URTH":"Azioni mondo","SPY":"S&P 500","GLD":"Oro","VGK":"Europa","IEF":"Titoli di Stato USA 7-10 anni","DIA":"Dow Jones","IWM":"Small cap USA","EEM":"Mercati emergenti"}
im,d=base()
c(d,540,165,"Un solo segno più su nove",58,WH)
c(d,540,225,"Dicembre 2026: prezzo al 31/12 contro il 30/11",30,GR,R)
for i,(k,v) in enumerate(sorted(perf.items(),key=lambda x:-x[1])):
    y=270+i*104; col=G if v>0 else RD
    d.rounded_rectangle([60,y,1020,y+92],20,fill=PAN)
    d.text((82,y+30),k,font=F(34),fill=WH,anchor="lm");d.text((82,y+68),names[k],font=F(22,R),fill=GR,anchor="lm")
    d.rounded_rectangle([450,y+32,450+max(14,int(abs(v)/5.6*360)),y+60],10,fill=col)
    d.text((998,y+46),pc(v),font=F(38),fill=col,anchor="rm")
foot(d,["ETF in dollari, non gli indici. Solo prezzo: dividendi e cedole esclusi.","Dati: Twelve Data."]); save(im,2)

# 3 tema
im,d=base()
c(d,540,180,"Il tema del mese:",52,GR);c(d,540,262,"i soldi costano di più",72,WH)
for i,(big,a,b) in enumerate([("4% - 4,25%","Il 9/12 la Fed alza i tassi di 0,25 punti.","Inflazione USA ancora sopra l'obiettivo."),
 ("2,75%","Il 17/12 la BCE alza il tasso sui depositi","di 0,25 punti, da 2,50%."),
 ("5,21%","Il 31/12 il Treasury a 10 anni rende così:","a fine anno non succedeva dal 1999.")]):
    y=350+i*285
    d.rounded_rectangle([60,y,1020,y+255],30,fill=PAN);d.rounded_rectangle([60,y+30,73,y+225],6,fill=G)
    c(d,540,y+72,big,78,G);c(d,540,y+160,a,34,WH,R);c(d,540,y+208,b,34,WH,R)
foot(d,["Fonti: Federal Reserve (9/12), ANSA e Sky TG24 (17/12), AP (31/12/2026)."]); save(im,3)

# 4 confronto
im,d=base()
c(d,540,175,"Azioni, oro, obbligazioni:",58,WH);c(d,540,247,"giù tutte e tre",58,RD)
for i,(n,k) in enumerate([("Azioni mondo","URTH"),("Oro","GLD"),("Titoli di Stato USA","IEF")]):
    x=60+i*328;d.rounded_rectangle([x,310,x+306,480],30,fill=BOX)
    c(d,x+153,358,n,27,WH);c(d,x+153,428,pc(perf[k]),56,RD)
d.rounded_rectangle([60,530,1020,1180],30,fill=PAN)
c(d,540,590,"Perché un'obbligazione può perdere valore",39,G)
lines(d,665,["Esempio di fantasia. Hai un titolo da 1.000 €","che paga 40 € l'anno e scade tra 10 anni.","Poi i nuovi titoli simili rendono il 5%."],35,step=50)
c(d,540,885,f"{bond:.0f} €",130,RD)
lines(d,1000,["È quello che ti darebbero oggi per il tuo.","Se aspetti la scadenza e l'emittente paga,","i 1.000 € li riprendi tutti."],35,step=50)
foot(d,["ETF: URTH, GLD, IEF. Solo prezzo, in dollari. Fonte: Twelve Data."]); save(im,4)

# 5 lezione
im,d=base()
c(d,540,180,"Cosa insegna",62,WH);c(d,540,254,"un dicembre così",62,WH)
d.rounded_rectangle([60,330,1020,660],30,fill=BOX)
c(d,540,390,"Quattro chiusure mensili in calo (ETF SPY)",34,GR,R)
c(d,540,505,pc(four),140,RD)
c(d,540,610,"da fine agosto a fine dicembre 2026",34,WH,R)
lines(d,750,["«Il periodo più lungo dal 2011» suona come","un crollo. Il conto dice meno del 6% in","quattro mesi, dentro un anno chiuso in più."],39,step=58)
lines(d,970,["La durata di una discesa e la sua profondità","sono due cose diverse.","Il titolo di solito ne racconta una sola."],39,G,58,B)
foot(d,["Solo prezzo. Fonti: Twelve Data, AP."]); save(im,5)

# 6 sintesi
im,d=base()
c(d,540,185,"In quattro righe",66,WH)
for i,(a,b) in enumerate([("S&P 500","quarto mese di fila in calo, anno a +6,1%"),("Classifica","8 ETF su 9 in rosso, sale solo il Nasdaq 100"),
 ("Tassi","Fed e BCE li alzano, Treasury 10 anni al 5,21%"),("Obbligazioni","quando i rendimenti salgono, i prezzi scendono")]):
    y=290+i*185
    d.rounded_rectangle([60,y,1020,y+160],30,fill=PAN);c(d,540,y+52,a,40,G);c(d,540,y+112,b,34,WH,R)
c(d,540,1085,"Quanto del tuo portafoglio",42,WH);c(d,540,1140,"dipende dai tassi? Lo sai?",42,WH)
foot(d,["Contenuto educativo, non è consulenza finanziaria.","Fonti: Twelve Data, AP, Federal Reserve, ANSA, Sky TG24."]); save(im,6)
