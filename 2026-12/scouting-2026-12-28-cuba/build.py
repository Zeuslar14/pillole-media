import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
G = (34, 197, 94); R = (248, 113, 113); Y = (148, 163, 184); WH = (255, 255, 255); NV = (11, 21, 48); GO = (250, 204, 21)
CARD = (26, 48, 112)
N = 6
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
def save(im, n): im.save(f'{D}/slide-0{n}.jpg', quality=92)

def lines(d,y,arr,size=44,c=WH,b=False,gap=62,x=80):
    for i,l in enumerate(arr): T(d,y+i*gap,l,size,c,b,x)
def block(d,y,h,title,col,arr,fill=CARD):
    card(d,y,h,fill); T(d,y+70,title,44,col,True,120)
    lines(d,y+132,arr,38,WH,False,52,120)



assert round(10000*0.012)==120 and round(10000*0.006)==60
# 1
im,d=base(1)
T(d,330,'Attacco USA a Cuba.',84)
T(d,450,'E l’oro scende.',96,GO)
card(d,560,420)
d.text((540,735),'-1%',font=F(230),fill=R,anchor='mm')
d.text((540,910),'oro, mattina del 28/12/2026',font=F(38,False),fill=Y,anchor='mm')
lines(d,1120,['Il copione da film diceva un’altra cosa.'],42,Y); save(im,1)
# 2
im,d=base(2)
T(d,300,'Cosa è successo',76,G)
lines(d,450,['Lunedì 28 dicembre 2026 Trump ha annunciato','un raid sul porto dell’Avana.'],42)
block(d,620,250,'La versione americana',GO,['Colpiti una struttura militare','e un cantiere navale.'])
block(d,900,250,'Da tenere a mente',R,['Su danni e vittime mancano','dati indipendenti.'])
lines(d,1230,['La situazione può cambiare in poche ore.'],36,Y); save(im,2)
# 3
im,d=base(3)
T(d,280,'La prima reazione',76,G)
T(d,350,'Dati tra le 8:20 e le 9 italiane, 28/12/2026',34,Y,False)
for i,(n,v,c) in enumerate([('Future Nasdaq 100','-1,2%',R),('Future S&P 500','-0,6%',R),('Oro','-1%',R),('Bitcoin','-3%',R),('Petrolio (WTI)','+0,2%',G)]):
    y=410+i*160; card(d,y,136)
    d.text((125,y+68),n,font=F(46),fill=WH,anchor='lm'); d.text((955,y+68),v,font=F(66),fill=c,anchor='rm')
lines(d,1250,['Londra chiusa per festività.'],30,Y); save(im,3)
# 4
im,d=base(4)
T(d,290,'Quanto è grande',72); T(d,375,'davvero?',72,G)
block(d,470,270,'Su 10.000 €',GO,['un -0,6% vale 60 €,','un -1,2% vale 120 €.'])
card(d,790,300)
d.text((310,900),'-0,6%',font=F(100),fill=WH,anchor='mm'); d.text((770,900),'-2,9%',font=F(100),fill=R,anchor='mm')
d.text((310,1010),'S&P 500, future 28/12',font=F(30,False),fill=Y,anchor='mm'); d.text((770,1010),'S&P 500, chiusura 10/12',font=F(30,False),fill=Y,anchor='mm')
lines(d,1180,['Una brutta mattina. Non un crollo.'],44,WH,True); save(im,4)
# 5
im,d=base(5)
T(d,290,'Cosa ci insegna',76,G)
block(d,390,300,'Il bene rifugio',GO,['non è un interruttore. L’oro non sale','a comando quando arriva una','brutta notizia.'])
block(d,730,300,'La prima ora',R,['non è il verdetto. Nei giorni di festa','si scambia meno e i prezzi','possono muoversi di più.'])
lines(d,1140,['Chi aveva un piano ieri','ha lo stesso orizzonte oggi.'],44,WH,True,64); save(im,5)
# 6
im,d=base(6)
T(d,290,'In tre righe',76,G)
for i,(a,b) in enumerate([('Il titolo del TG','fa rumore.'),('Il numero','dice quanto è grande.'),('L’orizzonte','dice se ti riguarda.')]):
    y=380+i*230; card(d,y,190); d.text((125,y+65),a,font=F(52),fill=GO,anchor='lm'); d.text((125,y+135),b,font=F(44,False),fill=WH,anchor='lm')
lines(d,1180,['Contenuto educativo, non è consulenza','finanziaria.'],36,Y,False,48); save(im,6)
