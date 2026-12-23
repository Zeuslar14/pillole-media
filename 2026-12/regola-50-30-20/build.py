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
def stack(d, y, h, parts, total=840, x0=120):
    x = x0
    for pct, col, lab in parts:
        w = round(total * pct / 100)
        d.rectangle([x, y, x + w, y + h], fill=col)
        d.text((x + w / 2, y + h / 2), lab, font=F(40), fill=NV, anchor='mm')
        x += w

# 1 gancio
im, d = base(1)
T(d, 290, 'La regola dice 50%', 72); T(d, 375, 'ai bisogni.', 72)
T(d, 640, '66%', 300, R)
T(d, 740, 'è quanto pesano casa, cibo e trasporti', 44)
T(d, 800, 'sulla spesa media di una famiglia italiana', 44)
T(d, 1180, 'Istat, spese per consumi 2025 (8/10/2026)', 34, Y, False); save(im, 1)

# 2 cos'è
im, d = base(2)
T(d, 290, 'La regola 50/30/20', 72)
T(d, 365, 'in venti secondi.', 72, G)
T(d, 470, 'Dallo stipendio netto, ogni mese:', 44, WH, False)
for i, (p, a, b, c) in enumerate([('50%', 'Bisogni', 'affitto o mutuo, bollette, spesa', G), ('30%', 'Desideri', 'ristoranti, viaggi, abbonamenti', GO), ('20%', 'Risparmio', 'e debiti da estinguere', WH)]):
    y = 540 + i * 190; card(d, y, 165)
    d.text((120, y + 82), p, font=F(80), fill=G if i == 0 else (GO if i == 1 else WH), anchor='lm')
    d.text((380, y + 68), a, font=F(48), fill=WH, anchor='lm'); d.text((380, y + 122), b, font=F(34, False), fill=Y, anchor='lm')
T(d, 1180, 'Idea di Elizabeth Warren e Amelia Warren Tyagi,', 34, Y, False); T(d, 1225, 'libro "All Your Worth" (2005).', 34, Y, False); save(im, 2)

# 3 esempio
im, d = base(3)
T(d, 290, 'Con 1.600 € netti', 72); T(d, 375, 'al mese fa così.', 72, G)
stack(d, 470, 120, [(50, G, '50%'), (30, GO, '30%'), (20, WH, '20%')])
for i, (a, v, c) in enumerate([('Bisogni', '800 €', G), ('Desideri', '480 €', GO), ('Risparmio', '320 €', WH)]):
    y = 660 + i * 150; card(d, y, 125)
    d.text((120, y + 62), a, font=F(46), fill=Y, anchor='lm'); d.text((960, y + 62), v, font=F(72), fill=c, anchor='rm')
T(d, 1200, 'Esempio con cifre di fantasia.', 36, Y, False)
T(d, 1250, '320 € al mese sono 3.840 € l’anno.', 36, Y, False); save(im, 3)

# 4 riga difficile
im, d = base(4)
T(d, 290, 'Il problema è la riga', 72); T(d, 375, 'tra bisogno e desiderio.', 72, R)
card(d, 470, 190); T(d, 545, 'Bisogno senza dubbio', 40, G, True, 120); T(d, 610, 'affitto, bollette, spesa di base', 44, WH, False, 120)
card(d, 690, 190); T(d, 765, 'Desiderio senza dubbio', 40, GO, True, 120); T(d, 830, 'cena fuori, streaming, weekend', 44, WH, False, 120)
card(d, 910, 190, (60, 38, 60)); T(d, 985, 'Zona grigia', 40, R, True, 120); T(d, 1050, 'telefono, auto, palestra, caffè', 44, WH, False, 120)
T(d, 1190, 'È lì che il budget si decide.', 46); save(im, 4)

# 5 dati Istat
im, d = base(5)
T(d, 290, 'Cosa spendono davvero', 68); T(d, 370, 'le famiglie italiane.', 68, G)
T(d, 440, 'Spesa media: 2.782 € al mese (2025)', 40, Y, False)
rows = [('Abitazione ed energia', 36.0, R), ('Alimentari e bevande', 19.8, GO), ('Trasporti', 10.6, G)]
for i, (a, v, c) in enumerate(rows):
    y = 500 + i * 165
    T(d, y + 40, a, 40, WH, False, 80)
    d.rounded_rectangle([80, y + 62, 80 + int(v / 40 * 700), y + 122], 14, fill=c)
    d.text((960, y + 112), f'{v:.1f}%'.replace('.', ','), font=F(64), fill=c, anchor='rs')
T(d, 1040, 'Insieme: 66,4% della spesa', 56, R)
T(d, 1110, 'La regola dice 50%.', 56)
T(d, 1215, 'Quote sulla spesa, non sul reddito.', 34, Y, False); save(im, 5)

# 6 caveat
im, d = base(6)
T(d, 290, 'Attenzione:', 72, GO); T(d, 375, 'non è un confronto 1 a 1.', 72)
for i, (a, b) in enumerate([('Sono quote di spesa', 'non di stipendio netto: chi risparmia, spende di meno'), ('Media di tutte le famiglie', 'dai single ai nuclei con figli, affitto o casa di proprietà'), ('La casa include gli affitti figurativi', 'cioè quanto "pagherebbe" chi vive in casa sua (Istat)')]):
    y = 470 + i * 235; card(d, y, 205)
    T(d, y + 80, a, 42, WH, True, 120)
    f = F(32, False); words = b.split(); line = ''; yy = y + 130
    for w in words:
        if d.textlength(line + ' ' + w, font=f) > 800: d.text((120, yy), line.strip(), font=f, fill=Y, anchor='ls'); yy += 42; line = ''
        line += ' ' + w
    d.text((120, yy), line.strip(), font=f, fill=Y, anchor='ls')
T(d, 1230, 'Un dato medio non è il tuo budget.', 36, Y, False); save(im, 6)

# 7 adattarla
im, d = base(7)
T(d, 290, 'Se i bisogni pesano', 72); T(d, 375, 'il 65%, si adatta.', 72, G)
T(d, 450, 'Sempre 1.600 € netti, cifre di fantasia', 38, Y, False)
stack(d, 500, 120, [(65, R, '65%'), (15, GO, '15%'), (20, WH, '20%')])
for i, (a, v, c) in enumerate([('Bisogni', '1.040 €', R), ('Desideri', '240 €', GO), ('Risparmio', '320 €', WH)]):
    y = 690 + i * 140; card(d, y, 115)
    d.text((120, y + 58), a, font=F(44), fill=Y, anchor='lm'); d.text((960, y + 58), v, font=F(68), fill=c, anchor='rm')
T(d, 1170, 'Anche le guide la presentano come traccia:', 34, Y, False)
T(d, 1215, 'il 20% è un obiettivo, non una soglia.', 34, Y, False); save(im, 7)

# 8 sintesi
im, d = base(8)
T(d, 290, 'Una bussola,', 76); T(d, 380, 'non una legge.', 76, G)
for i, t in enumerate(['Parti dal netto che entra davvero.', 'Misura i bisogni: 50%, 60%, di più?', 'Decidi la quota di risparmio prima del resto.']):
    y = 480 + i * 170; card(d, y, 140)
    d.ellipse([110, y + 35, 180, y + 105], fill=G); d.text((145, y + 70), str(i + 1), font=F(44), fill=NV, anchor='mm')
    T(d, y + 85, t, 36, WH, True, 215)
T(d, 1075, 'Se i bisogni sono già oltre metà,', 44); T(d, 1135, 'il problema non è solo disciplina:', 44); T(d, 1195, 'sono i numeri da guardare.', 44, G)
T(d, 1270, 'Contenuto educativo, non è consulenza finanziaria.', 30, Y, False); save(im, 8)
print('ok')
