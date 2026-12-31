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


def bar(d,y,label,pct,note):
    T(d,y,label,40,Y,True)
    w=920; a=int(w*pct/100)
    d.rounded_rectangle([80,y+25,1000,y+125],24,fill=GO)
    d.rounded_rectangle([80,y+25,80+a,y+125],24,fill=G)
    d.text((80+a/2,y+75),f'azioni {pct}%',font=F(44),fill=NV,anchor='mm')
    d.text((80+a+(w-a)/2,y+75),f'{100-pct}%',font=F(44),fill=NV,anchor='mm')
    T(d,y+180,note,34,WH,False)
# 1
im,d=base(1)
T(d,300,'Hai scelto 60/40.',84); T(d,395,'Può diventare 80/20.',84,R)
T(d,730,'80%',380,R)
lines(d,850,['di azioni, senza che tu abbia','comprato niente.'],50)
T(d,1180,'Si chiama deriva. Si corregge ribilanciando.',36,Y,False); save(im,1)
# 2
im,d=base(2)
T(d,270,'Come succede',76); T(d,345,'10.000 €, esempio di fantasia',38,Y,False)
bar(d,450,'Il giorno in cui investi',60,'6.000 € in azioni, 4.000 € in obbligazioni')
bar(d,740,'Azioni +30%, obbligazioni ferme',66,'7.800 € in azioni, 4.000 € in obbligazioni')
lines(d,1100,['Non hai fatto nulla.','Il portafoglio ha deciso per te.'],48,GO,True,66); save(im,2)
# 3
im,d=base(3)
T(d,290,'Il conto arriva',76); T(d,375,'quando scende.',76,R)
T(d,460,'Poi le azioni fanno -30% (ipotesi)',38,Y,False)
for y,a,v,c in [(520,'Portafoglio lasciato andare (66% azioni)','-2.340 €',R),(780,'Portafoglio tornato a 60% azioni','-2.124 €',G)]:
    card(d,y,230); T(d,y+65,a,36,Y,True,120); d.text((120,y+150),v,font=F(110),fill=c,anchor='lm')
lines(d,1090,['216 € in più persi, su 11.800 €.','Più il peso si sposta, più si allarga.'],42,WH,False,60); save(im,3)
# 4
im,d=base(4)
T(d,290,'Ribilanciare vuol dire',68); T(d,375,'vendere chi ha corso.',68,G)
lines(d,470,['Contro ogni istinto.'],44)
block(d,540,240,'Si vende',G,['720 € di azioni, e si comprano','obbligazioni. Si torna a 60/40.'])
block(d,810,300,'Si pagano le tasse',R,['Dentro quei 720 € ci sono circa 166 €','di guadagno. Al 26% sono circa 43 €','(titoli di Stato: 12,5%).'],(60,38,60))
T(d,1190,'Più le commissioni del tuo intermediario.',36,Y,False); save(im,4)
# 5
im,d=base(5)
T(d,290,'C’è un modo',76); T(d,375,'senza vendere.',76,G)
lines(d,490,['Se versi ogni mese, manda i soldi nuovi','su quello che è rimasto indietro.'],42)
T(d,820,'1.200 €',230,GO)
lines(d,920,['tutti in obbligazioni, e si torna a 60/40.','Con 200 € al mese sono 6 mesi.'],44,WH,False,62)
lines(d,1110,['Nessuna vendita, nessuna tassa sulla plusvalenza.','(se intanto i prezzi non si muovono)'],34,Y,False,48); save(im,5)
# 6
im,d=base(6)
T(d,290,'Ogni quanto?',80)
T(d,375,'Meno di quanto pensi.',64,G)
block(d,470,300,'A calendario',G,['Una volta l’anno. Secondo Vanguard (2022)','è la scelta migliore per la maggior parte','di chi investe: né ogni mese, né mai.'])
block(d,800,300,'A soglia',GO,['Intervieni solo se un peso si sposta','oltre un limite deciso prima,','per esempio 5 punti.'])
lines(d,1190,['Scegli una regola e scrivila, prima.'],40,Y,False); save(im,6)
# 7
im,d=base(7)
T(d,290,'Non serve a',80); T(d,375,'guadagnare di più.',80,R)
lines(d,500,['Se le azioni salgono per anni, chi non','ribilancia può ritrovarsi con più soldi.'],42)
lines(d,700,['Ma con un rischio che non aveva scelto.'],42,GO,True)
block(d,800,320,'A cosa serve davvero',G,['A tenere il portafoglio vicino al rischio','che avevi deciso di sopportare.','E a decidere con una regola,','non con la pancia.']); save(im,7)
# 8
im,d=base(8)
T(d,270,'Il controllo in 4 passi',64,G)
for i,t in enumerate(['Scrivi i pesi che hai scelto','Guarda quelli di oggi','Prima usa i nuovi versamenti','Vendi solo se serve, contando le tasse']):
    y=360+i*150; card(d,y,122); d.text((125,y+61),str(i+1),font=F(58),fill=GO,anchor='lm'); d.text((200,y+61),t,font=F(38),fill=WH,anchor='lm')
    assert 200+d.textlength(t,font=F(38))<990
lines(d,1050,['È noioso. Funziona perché è noioso.'],40,WH,True)
lines(d,1180,['Contenuto educativo, non è consulenza','finanziaria.'],36,Y,False,48); save(im,8)
