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

# 1 gancio
im, d = base(1)
T(d, 290, 'Prima di investire:', 60)
T(d, 365, 'il fondo di', 72); T(d, 445, 'emergenza.', 72, G)
T(d, 700, 'Non è un investimento.', 48, WH, False)
T(d, 760, 'È il motivo per cui non dovrai', 48, WH, False)
T(d, 820, 'venderne uno in perdita.', 48, WH, False)
T(d, 1230, "Fonte: justETF, QuiFinanza, Fisco Investimenti, Swissquote.", 30, Y, False); save(im, 1)

# 2 quanto
im, d = base(2)
T(d, 290, 'Quanto', 72); T(d, 375, 'mettere da parte.', 64, G)
card(d, 500, 300)
T(d, 580, 'Da 3 a 6 mensilità', 60, G, True, 120)
T(d, 660, 'di spese essenziali', 48, WH, False, 120)
T(d, 730, '(più, 6-12, se il reddito è variabile', 36, Y, False, 120)
T(d, 775, 'o da lavoro autonomo)', 36, Y, False, 120)
T(d, 1230, 'Fonte: Fisco Investimenti, curvo.eu, Swissquote (2026).', 32, Y, False); save(im, 2)

# 3 errore 1: spese non stipendio
im, d = base(3)
T(d, 290, 'Errore comune:', 64, GO)
T(d, 365, 'si usa lo stipendio,', 60)
T(d, 430, 'non le spese.', 60, R)
T(d, 560, 'Stipendio netto 1.600 €, spese reali 1.200 €', 36, Y, False)
for i, (lab, v1, v2, c1, c2) in enumerate([('Sulle SPESE (corretto)', '3.600 €', '7.200 €', G, G), ('Sullo STIPENDIO (sbagliato)', '4.800 €', '9.600 €', R, R)]):
    y = 630 + i * 210; card(d, y, 180)
    T(d, y + 55, lab, 34, WH, False, 120)
    f56 = F(56)
    d.text((120, y + 140), v1, font=f56, fill=c1, anchor='lm')
    w1 = d.textlength(v1, font=f56)
    d.text((120 + w1 + 16, y + 148), '/ 3 mesi', font=F(26, False), fill=Y, anchor='lm')
    d.text((580, y + 140), v2, font=f56, fill=c2, anchor='lm')
    w2 = d.textlength(v2, font=f56)
    d.text((580 + w2 + 16, y + 148), '/ 6 mesi', font=F(26, False), fill=Y, anchor='lm')
T(d, 1230, 'Esempio di fantasia. Fonte: justETF Academy.', 32, Y, False); save(im, 3)

# 4 dove tenerlo
im, d = base(4)
T(d, 290, 'Dove tenerlo:', 72)
T(d, 375, 'liquido, non investito.', 56, G)
card(d, 500, 200)
T(d, 565, 'Sì: conto corrente,', 42, G, True, 120)
T(d, 625, 'conto deposito svincolabile', 42, WH, False, 120)
card(d, 730, 200, (60, 38, 38))
T(d, 795, 'No: azioni, ETF, fondi', 42, R, True, 120)
T(d, 855, 'quando serve, il mercato può essere giù', 38, WH, False, 120)
T(d, 1230, 'Fonte: Fisco Investimenti (2026).', 32, Y, False); save(im, 4)

# 5 perché prima del PAC
im, d = base(5)
T(d, 290, 'Perché prima', 72); T(d, 375, 'del PAC in ETF.', 72, G)
T(d, 500, 'Senza fondo di emergenza,', 44, WH, False)
T(d, 560, "un imprevisto ti costringe a:", 44, WH, False)
card(d, 650, 230, (60, 38, 38))
T(d, 715, 'vendere gli ETF nel momento', 40, R, True, 120)
T(d, 765, 'sbagliato (magari in perdita),', 40, WH, False, 120)
T(d, 815, 'o indebitarti per coprire la spesa.', 40, WH, False, 120)
T(d, 1230, 'Logica, non un dato misurato.', 32, Y, False); save(im, 5)

# 6 pillola
im, d = base(6)
T(d, 320, 'La pillola', 76, G)
T(d, 460, 'Il fondo di emergenza non rende,', 44, WH, False)
T(d, 515, 'ti protegge. Prima la riserva,', 44, WH, False)
T(d, 570, 'poi il piano di investimento.', 44, WH, False)
T(d, 1180, 'Salva questo post', 46, WH, True)
T(d, 1240, 'e condividilo con chi inizia a investire.', 42, WH, False)
T(d, 1300, 'Contenuto educativo, non è consulenza finanziaria.', 28, Y, False); save(im, 6)

print('done')
