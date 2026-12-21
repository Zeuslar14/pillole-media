import os
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__))
W,H=1080,1350
G=(34,197,94);R=(248,113,113);Y=(148,163,184);WH=(255,255,255);NV=(11,21,48)
def F(s,b=True): return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'%('Bold' if b else 'Regular'),s)
def base(n):
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/(H-1);d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip(NV,(19,41,107))))
    d.rounded_rectangle([80,80,554,152],36,fill=G);d.text((317,116),'PILLOLE DI WALL STREET',font=F(32),fill=NV,anchor='mm')
    d.text((996,1308),f'{n}/6',font=F(28,False),fill=Y,anchor='rs')
    return im,d
def T(d,y,s,size,c=WH,b=True,x=80):
    f=F(size,b)
    assert x+d.textlength(s,font=f)<=1020,s
    d.text((x,y),s,font=f,fill=c,anchor='ls')
def save(im,n): im.save(f'{D}/slide-0{n}.png')
def card(d,y,h): d.rounded_rectangle([80,y,1000,y+h],28,fill=(26,48,112))

im,d=base(1)
T(d,285,'100 € di pensione in più,',68);T(d,370,'27 € di aumento in meno.',68,G)
card(d,470,270);T(d,545,'Pensione lorda 3.000 €',44,Y,False,130);T(d,685,'+86 €',130,G,True,130)
card(d,780,270);T(d,855,'Pensione lorda 3.100 €',44,Y,False,130);T(d,995,'+60 €',130,R,True,130)
T(d,1140,'Aumento lordo al mese nel 2027',44);T(d,1205,'Manovra al voto, 21 dicembre 2026',38,Y,False);save(im,1)

im,d=base(2)
T(d,290,'A gennaio le pensioni',68);T(d,370,'si adeguano ai prezzi.',68)
T(d,660,'+3,2%',250,G)
T(d,760,'Indice provvisorio per il 2027',46)
T(d,900,'Il 3,2% pieno, però,',52);T(d,970,'non arriva a tutti.',52,R)
T(d,1100,'Conta la somma delle pensioni',40,Y,False);T(d,1155,'intestate alla stessa persona.',40,Y,False);save(im,2)

im,d=base(3)
T(d,285,'Le fasce della Manovra',68)
T(d,350,'Pensione lorda al mese e aumento',40,Y,False)
rows=[('fino a 2.447,40 €','3,2%'),('fino a 3.059,25 €','2,88%'),('fino a 3.671,10 €','1,92%'),('fino a 4.894,80 €','1,50%'),('fino a 6.118,50 €','1,18%'),('oltre 6.118,50 €','1,02%')]
for i,(a,b) in enumerate(rows):
    y=400+i*125;card(d,y,105);T(d,y+68,a,46,WH,False,120);d.text((960,y+68),b,font=F(52),fill=G if i<2 else R,anchor='rs')
T(d,1210,'Testo approvato in commissione Bilancio',34,Y,False);save(im,3)

im,d=base(4)
T(d,285,'Il trucco sta nel gradino.',68)
T(d,380,'La percentuale della tua fascia',46,WH,False);T(d,440,'vale su tutto l’assegno.',46,WH,False)
card(d,520,240);T(d,600,'3.000 € × 2,88%',56,WH,True,130);T(d,710,'= 86,40 € al mese',72,G,True,130)
card(d,800,240);T(d,880,'3.100 € × 1,92%',56,WH,True,130);T(d,990,'= 59,52 € al mese',72,R,True,130)
T(d,1140,'Non funziona come l’IRPEF,',46);T(d,1200,'che procede a scaglioni.',46);save(im,4)

im,d=base(5)
T(d,285,'E con il calcolo',68);T(d,365,'a scaglioni?',68)
T(d,450,'Stessa pensione: 3.100 € lordi',44,Y,False)
card(d,520,230);T(d,590,'A scaglioni',44,Y,False,130);T(d,710,'circa 97 €',96,G,True,130)
card(d,790,230);T(d,860,'Con la Manovra',44,Y,False,130);T(d,980,'59,52 €',96,R,True,130)
T(d,1120,'Circa 37 € lordi al mese di differenza.',46)
T(d,1190,'Scaglioni ordinari: 100%, 90% e 75%.',34,Y,False);save(im,5)

im,d=base(6)
T(d,290,'Una soglia',76);T(d,378,'non è uno scaglione.',76,G)
T(d,500,'Fino a 2.447,40 € l’adeguamento è pieno.',42,WH,False)
T(d,575,'Sopra, la percentuale scende',42,WH,False);T(d,632,'e si applica a tutto l’importo.',42,WH,False)
T(d,750,'Cifre lorde. Il 3,2% è provvisorio',42,WH,False);T(d,807,'e sarà conguagliato.',42,WH,False)
card(d,880,230);T(d,950,'Non è ancora legge.',48,R,True,120);T(d,1015,'Voto alla Camera e poi Senato,',38,WH,False,120);T(d,1070,'entro il 31 dicembre 2026.',38,WH,False,120)
T(d,1215,'Contenuto educativo,',34,Y,False);T(d,1260,'non è consulenza finanziaria.',34,Y,False);save(im,6)
