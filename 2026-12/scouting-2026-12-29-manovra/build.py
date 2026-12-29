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
def save(im, n):
    im.save(f'{D}/slide-0{n}.png'); im.save(f'{D}/slide-0{n}.jpg', quality=92)
def stack(d, y, h, parts, total=840, x0=120):
    x = x0
    for pct, col, lab in parts:
        w = round(total * pct / 100)
        d.rectangle([x, y, x + w, y + h], fill=col)
        d.text((x + w / 2, y + h / 2), lab, font=F(40), fill=NV, anchor='mm')
        x += w


# 1 gancio
im, d = base(1)
T(d, 300, 'Manovra 2027:', 80); T(d, 395, 'meno tasse,', 80); T(d, 490, 'ma a tempo.', 80, R)
T(d, 800, '500 €', 280, G)
T(d, 900, 'lo sconto Irpef massimo,', 46); T(d, 960, 'valido solo nel 2027', 46)
T(d, 1180, 'Cosa cambia in tasca, in 5 slide', 34, Y, False); save(im, 1)

# 2 Irpef
im, d = base(2)
T(d, 290, 'Irpef: il 33% arriva', 72); T(d, 375, 'fino a 55.000 €.', 72, G)
T(d, 470, 'Tra 50.000 e 55.000 € si passa dal 43% al 33%.', 40, WH, False)
T(d, 560, 'Quanto risparmi nel 2027', 40, Y, False)
for i, (a, v, c) in enumerate([('Imponibile 45.000 €', '0 €', R), ('Imponibile 52.000 €', '200 €', GO), ('55.000 € e oltre', 'fino a 500 €', G)]):
    y = 610 + i * 160; card(d, y, 135)
    d.text((120, y + 67), a, font=F(42), fill=WH, anchor='lm'); d.text((960, y + 67), v, font=F(58), fill=c, anchor='rm')
T(d, 1160, 'Sotto i 50.000 € non cambia nulla in più.', 42)
T(d, 1215, 'Calcolo sulla sola quota oltre 50.000 €.', 32, Y, False); save(im, 2)

# 3 under 30 e quota 64
im, d = base(3)
T(d, 290, 'Due novità con', 72); T(d, 375, 'paletti stretti.', 72, GO)
card(d, 450, 350); T(d, 530, 'Under 30', 56, G, True, 120)
T(d, 600, 'Primo posto fisso nel privato', 40, WH, False, 120); T(d, 655, 'nel 2026 o 2027: Irpef sul 70%', 40, WH, False, 120)
T(d, 710, 'del reddito, fino a 40.000 €.', 40, WH, False, 120); T(d, 765, 'Vale sui redditi 2027.', 36, Y, False, 120)
card(d, 830, 350); T(d, 910, 'Quota 64', 56, GO, True, 120)
T(d, 980, '64 anni e 39 di contributi', 40, WH, False, 120); T(d, 1035, '(38 per le donne). Assegno tutto', 40, WH, False, 120)
T(d, 1090, 'contributivo. Domande entro', 40, WH, False, 120); T(d, 1145, 'il 30 aprile 2027.', 40, WH, False, 120)
save(im, 3)

# 4 bollo e affitti
im, d = base(4)
T(d, 290, 'Auto e affitto.', 72)
card(d, 380, 370); T(d, 500, '80 kW', 110, G, True, 120)
T(d, 580, 'Dal 2027 niente bollo per un’auto', 40, WH, False, 120); T(d, 635, 'a benzina, diesel o ibrida fino a 80 kW,', 40, WH, False, 120)
T(d, 690, 'una sola a persona.', 40, WH, False, 120)
card(d, 790, 370); T(d, 910, '5%', 110, GO, True, 120)
T(d, 990, 'Cedolare secca sui nuovi contratti', 40, WH, False, 120); T(d, 1045, 'a canone concordato del 2027.', 40, WH, False, 120)
T(d, 1100, '1% se l’inquilino ha meno di 36 anni.', 40, WH, False, 120)
save(im, 4)

# 5 la scadenza
im, d = base(5)
T(d, 290, 'La data da segnare:', 68); T(d, 415, '31/12/2027.', 100, R)
T(d, 520, 'Lo sconto Irpef oltre i 50.000 €', 44, WH, False)
T(d, 580, 'per ora finisce lì.', 44, WH, False)
T(d, 680, 'Anche quello per gli under 30', 44, WH, False); T(d, 740, 'riguarda i redditi 2027.', 44, WH, False)
card(d, 820, 300); T(d, 900, 'Nel tuo budget', 40, G, True, 120)
T(d, 965, 'Uno sconto che scade non è', 46, WH, True, 120); T(d, 1025, 'un aumento di stipendio.', 46, WH, True, 120)
T(d, 1085, 'Non ci costruire una rata sopra.', 38, Y, False, 120)
save(im, 5)

# 6 sintesi
im, d = base(6)
T(d, 290, 'In pratica.', 72, G)
for i, s in enumerate(['Guarda il tuo imponibile, non il netto.', 'Controlla i kW sul libretto (riga P.2).', 'Under 30: verifica data di assunzione.', 'Segna quali sconti hanno una scadenza.']):
    y = 390 + i * 150; card(d, y, 125)
    d.text((120, y + 62), s, font=F(40), fill=WH, anchor='lm'); assert d.textlength(s, font=F(40)) < 850
T(d, 1100, 'Contenuto educativo,', 44, GO); T(d, 1160, 'non è consulenza finanziaria.', 44, GO)
T(d, 1240, 'Fonti: Quotidiano Nazionale, TGCOM24, QuiFinanza, Sky TG24.', 28, Y, False); save(im, 6)
