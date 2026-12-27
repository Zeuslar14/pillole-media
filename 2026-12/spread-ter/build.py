import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
G = (34, 197, 94); R = (248, 113, 113); Y = (148, 163, 184); WH = (255, 255, 255); NV = (11, 21, 48); GO = (250, 204, 21)
CARD = (26, 48, 112)
N = 8
def F(s, b=True): return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf' % ('Bold' if b else 'Regular'), s)
def base(n):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / (H - 1); d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(NV, (19, 41, 107))))
    d.rounded_rectangle([80, 80, 554, 152], 36, fill=G); d.text((317, 116), 'PILLOLE DI WALL STREET', font=F(32), fill=NV, anchor='mm')
    d.text((996, 1308), f'{n}/{N}', font=F(28, False), fill=Y, anchor='rs')
    return im, d
def T(d, y, s, size, c=WH, b=True, x=80):
    f = F(size, b)
    assert x + d.textlength(s, font=f) <= 1010, s
    d.text((x, y), s, font=f, fill=c, anchor='ls')
def card(d, y, h, fill=CARD): d.rounded_rectangle([80, y, 1000, y + h], 28, fill=fill)
def save(im, n): im.save(f'{D}/slide-0{n}.png')

def lines(d,y,arr,size=44,c=WH,b=False,gap=62,x=80):
    for i,l in enumerate(arr): T(d,y+i*gap,l,size,c,b,x)
def block(d,y,h,title,col,arr,fill=CARD):
    card(d,y,h,fill); T(d,y+70,title,44,col,True,120)
    lines(d,y+132,arr,38,WH,False,52,120)


V=10000
def cost(ter,spr,n): return V*spr+V*ter*n
A=lambda n: cost(0.0007,0.005,n); B=lambda n: cost(0.002,0.0005,n)
assert (round(A(1)),round(B(1)),round(A(5)),round(B(5)))==(57,25,85,105)
BE=(V*(0.005-0.0005))/(V*(0.002-0.0007)); assert 3.4<BE<3.5
def tag(d,x,y,w,h,col,title,val,size,sub):
    d.rounded_rectangle([x,y,x+w,y+h],30,fill=CARD,outline=col,width=6)
    d.text((x+w/2,y+55),title,font=F(40),fill=col,anchor='mm')
    d.text((x+w/2,y+h/2+10),val,font=F(size),fill=WH,anchor='mm')
    d.text((x+w/2,y+h-50),sub,font=F(30,False),fill=Y,anchor='mm')
# 1
im,d=base(1)
T(d,300,'L’ETF più economico',80); T(d,400,'può costarti di più.',80,R)
tag(d,80,540,520,440,G,'TER: in vetrina','0,07%',130,'quello che guardi')
tag(d,640,720,360,260,R,'Spread','0,50%',76,'quello che salti')
lines(d,1100,['Due numeri. Di solito se ne controlla uno.'],40,Y); save(im,1)
# 2
im,d=base(2)
T(d,300,'Il TER',90,G); T(d,390,'si paga ogni anno.',64)
T(d,720,'7 €',300,G)
lines(d,850,['l’anno su 10.000 € con un TER dello 0,07%.'],40)
lines(d,960,['È il costo di gestione del fondo. Non lo vedi','uscire dal conto: è già dentro il prezzo.','E non comprende tutto: lo spread resta fuori.'],38,Y,False,58); save(im,2)
# 3
im,d=base(3)
T(d,300,'Lo spread',90,R); T(d,390,'lo paghi alla porta.',64)
tag(d,80,470,440,300,R,'Compri a','100,25 €',80,'lettera (ask)')
tag(d,560,470,440,300,GO,'Vendi a','99,75 €',80,'denaro (bid)')
T(d,940,'0,50 € a quota: lo 0,5%.',60)
T(d,1030,'Su 10.000 € sono circa 50 €.',60,R)
lines(d,1130,['Tra acquisto e vendita, a prezzo di mercato fermo.','Prezzi di fantasia.'],36,Y,False,50); save(im,3)
# 4
im,d=base(4)
T(d,290,'Stessi 10.000 €,',72); T(d,375,'un anno.',72,G)
for x,n,ter,spr,tot,c in [(80,'ETF A','7 €','50 €','57 €',R),(560,'ETF B','20 €','5 €','25 €',G)]:
    d.rounded_rectangle([x,460,x+440,1040],30,fill=CARD)
    d.text((x+220,525),n,font=F(54),fill=c,anchor='mm')
    d.text((x+220,620),'TER '+('0,07%' if n=='ETF A' else '0,20%'),font=F(36,False),fill=Y,anchor='mm')
    d.text((x+220,675),ter,font=F(56),fill=WH,anchor='mm')
    d.text((x+220,755),'spread '+('0,50%' if n=='ETF A' else '0,05%'),font=F(36,False),fill=Y,anchor='mm')
    d.text((x+220,810),spr,font=F(56),fill=WH,anchor='mm')
    d.text((x+220,955),tot,font=F(110),fill=c,anchor='mm')
T(d,1130,'Vince quello col TER più alto.',54,GO)
lines(d,1200,['Comprati e rivenduti dopo un anno. Esempio di fantasia.'],32,Y); save(im,4)
# 5
im,d=base(5)
T(d,290,'Poi il TER',72); T(d,375,'presenta il conto.',72,G)
base_y=1010; k=3.4
for i,n in enumerate([1,3,5,10]):
    x=110+i*225
    for j,(f,c) in enumerate([(A,R),(B,G)]):
        v=f(n); h=int(v*k*0.9); xx=x+j*95
        d.rounded_rectangle([xx,base_y-h,xx+85,base_y],10,fill=c)
        d.text((xx+42,base_y-h-28),f'{round(v)} €',font=F(32),fill=WH,anchor='mm')
    d.text((x+90,base_y+45),f'{n} ann'+('o' if n==1 else 'i'),font=F(36),fill=WH,anchor='mm')
d.rectangle([110,1100,150,1140],fill=R); T(d,1133,'ETF A',34,WH,True,170)
d.rectangle([340,1100,380,1140],fill=G); T(d,1133,'ETF B',34,WH,True,400)
lines(d,1200,['Il pareggio è intorno a 3 anni e mezzo.'],42,GO,True)
lines(d,1250,['Valore fermo a 10.000 €, senza commissioni.'],30,Y); save(im,5)
# 6
im,d=base(6)
T(d,290,'Quando lo spread',72); T(d,375,'tende ad allargarsi.',72,R)
block(d,470,250,'Apertura e chiusura',R,['Nei primi e negli ultimi minuti','di Borsa.'])
block(d,750,250,'Mercato di riferimento chiuso',GO,['Per esempio un ETF azionario USA','la mattina in Europa.'])
block(d,1030,230,'Ordine con limite',G,['Fissi tu il prezzo massimo.','Può anche non essere eseguito.']); save(im,6)
# 7
im,d=base(7)
T(d,290,'C’è un terzo',72); T(d,375,'numero.',72,G)
T(d,560,'Tracking difference',76,GO)
lines(d,660,['Quanto il fondo ha reso in meno (o in più)','dell’indice che segue.'],42)
block(d,830,250,'Esempio di fantasia',G,['Indice +10,0%, ETF +9,7%:','la differenza è di 0,3 punti.'])
lines(d,1150,['Si confronta su più anni e solo tra ETF','che seguono lo stesso indice.'],38,Y,False,52); save(im,7)
# 8
im,d=base(8)
T(d,270,'Prima di comprare',64,G)
for i,t in enumerate(['Quanto è il TER?','Quanto distano acquisto e vendita, in %?','Per quanti anni pensi di tenerlo?','La Borsa di riferimento è aperta?','Quanto si è scostato dall’indice?']):
    y=350+i*135; card(d,y,112); d.text((125,y+56),str(i+1),font=F(56),fill=GO,anchor='lm'); d.text((200,y+56),t,font=F(37),fill=WH,anchor='lm')
    assert 200+d.textlength(t,font=F(37))<990
T(d,1100,'Più lo tieni, più pesa il TER.',42)
lines(d,1190,['Contenuto educativo, non è consulenza','finanziaria.'],36,Y,False,48); save(im,8)
