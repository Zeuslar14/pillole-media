import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
G = (34, 197, 94); R = (248, 113, 113); Y = (148, 163, 184); WH = (255, 255, 255); NV = (11, 21, 48); GO = (250, 204, 21)
CARD = (26, 48, 112)
N = 5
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
def save(im, n):
    im.save(f'{D}/slide-0{n}.png'); im.save(f'{D}/slide-0{n}.jpg', quality=92)

# 1 gancio
im, d = base(1)
T(d, 300, '1° gennaio 2027:', 80); T(d, 395, 'tre novità,', 80); T(d, 490, 'tre asterischi.', 80, GO)
for i, (v, c, s) in enumerate([('80 kW', G, 'bollo auto'), ('-7,6%', G, 'bolletta della luce'), ('+2,1%', R, 'pedaggi')]):
    y = 590 + i * 200; card(d, y, 170)
    d.text((120, y + 85), v, font=F(100), fill=c, anchor='lm'); d.text((960, y + 85), s, font=F(38, False), fill=WH, anchor='rm')
T(d, 1240, 'Cosa c’è scritto in piccolo', 34, Y, False); save(im, 1)

# 2 bollo
im, d = base(2)
T(d, 290, 'Bollo auto: niente', 72); T(d, 375, 'fino a 80 kW.', 72, G)
T(d, 480, 'Vale per un solo veicolo a testa,', 44, WH, False)
T(d, 540, 'assicurato. Auto a benzina,', 44, WH, False)
T(d, 600, 'diesel o ibride: elettriche escluse.', 44, WH, False)
card(d, 670, 470); T(d, 745, '* L’asterisco', 52, GO, True, 120)
T(d, 820, 'In Sicilia, Trento e Bolzano serve', 42, WH, False, 120)
T(d, 875, 'prima un accordo con lo Stato.', 42, WH, False, 120)
T(d, 955, 'Altrove le Regioni si muovono in', 42, WH, False, 120)
T(d, 1010, 'ordine sparso: se paghi con addebito', 42, WH, False, 120)
T(d, 1065, 'in banca, controlla il conto.', 42, WH, False, 120)
T(d, 1215, 'I kW sono sul libretto, alla voce P.2.', 38, Y, False); save(im, 2)

# 3 luce
im, d = base(3)
T(d, 290, 'Luce: il calo è', 72); T(d, 375, 'per pochi.', 72, GO)
T(d, 590, '-7,6%', 190, G)
T(d, 670, 'primo trimestre 2027, solo clienti', 42, WH, False)
T(d, 728, 'vulnerabili in Maggior Tutela', 42, WH, False)
T(d, 786, '(circa 3 milioni).', 42, WH, False)
card(d, 850, 340); T(d, 930, '* E guardando un anno intero?', 46, GO, True, 120)
T(d, 1015, '731,42 €', 72, R, True, 120); T(d, 1070, 'aprile 2026 - marzo 2027', 36, WH, False, 120)
T(d, 1135, '590,73 € l’anno prima: +23,8%.', 44, WH, True, 120)
T(d, 1245, 'Spesa del cliente tipo vulnerabile (ARERA).', 30, Y, False); save(im, 3)

# 4 pedaggi
im, d = base(4)
T(d, 290, 'Autostrade:', 72); T(d, 520, '+2,1%', 190, R)
T(d, 610, 'dal 1° gennaio 2027.', 44, WH, False)
T(d, 680, 'Su 20 € di pedaggio: circa 42 cent.', 44, WH, False)
card(d, 750, 430); T(d, 830, '* Non ovunque', 52, GO, True, 120)
T(d, 905, 'Nessun aumento per Alto Adriatico,', 40, WH, False, 120)
T(d, 960, 'Venete (CAV), Strada dei Parchi,', 40, WH, False, 120)
T(d, 1015, 'A10, A12, A5 e A21 (tratte indicate', 40, WH, False, 120)
T(d, 1070, 'dal MIT). Alcune altre concessioni', 40, WH, False, 120)
T(d, 1125, 'hanno adeguamenti diversi.', 40, WH, False, 120)
T(d, 1240, 'Esempio prima degli arrotondamenti.', 30, Y, False); save(im, 4)

# 5 sintesi
im, d = base(5)
T(d, 290, 'In pratica.', 72, G)
for i, (a, b) in enumerate([('Controlla i kW sul libretto', 'e se hai l’addebito del bollo.'), ('Guarda che contratto luce hai', 'prima di aspettarti il -7,6%.'), ('Il numero del titolo vale', 'per qualcuno: sei tra quelli?')]):
    y = 380 + i * 200; card(d, y, 170)
    d.text((120, y + 58), a, font=F(42), fill=WH, anchor='lm'); d.text((120, y + 115), b, font=F(42, False), fill=WH, anchor='lm')
d.polygon([(105, 1030), (80, 1074), (130, 1074)], fill=GO); d.text((105, 1060), '!', font=F(28), fill=NV, anchor='mm'); T(d, 1070, 'Contenuto educativo,', 44, GO, True, 148); T(d, 1130, 'non è consulenza finanziaria.', 44, GO)
T(d, 1210, 'Fonti: Altroconsumo, RDS, Sky TG24, ARERA via Teleborsa,', 28, Y, False)
T(d, 1245, 'Diario del Web, MIT, Dire.', 28, Y, False); save(im, 5)
