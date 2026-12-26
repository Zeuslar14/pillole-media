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

# 1
im,d=base(1)
T(d,300,'5 € a ordine su 200 €',76); T(d,390,'sono il 2,5%.',76,R)
T(d,700,'2,5%',320,R)
lines(d,820,['se ne va prima ancora di investire','in un piano da 200 € al mese'],46)
T(d,1180,'Come si sceglie un broker, senza nomi.',40,Y,False); save(im,1)
# 2
im,d=base(2)
T(d,270,'In 20 anni,',72); T(d,355,'quanto pesa?',72,G)
T(d,440,'200 € al mese, 5% annuo ipotetico, tasse escluse',34,Y,False)
for y,a,v,s,c in [(490,'Con 1 € a ordine','81.796 €','240 € di commissioni pagate',G),(730,'Con 5 € a ordine','80.152 €','1.200 € di commissioni pagate',R)]:
    card(d,y,225); T(d,y+55,a,42,Y,True,120); d.text((120,y+118),v,font=F(84),fill=c,anchor='lm'); T(d,y+205,s,32,WH,False,120)
T(d,1060,'Differenza: circa 1.640 €.',60,GO)
lines(d,1125,['Più dei 960 € di commissioni in più: quei soldi','non hanno mai fruttato niente.'],36,Y,False,48); save(im,2)
# 3
im,d=base(3)
T(d,290,'Prima domanda:',72); T(d,375,'è autorizzato?',72,G)
lines(d,480,['Prima di guardare le commissioni.'],44)
block(d,560,300,'Dove si controlla',G,['Albi ed elenchi sul sito della Consob','(banche: anche Banca d’Italia).','Cerca il nome esatto della società','e il sito indicato, lettera per lettera.'])
block(d,890,240,'Segnali d’allarme',R,['Guadagni garantiti, fretta di versare,','chi ti contatta senza che tu l’abbia cercato.'],(60,38,60))
T(d,1200,'La Consob pubblica anche gli avvisi sugli abusivi.',34,Y,False); save(im,3)
# 4
im,d=base(4)
T(d,290,'Il costo non si chiama',68); T(d,375,'sempre commissione.',68,R)
for i,(a,b) in enumerate([('Cambio valuta','se compri titoli in dollari'),('Spread','differenza tra acquisto e vendita'),('Canone o custodia','anche se non fai operazioni'),('Uscita','trasferire i titoli altrove')]):
    y=450+i*150; card(d,y,128); T(d,y+55,a,44,G,True,120); T(d,y+102,b,34,WH,False,120)
lines(d,1110,['Esempio di fantasia: 0,5% di cambio','su 10.000 € sono 50 €, a ogni conversione.'],40,GO,True,56); save(im,4)
# 5
im,d=base(5)
T(d,290,'Seconda domanda:',68); T(d,375,'chi fa le tasse?',68,G)
block(d,470,300,'Regime amministrato',G,['L’intermediario fa da sostituto d’imposta:','calcola, trattiene e versa.','Di norma banche e broker italiani.'])
block(d,800,300,'Regime dichiarativo',GO,['Fai tutto tu nel modello Redditi,','quadri compresi.','Di solito con i broker esteri.'])
lines(d,1180,['Commissioni basse e tasse da compilare','da soli: mettile entrambe nel conto.'],36,Y,False,48); save(im,5)
# 6
im,d=base(6)
T(d,290,'E se il broker',72); T(d,375,'fallisce?',72,R)
block(d,460,300,'I tuoi titoli restano separati',G,['Per legge sono un patrimonio distinto','da quello dell’intermediario.','La restituzione però può richiedere tempo.'])
block(d,790,250,'Fondo Nazionale di Garanzia',GO,['Fino a 20.000 € per investitore, se ciò che','è tuo non viene restituito.'])
lines(d,1110,['Non copre i soldi persi perché i mercati','sono scesi. I conti deposito hanno un altro fondo.'],36,Y,False,50); save(im,6)
# 7
im,d=base(7)
T(d,290,'Il bollo non aiuta',72); T(d,375,'a scegliere.',72,G)
T(d,640,'0,2%',260,GO)
lines(d,750,['l’anno sul valore dei titoli, sia con un','intermediario italiano (imposta di bollo)','sia con uno estero (IVAFE).'],42)
lines(d,1010,['Con 10.000 € sono 20 € l’anno.','Cambia chi la calcola, non quanto pesa','(salvo Paesi in lista nera: 0,4%).'],40,Y,False,58); save(im,7)
# 8
im,d=base(8)
T(d,270,'Prima di aprire il conto',64,G)
for i,t in enumerate(['È nell’elenco Consob o Banca d’Italia?','Quanto costa un tuo ordine tipico, in %?','Cambio, canone, uscita: quanto?','Amministrato o dichiarativo?','Dove stanno i titoli se chiude?']):
    y=350+i*135; card(d,y,112); d.text((125,y+56),str(i+1),font=F(56),fill=GO,anchor='lm'); d.text((200,y+56),t,font=F(37),fill=WH,anchor='lm')
    assert 200+d.textlength(t,font=F(37))<990
T(d,1100,'Il migliore dipende da quanto e come investi.',38)
lines(d,1190,['Contenuto educativo, non è consulenza','finanziaria.'],36,Y,False,48); save(im,8)
