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
def save(im, n): im.save(f'{D}/slide-0{n}.png')
def stack(d, y, h, parts, total=840, x0=120):
    x = x0
    for pct, col, lab in parts:
        w = round(total * pct / 100)
        d.rectangle([x, y, x + w, y + h], fill=col)
        d.text((x + w / 2, y + h / 2), lab, font=F(40), fill=NV, anchor='mm')
        x += w

# 1
im, d = base(1)
T(d, 300, '«Abbiamo fregato', 84); T(d, 400, 'il consumatore».', 84, R)
T(d, 500, 'Lo dice la CEO di Gucci.', 56)
T(d, 800, '1.700 €', 130, Y); T(d, 990, '2.300 €', 210, G)
T(d, 1070, 'il prezzo della borsa GG Marmont, secondo lei', 40)
T(d, 1225, 'Video di una riunione interna, dicembre 2026', 34, Y, False); save(im, 1)

# 2
im, d = base(2)
T(d, 290, 'Cosa è successo', 76)
for i, (a, l1, l2) in enumerate([('4 dicembre 2026', 'Francesca Bellettini parla ai dipendenti', 'in una riunione interna, vicino a Firenze.'), ('23 dicembre 2026', 'Uno spezzone finisce online', 'e fa il giro d’Italia.'), ('24 dicembre 2026', 'Il Codacons presenta un esposto', 'all’Antitrust. Chiede di verificare.')]):
    y = 380 + i * 240; card(d, y, 205)
    T(d, y + 68, a, 40, G, True, 120); T(d, y + 128, l1, 38, WH, False, 120); T(d, y + 178, l2, 38, WH, False, 120)
T(d, 1170, 'Un esposto è una richiesta di controllo.', 40)
T(d, 1225, 'Non è una condanna.', 40); save(im, 2)

# 3
im, d = base(3)
T(d, 290, 'I numeri che dice', 72); T(d, 375, 'nel video.', 72, G)
card(d, 450, 320); T(d, 525, 'Prezzo della borsa', 40, Y, True, 120); T(d, 660, '1.700 → 2.300 €', 92, WH, True, 120); T(d, 735, '+600 €, cioè +35%', 48, G, True, 120)
card(d, 810, 320); T(d, 885, 'Pelle, costo al piede quadrato', 40, Y, True, 120); T(d, 1020, '80 → 40 €', 92, WH, True, 120); T(d, 1095, 'la metà', 48, R, True, 120)
T(d, 1215, 'Lei stessa dice che la qualità fu ridotta.', 40); save(im, 3)

# 4
im, d = base(4)
T(d, 290, 'Cosa lo spezzone', 72); T(d, 375, 'non dice.', 72, GO)
for i, (a, l1, l2) in enumerate([('Non è il costo della borsa', 'È solo la pelle: mancano lavoro,', 'altri materiali e distribuzione.'), ('Non indica gli anni', 'Né quali versioni confronta. Sembra', 'parlare di scelte prima del suo arrivo.'), ('Manca la risposta nel merito', 'Al 24 dicembre Gucci non ha', 'spiegato a cosa si riferisse.')]):
    y = 450 + i * 240; card(d, y, 205)
    T(d, y + 68, a, 40, WH, True, 120); T(d, y + 128, l1, 34, Y, False, 120); T(d, y + 176, l2, 34, Y, False, 120)
T(d, 1225, 'Frase detta, contesto incompleto.', 40); save(im, 4)

# 5
im, d = base(5)
T(d, 290, 'Il prezzo non misura', 72); T(d, 375, 'quanto vale una cosa.', 72, G)
T(d, 480, 'Misura quanto qualcuno è disposto a pagarla.', 40)
T(d, 660, 'Sul cartellino da 2.300 €', 46, Y)
T(d, 860, '600 €', 230, R)
T(d, 940, 'sono aumento: circa 1 euro su 4.', 46)
card(d, 1020, 200); T(d, 1095, 'Materiali, lavorazione, riparabilità:', 40, WH, True, 120); T(d, 1160, 'si possono chiedere prima di pagare.', 40, G, True, 120); save(im, 5)

# 6
im, d = base(6)
T(d, 290, 'E un marchio vive', 72); T(d, 375, 'di fiducia.', 72, G)
T(d, 460, 'Ricavi Gucci, miliardi di euro', 40, Y, False)
for i, (a, v, c) in enumerate([('2022', 10.5, G), ('2025', 6.0, R)]):
    y = 510 + i * 130
    d.text((80, y + 45), a, font=F(46), fill=WH, anchor='lm')
    w = int(v / 10.5 * 580); d.rounded_rectangle([220, y, 220 + w, y + 90], 14, fill=c)
    d.text((220 + w + 24, y + 45), f'{v:.1f}'.replace('.', ','), font=F(56), fill=c, anchor='lm')
T(d, 830, 'Le fonti non dicono che la causa', 40); T(d, 885, 'sia questa borsa.', 40)
card(d, 940, 230); T(d, 1015, 'La domanda da farsi, da cliente', 40, WH, True, 120); T(d, 1070, 'e da chi legge un bilancio:', 40, WH, True, 120); T(d, 1135, 'per quanto si può alzare il prezzo?', 40, G, True, 120)
T(d, 1250, 'Contenuto educativo, non è consulenza finanziaria.', 30, Y, False); save(im, 6)
print('ok')
