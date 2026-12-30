import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
G = (34, 197, 94); R = (248, 113, 113); Y = (148, 163, 184); WH = (255, 255, 255); NV = (11, 21, 48); GO = (250, 204, 21)
CARD = (26, 48, 112)
N = 7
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
def wrap(d, x, y, text, size, width_px, c=WH, b=False, gap=8):
    f = F(size, b); words = text.split(); line = ''; yy = y
    for w in words:
        test = (line + ' ' + w).strip()
        if d.textlength(test, font=f) > width_px and line:
            d.text((x, yy), line, font=f, fill=c, anchor='ls'); yy += size + gap; line = w
        else:
            line = test
    d.text((x, yy), line, font=f, fill=c, anchor='ls')
    return yy + size + gap

# 1 gancio
im, d = base(1)
T(d, 290, 'Mito vs', 88); T(d, 390, 'realtà.', 88, G)
T(d, 620, '«I professionisti', 54, WH, False)
T(d, 680, 'battono sempre il mercato»', 54, WH, False)
T(d, 900, '9 fondi su 10', 130, R)
T(d, 1000, 'no.', 90, R)
T(d, 1230, 'Dati S&P SPIVA Europe, anno 2025.', 34, Y, False); save(im, 1)

# 2 dato globale
im, d = base(2)
T(d, 290, 'Il dato globale', 72); T(d, 375, '(fondi in euro)', 60, Y, False)
T(d, 560, '71%', 220, R)
T(d, 760, 'dei fondi azionari attivi', 48, WH, False)
T(d, 820, 'in euro ha fatto peggio', 48, WH, False)
T(d, 880, "dell'indice S&P World nel 2025.", 48, WH, False)
T(d, 1230, 'Fonte: SPIVA Europe Scorecard 2025, S&P DJI.', 32, Y, False); save(im, 2)

# 3 dato Italia
im, d = base(3)
T(d, 290, 'In Italia', 72); T(d, 375, 'va peggio.', 72, G)
T(d, 560, '90%', 220, R)
T(d, 760, 'dei fondi azionari attivi', 48, WH, False)
T(d, 820, 'sui titoli italiani', 48, WH, False)
T(d, 880, "non ha battuto l'indice.", 48, WH, False)
T(d, 960, 'Solo 1 su 10 ci è riuscito.', 48, G, True)
T(d, 1230, 'Fonte: SPIVA Europe Scorecard 2025, S&P DJI.', 32, Y, False); save(im, 3)

# 4 lungo periodo
im, d = base(4)
T(d, 290, 'E non è un', 72); T(d, 375, 'anno storto.', 72, R)
card(d, 500, 460)
T(d, 580, 'Su 10 anni', 44, Y, False, 120)
T(d, 740, '98,44%', 140, R, True, 120)
T(d, 820, 'dei fondi azionari attivi', 40, WH, False, 120)
T(d, 870, "in euro non ha battuto l'indice", 40, WH, False, 120)
T(d, 920, 'azionario globale.', 40, WH, False, 120)
T(d, 1230, 'Fonte: SPIVA Europe Scorecard 2025, S&P DJI.', 32, Y, False); save(im, 4)

# 5 perché (realtà, non solo mito)
im, d = base(5)
T(d, 290, 'Perché succede?', 72)
yy = wrap(d, 80, 420, 'Le commissioni di gestione si pagano ogni anno, anche quando il fondo va peggio del mercato.', 42, 920, WH, False, 14)
card(d, yy + 30, 230, (60, 38, 60))
T(d, yy + 95, 'Pochi titoli trainano', 40, R, True, 120)
T(d, yy + 150, "l'indice: chi li sottopesa", 40, WH, False, 120)
T(d, yy + 200, 'per prudenza, resta indietro.', 40, WH, False, 120)
T(d, 1230, 'Non incompetenza: costi e concentrazione dei mercati.', 32, Y, False); save(im, 5)

# 6 non è un assoluto
im, d = base(6)
T(d, 290, 'Non è sempre così:', 64, GO)
T(d, 365, 'un\'eccezione reale.', 64)
card(d, 500, 230)
T(d, 565, 'Mercati emergenti', 44, G, True, 120)
T(d, 625, 'circa 52% dei fondi attivi', 40, WH, False, 120)
T(d, 675, "in euro ha battuto l'indice", 40, WH, False, 120)
T(d, 780, 'Dove il mercato è meno efficiente,', 38, Y, False)
T(d, 825, 'la gestione attiva ha più spazio.', 38, Y, False)
T(d, 1230, 'Fonte: SPIVA Europe Scorecard 2025, S&P DJI.', 32, Y, False); save(im, 6)

# 7 pillola
im, d = base(7)
T(d, 320, 'La pillola', 76, G)
yy = wrap(d, 80, 460, 'Battere il mercato con continuità è raro, anche per chi lo fa di mestiere. Costi ed emozioni pesano più del talento.', 46, 920, WH, True, 16)
T(d, yy + 60, 'Dati storici, non previsioni:', 36, Y, False)
T(d, yy + 105, 'il passato non garantisce il futuro.', 36, Y, False)
T(d, 1180, 'Salva e manda a chi ti dice', 42, WH, False)
T(d, 1230, 'di avere "il gestore giusto".', 42, WH, False)
T(d, 1300, 'Contenuto educativo, non è consulenza finanziaria.', 28, Y, False); save(im, 7)

print('done')
