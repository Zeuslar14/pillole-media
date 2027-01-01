#!/usr/bin/env python3
"""Reel di @pillolediwallstreet: dal copione (JSON) al video mp4, 0 crediti.

  python3 reel.py copione.json uscita.mp4     crea il video e controlla tutto
  python3 reel.py copione.json uscita.mp4 --senza-voce     stesso copione, solo musica ed effetti
  python3 reel.py controlla video.mp4         ricontrolla un video gia' fatto

Scrive anche uscita_anteprima.png (un fotogramma per cambio): va guardata sempre.
Video 1080x1920 a 30 fps, grafica della pagina, musica ed effetti generati qui
(originali, nessun diritto d'autore). Serve: Pillow, numpy, ffmpeg. Voce narrante italiana
gratis con voce.py (stessa cartella): "voce":"uomo" e un "parlato" nelle scene.
Se c'e' la voce, su Instagram va messa l'etichetta AI (isAiGenerated true).

COPIONE
{
 "fonti": "Istat (8/10/2026), Moneyfarm (12/10/2026)",      obbligatorio
 "voce":  "uomo",                                           facoltativo: uomo (voce della pagina), donna
 "nota":  "Esempio di fantasia",                            facoltativo, in piccolo su ogni scena (o dentro una scena sola)
 "scene": [
  {"tipo":"gancio","sopra":"La regola","grande":"50/30/20","sotto":"non torna quasi mai","colore":"oro",
   "parlato":"La regola cinquanta, trenta, venti non torna quasi mai."},
  {"tipo":"testo","righe":["Prima riga",["Riga colorata","rosso"]]},
  {"tipo":"numero","sopra":"Una famiglia spende","valore":2782,"unita":" EUR","sotto":"al mese","colore":"oro","decimali":0},
  {"tipo":"barre","titolo":"Dove vanno","voci":[["Casa",36.0,"36%","rosso"],["Cibo",19.8,"19,8%","oro"]],"massimo":100,"sotto":"Insieme 66,4%"},
  {"tipo":"colonne","titolo":"Giorno 1","voci":[["Indice",99,"99 EUR","grigio"],["ETF 2x",96,"96 EUR","oro"]],"sotto":""},
  {"tipo":"linea","titolo":"Salesforce","punti":[213.5,194.5,180.2],"da":"30/10","a":"4/12/2026","unita":" $","colore":"rosso","decimali":2},
  {"tipo":"elenco","titolo":"Tre errori","voci":["Primo","Secondo","Terzo"]},
  {"tipo":"quiz","domanda":"Quanto ti resta?","opzioni":["100 EUR","98 EUR","96 EUR"],"giusta":3,
   "parlato":"Quanto ti resta?","parlato_risposta":"Novantasei euro."},
  {"tipo":"finale","grande":"Il 20% e' un obiettivo.","sotto":"Non una soglia.","domanda":"Tu a quanto arrivi?"}
 ]
}
"EUR" diventa il simbolo dell'euro. Colori: bianco, oro, verde, rosso, grigio. La prima scena e' il
gancio, l'ultima il finale (fonti e disclaimer li mette il programma). "massimo" nelle barre e' il valore
della barra piena (100 per le percentuali; se manca, la voce piu' grande). "durata" in secondi e'
facoltativa: di norma la calcola il programma in base a quanto c'e' da leggere.
"parlato": una frase breve per scena, numeri e simboli in lettere ("trentasei per cento"), che
racconta la scena senza leggere parola per parola quello che c'e' scritto.
"""
import json, math, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
ALTO, BASSO = 300, 1500          # zona sicura: sotto ci sono nome, caption e tasti di Instagram
LARGO = 900                      # larghezza massima dei testi
COL = {"bianco": (255, 255, 255), "oro": (250, 204, 21), "verde": (34, 197, 94),
       "rosso": (248, 113, 113), "grigio": (160, 174, 200)}
NAVY = (11, 21, 48)
DISCLAIMER = "Contenuto educativo, non è consulenza finanziaria."
MIN_PX = 44
DURATA = (12, 20)                # secondi; obiettivo 15-18 (Luigi, 1/01/2027: chi guarda si ferma in media 6-7 secondi)


class Stop(Exception):
    pass


def font_dir():
    for d in ("/usr/share/fonts/truetype/google-fonts/", os.path.dirname(os.path.abspath(__file__)) + "/"):
        if os.path.exists(d + "Poppins-Bold.ttf"):
            return d, "Poppins-Bold.ttf", "Poppins-Medium.ttf"
    for d in ("/usr/share/fonts/truetype/liberation/", "/usr/share/fonts/truetype/liberation2/"):
        if os.path.exists(d + "LiberationSans-Bold.ttf"):
            return d, "LiberationSans-Bold.ttf", "LiberationSans-Regular.ttf"
    raise Stop("carattere Poppins o Liberation Sans non trovato")


FD, FB, FM = font_dir()
_f = {}


def F(s, bold=True):
    k = (int(s), bold)
    if k not in _f:
        _f[k] = ImageFont.truetype(FD + (FB if bold else FM), int(s))
    return _f[k]


def euro(t):
    return re.sub(r"\bEUR\b", "€", str(t))


def num(v, dec=0):
    return f"{v:,.{dec}f}".replace(",", "#").replace(".", ",").replace("#", ".")


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def pop(x):
    """entrata con leggero rimbalzo"""
    x = max(0.0, min(1.0, x))
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def misura(t, s, bold=True):
    return F(s, bold).getlength(t)


def adatta(t, s, largo=LARGO, righe=2, minimo=MIN_PX, bold=True):
    """a capo e, se serve, carattere piu' piccolo; mai sotto il minimo"""
    t = re.sub(r"(\d) ([€$%])", "\\1\u00a0\\2", euro(t).strip())        # cifra e simbolo restano sulla stessa riga
    while True:
        out, cur = [], ""
        for p in t.split(" "):
            n = (cur + " " + p).strip()
            if cur and misura(n, s, bold) > largo:
                out.append(cur); cur = p
            else:
                cur = n
        out.append(cur)
        if len(out) <= righe and all(misura(r, s, bold) <= largo for r in out):
            if len(out) == 2 and len(out[1].split(" ")) == 1 and len(out[0].split(" ")) > 2:   # niente parola sola
                a = out[0].split(" ")
                n = a[-1] + " " + out[1]
                if misura(n, s, bold) <= largo:
                    out = [" ".join(a[:-1]), n]
            return out, s
        s -= 2
        if s < minimo:
            raise Stop(f"TESTO TROPPO LUNGO, accorcialo: «{t}»")


# ---------- sfondo ----------
def sfondi():
    y = np.linspace(0, 1, H)[:, None, None]
    a, b = np.array(NAVY, float), np.array((19, 41, 107), float)
    base = np.repeat(a + (b - a) * y, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    out = []
    for k in range(24):                                  # luce che si muove piano: lo schermo non e' mai fermo
        an = 2 * math.pi * k / 24
        cx, cy = W * (0.5 + 0.38 * math.cos(an)), H * (0.45 + 0.28 * math.sin(an))
        g = np.exp(-(((xx - cx) / 520) ** 2 + ((yy - cy) / 620) ** 2))[:, :, None]
        out.append(Image.fromarray(np.clip(base + g * np.array((16, 34, 74)), 0, 255).astype("uint8")))
    return out


class Tela:
    def __init__(self, img):
        self.im = img
        self.d = ImageDraw.Draw(img, "RGBA")

    def testo(self, x, y, t, s, c="bianco", bold=True, a=1.0, anchor="mm"):
        rgb = COL[c] if isinstance(c, str) else c
        self.d.text((x, y), t, font=F(s, bold), fill=(*rgb, int(255 * max(0, min(1, a)))), anchor=anchor)

    def box(self, r, c, raggio=36, bordo=None, sp=5, a=1.0):
        al = int(255 * max(0, min(1, a)))
        self.d.rounded_rectangle([int(v) for v in r], raggio, fill=(*c, al) if c else None,
                                 outline=(*bordo, al) if bordo else None, width=sp)


# ---------- scene: ognuna prepara tutto prima (cosi' gli errori escono subito) ----------
class Scena:
    def __init__(self, q, i):
        self.q, self.i, self.ev = q, i, []               # ev = (secondo, tipo di suono)
        self.cambi = []                                  # istanti in cui compare qualcosa
        getattr(self, "prep_" + q["tipo"])()
        if q.get("durata"):
            self.dur = max(float(q["durata"]), max(self.cambi, default=0) + 0.9)
        self.k, self.voci = 1.0, []                       # k = quanto rallenta la scena per stare dietro alla voce
        self._voce()
        self.dur = round(self.dur * FPS) / FPS

    def _voce(self):
        x, r = self.q.get("_parlato"), self.q.get("_risposta")
        if self.q["tipo"] == "quiz":                      # il conto parte quando la domanda e' finita
            if x is not None:
                ritardo = max(0.0, 0.15 + len(x) / SR + 0.1 - self.tc)
                self.voci.append((0.15, x))
                self.cambi = [c + ritardo if c >= self.tc else c for c in self.cambi]
                self.ev = [(c + ritardo if c >= self.tc else c, t) for c, t in self.ev]
                self.tc += ritardo; self.tr += ritardo; self.dur += ritardo
            if r is not None:
                self.voci.append((self.tr + 0.35, r))
                self.dur = max(self.dur, self.tr + 0.35 + len(r) / SR + 0.35)
            return
        if x is not None:
            serve = 0.12 + len(x) / SR + 0.3
            if serve > self.dur:
                self.k = serve / self.dur
                if self.k > 1.9:
                    raise Stop(f"scena {self.i + 1}: parlato troppo lungo per quello che si vede, accorcialo o dividi la scena")
                self.dur = serve
                self.cambi = [c * self.k for c in self.cambi]
                self.ev = [(c * self.k, t) for c, t in self.ev]
            self.voci.append((0.12, x))

    def c(self, k="colore", d="oro"):
        v = self.q.get(k, d)
        if v not in COL:
            raise Stop(f"scena {self.i + 1}: colore «{v}» non valido")
        return v

    def quando(self, t, suono="pop"):
        self.cambi.append(t)
        if suono:
            self.ev.append((t, suono))

    # blocchi di testo che entrano uno alla volta, centrati nella zona sicura
    def _blocchi(self, blocchi, primo=0.0, passo=None):
        """blocchi = [(testo, grandezza, colore, grassetto, righe massime)]"""
        self.b, h = [], 0
        t = primo
        for k, (tx, s, co, bo, nr) in enumerate(blocchi):
            r, s2 = adatta(tx, s, righe=nr, bold=bo)
            alt = len(r) * s2 * 1.18
            self.b.append([r, s2, co, bo, h, t])
            h += alt + 44
            self.quando(t, "pop" if k else "colpo" if self.i == 0 else "pop")
            t += passo or max(0.75, 0.34 + 0.19 * len(" ".join(r).split()))
        h -= 44
        if h > BASSO - ALTO:
            raise Stop(f"scena {self.i + 1}: troppo testo, dividila in due")
        y0 = ALTO + (BASSO - ALTO - h) / 2
        for x in self.b:
            x[4] += y0
        self.fine = t
        return y0, h

    def _disegna(self, T, t):
        for r, s, co, bo, y, t0 in self.b:
            p = (t - t0) / 0.28
            if p <= 0:
                continue
            sc = pop(p)
            for j, riga in enumerate(r):
                yy = y + (j + 0.5) * s * 1.18 + (1 - min(1, sc)) * 60
                T.testo(W / 2, yy, riga, max(8, s * min(1.06, max(0.6, sc))), co, bo, a=min(1, p * 1.6))

    # --- tipi ---
    def prep_gancio(self):
        q = self.q
        b = []
        if q.get("sopra"):
            b.append((q["sopra"], 84, "bianco", True, 2))
        b.append((q["grande"], 210 if len(euro(q["grande"])) < 10 else 150, self.c(), True, 2))
        if q.get("sotto"):
            b.append((q["sotto"], 84, "bianco", True, 2))
        self._blocchi(b, 0.0, 0.45)
        self.kg = 1 if q.get("sopra") else 0
        self.ev, self.cambi = [(0.0, "colpo"), (0.7, "sale")], [0.0, 0.7]
        self.dur = max(2.4, 1.0 + 0.24 * sum(len(" ".join(x[0]).split()) for x in self.b))

    def dis_gancio(self, T, t):
        """tutto leggibile dal primo fotogramma: Instagram lo usa come copertina"""
        for k, (r, s, co, bo, y, _) in enumerate(self.b):
            z = 1 + 0.10 * math.exp(-t * 7) * math.cos(t * 16) if k == self.kg else 1
            for j, riga in enumerate(r):
                T.testo(W / 2, y + (j + 0.5) * s * 1.18, riga, s * z, co, bo)
            if k == self.kg and t > 0.7:
                p, yy, lw = ease((t - 0.7) / 0.5), y + len(r) * s * 1.18 + 6, max(misura(x, s, bo) for x in r)
                T.box([W / 2 - lw / 2, yy, W / 2 - lw / 2 + lw * p, yy + 14], COL["bianco"], 7)

    def prep_testo(self):
        b = []
        for r in self.q["righe"]:
            tx, co = (r, "bianco") if isinstance(r, str) else (r[0], r[1])
            if co not in COL:
                raise Stop(f"scena {self.i + 1}: colore «{co}» non valido")
            b.append((tx, 92 if co != "grigio" else 62, co, co != "grigio", 3))
        if len(b) > 4:
            raise Stop(f"scena {self.i + 1}: al massimo 4 righe, dividila in due")
        self._blocchi(b)
        self.dur = self.fine + 0.9

    dis_testo = _disegna

    def prep_numero(self):
        q = self.q
        dec = int(q.get("decimali", 0))
        self.v, self.dec, self.un = float(q["valore"]), dec, euro(q.get("unita", ""))
        self.pre = euro(q.get("prima", ""))
        b = []
        if q.get("sopra"):
            b.append((q["sopra"], 80, "bianco", True, 2))
        b.append((self.pre + num(self.v, dec) + self.un, 190, self.c(), True, 1))
        self.kn = len(b) - 1
        if q.get("sotto"):
            b.append((q["sotto"], 72, "bianco", True, 3))
        self._blocchi(b, 0.0, 0.5)
        self.b[-1][5] = 1.5 if q.get("sotto") else self.b[-1][5]
        t0 = self.b[self.kn][5]
        self.ev = [(t0 + 0.1 * k, "tic") for k in range(9)] + [(t0 + 0.95, "ding")]
        if q.get("sotto"):
            self.ev.append((1.5, "pop"))
        self.cambi = [0.0, t0, t0 + 0.95] + ([1.5] if q.get("sotto") else [])
        self.dur = 2.6 + 0.2 * sum(len(" ".join(x[0]).split()) for x in self.b[self.kn + 1:])

    def dis_numero(self, T, t):
        b = self.b[self.kn]
        v = self.v * ease((t - b[5]) / 0.95)
        vero, b[0] = b[0], [self.pre + num(v, self.dec) + self.un]
        self._disegna(T, t)
        b[0] = vero

    def _titolo(self, y=ALTO + 70):
        r, s = adatta(self.q["titolo"], 84, righe=2)
        self.tit = (r, s, y)
        self.quando(0.0, "pop")
        return y + len(r) * s * 1.15

    def _dis_titolo(self, T, t):
        r, s, y = self.tit
        p = ease(t / 0.28)
        for j, x in enumerate(r):
            T.testo(W / 2, y + j * s * 1.15 - (1 - p) * 40, x, s, "bianco", a=p)

    def _sotto(self, t0):
        self.so = None
        if self.q.get("sotto"):
            r, s = adatta(self.q["sotto"], 72, righe=2)
            self.so = (r, s, t0)
            self.quando(t0, "ding")
            return len(r) * s * 1.15
        return 0

    def _dis_sotto(self, T, t, c="oro"):
        if self.so and t > self.so[2]:
            r, s, t0 = self.so
            p = pop((t - t0) / 0.28)
            for j, x in enumerate(r):
                T.testo(W / 2, BASSO - 40 - (len(r) - 1 - j) * s * 1.15, x, max(8, s * min(1.05, max(.6, p))),
                        self.q.get("colore_sotto", c), a=min(1, p))

    def prep_barre(self):
        v = self.q["voci"]
        if not 2 <= len(v) <= 5:
            raise Stop(f"scena {self.i + 1}: da 2 a 5 barre")
        y = self._titolo() + 40
        sotto = self._sotto(0.45 + 0.65 * len(v) + 0.5)
        fondo = BASSO - (sotto + 60 if sotto else 40)
        self.passo = min(250, (fondo - y) / len(v))
        if self.passo < 170:
            raise Stop(f"scena {self.i + 1}: troppe barre o testi troppo lunghi")
        libero = fondo - y - self.passo * len(v)
        self.y0 = y + max(0, min(120, libero / 2))
        for k, x in enumerate(v):
            if misura(euro(x[0]), 54) + misura(euro(x[2]), 72) > LARGO - 20:
                raise Stop(f"scena {self.i + 1}: voce troppo lunga «{x[0]}»")
            self.quando(0.45 + 0.65 * k)
        self.dur = 0.45 + 0.65 * len(v) + (2.3 if self.so else 1.4)

    def dis_barre(self, T, t):
        self._dis_titolo(T, t)
        v = self.q["voci"]
        mx = float(self.q.get("massimo") or max(abs(float(x[1])) for x in v))
        for k, x in enumerate(v):
            p = ease((t - 0.45 - 0.65 * k) / 0.6)
            if p <= 0:
                continue
            y = self.y0 + k * self.passo
            co = COL[x[3] if len(x) > 3 else "oro"]
            T.testo(90, y + 34, euro(x[0]), 54, "bianco", a=p, anchor="lm")
            T.testo(W - 90, y + 34, euro(x[2]), 72, co, a=p, anchor="rm")
            T.box([90, y + 90, W - 90, y + 154], (28, 44, 96), 32, a=p)
            T.box([90, y + 90, 90 + max(64, (W - 180) * min(1, abs(float(x[1])) / mx) * p), y + 154], co, 32)
        self._dis_sotto(T, t)

    def prep_colonne(self):
        v = self.q["voci"]
        if not 2 <= len(v) <= 3:
            raise Stop(f"scena {self.i + 1}: 2 o 3 colonne")
        self.y0 = self._titolo() + 110
        fine = 0.4 + 0.65 * len(v) + 0.3                  # le colonne salgono una alla volta
        self.yb = BASSO - 110 - self._sotto(fine)
        for k in range(len(v)):
            self.quando(0.4 + 0.65 * k, "sale" if k == 0 else "pop")
        self.fv = 72
        while max(misura(euro(x[2]), self.fv) for x in v) > LARGO / len(v) - 16:
            self.fv -= 2
        for x in v:
            if self.fv < 46 or misura(euro(x[0]), 46) > LARGO / len(v) - 10:
                raise Stop(f"scena {self.i + 1}: scritta troppo lunga in «{x[0]}»")
        self.dur = fine + (1.9 if self.so else 1.3)

    def dis_colonne(self, T, t):
        self._dis_titolo(T, t)
        v = self.q["voci"]
        mx = max(float(x[1]) for x in v)
        lar = min(290, LARGO / len(v) - 50)
        for k, x in enumerate(v):
            p = ease((t - 0.4 - 0.65 * k) / 0.7)
            if p > 0:
                cx = W / 2 + (k - (len(v) - 1) / 2) * (LARGO / len(v))
                h = (self.yb - self.y0) * float(x[1]) / mx * p
                co = COL[x[3] if len(x) > 3 else "oro"]
                T.box([cx - lar / 2, self.yb - max(h, 40), cx + lar / 2, self.yb], co, 28)
                T.testo(cx, self.yb - max(h, 40) - 52, euro(x[2]), self.fv, "bianco", a=min(1, p * 1.3))
                T.testo(cx, self.yb + 48, euro(x[0]), 46, co, a=p)
        self._dis_sotto(T, t)

    def prep_linea(self):
        if len(self.q["punti"]) < 2:
            raise Stop(f"scena {self.i + 1}: servono almeno 2 punti")
        self.y0 = self._titolo() + 120
        self.yb = BASSO - 150 - self._sotto(2.5)
        self.quando(0.35, "sale")
        self.quando(2.05, "ding" if not self.so else None)
        self.dur = 4.3 if self.so else 3.2

    def dis_linea(self, T, t):
        self._dis_titolo(T, t)
        q, pt = self.q, [float(x) for x in self.q["punti"]]
        lo, hi = min(pt), max(pt)
        rg = (hi - lo) or 1
        co = COL[self.c("colore", "verde" if pt[-1] >= pt[0] else "rosso")]
        for g in range(4):
            y = self.y0 + (self.yb - self.y0) * g / 3
            T.d.line([(90, y), (W - 90, y)], fill=(70, 90, 150, 110), width=2)
        p = max(0.0, min(1.0, (t - 0.35) / 1.7))
        p = p * p * (3 - 2 * p)
        n = (len(pt) - 1) * p
        xy = lambda f: (90 + (W - 180) * f / (len(pt) - 1),
                        self.yb - (self.yb - self.y0) * ((pt[int(f)] + (pt[min(int(f) + 1, len(pt) - 1)] - pt[int(f)]) * (f - int(f))) - lo) / rg)
        pti = [xy(k) for k in range(int(n) + 1)] + [xy(n)]
        if p > 0:
            T.d.line(pti, fill=(*co, 255), width=12, joint="curve")
            x, y = pti[-1]
            T.d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(255, 255, 255, 255))
            k = int(n)
            val = pt[k] + (pt[min(k + 1, len(pt) - 1)] - pt[k]) * (n - k)
            s = num(val, int(q.get("decimali", 0))) + euro(q.get("unita", ""))
            lw = misura(s, 64) / 2
            cx = min(W - 90 - lw, max(90 + lw, x))         # il numero sta sopra la linea, mai addosso
            su = min([b for a, b in pti if abs(a - cx) < lw + 40] + [y] + [xy(g / 10)[1] for g in range(int(n * 10) + 1) if abs(xy(g / 10)[0] - cx) < lw + 30])
            T.testo(cx, max(self.y0 - 60, su - 62), s, 64, "bianco")
        T.testo(90, self.yb + 60, euro(q.get("da", "")), 44, "grigio", False, anchor="lm")
        T.testo(W - 90, self.yb + 60, euro(q.get("a", "")), 44, "grigio", False, anchor="rm")
        self._dis_sotto(T, t)

    def prep_elenco(self):
        v = self.q["voci"]
        if not 2 <= len(v) <= 4:
            raise Stop(f"scena {self.i + 1}: da 2 a 4 voci")
        y = self._titolo() + 50
        self.y0, self.passo = y, min(270, (BASSO - y) / len(v))
        self.v, t = [], 0.5
        for x in v:
            r, s = adatta(x, 58, largo=LARGO - 200, righe=2)
            self.v.append((r, s, t))
            self.quando(t)
            t += max(0.95, 0.4 + 0.2 * len(x.split()))
        self.dur = t + 0.7

    def dis_elenco(self, T, t):
        self._dis_titolo(T, t)
        for k, (r, s, t0) in enumerate(self.v):
            p = (t - t0) / 0.3
            if p <= 0:
                continue
            e = ease(p)
            y, dx = self.y0 + k * self.passo, (1 - e) * 200
            T.box([90 + dx, y, W - 90 + dx, y + self.passo - 34], (24, 44, 100), 36, COL["oro"], 4, a=e)
            cy = y + (self.passo - 34) / 2
            T.d.ellipse([124 + dx, cy - 44, 212 + dx, cy + 44], fill=(*COL["oro"], int(255 * e)))
            T.testo(168 + dx, cy, str(k + 1), 54, NAVY, a=e)
            for j, x in enumerate(r):
                T.testo(246 + dx, cy + (j - (len(r) - 1) / 2) * s * 1.15, x, s, "bianco", a=e, anchor="lm")

    def prep_quiz(self):
        q = self.q
        if not 2 <= len(q["opzioni"]) <= 4 or not 1 <= int(q["giusta"]) <= len(q["opzioni"]):
            raise Stop(f"scena {self.i + 1}: quiz con 2-4 opzioni e «giusta» da 1 in su")
        q["titolo"] = q["domanda"]
        self.y0 = self._titolo() + 40
        n = len(q["opzioni"])
        self.passo = min(215, (BASSO - 300 - self.y0) / n)
        self.op = [adatta(x, 66, largo=LARGO - 230, righe=1)[0][0] for x in q["opzioni"]]
        self.fs = min(adatta(x, 66, largo=LARGO - 230, righe=1)[1] for x in q["opzioni"])
        for k in range(n):
            self.quando(0.5 + 0.4 * k)
        self.tc = 0.5 + 0.4 * n + 0.4                     # parte il conto alla rovescia
        self.sec = int(q.get("conto", 3))
        for k in range(self.sec):
            self.quando(self.tc + k, "tic2")
        self.tr = self.tc + self.sec
        self.quando(self.tr, "vittoria")
        self.dur = self.tr + 1.5

    def dis_quiz(self, T, t):
        self._dis_titolo(T, t)
        g = int(self.q["giusta"]) - 1
        riv = t >= self.tr
        for k, x in enumerate(self.op):
            p = ease((t - 0.5 - 0.4 * k) / 0.3)
            if p <= 0:
                continue
            y = self.y0 + k * self.passo + (1 - p) * 90
            co, fill, tc = COL["oro"], (24, 44, 100), "bianco"
            if riv:
                co, fill, tc = (COL["verde"], (18, 84, 46), "bianco") if k == g else ((70, 86, 130), (17, 28, 64), "grigio")
            b = 8 * math.sin(min(1, (t - self.tr) / 0.3) * math.pi) if riv and k == g else 0
            T.box([90 - b, y - b, W - 90 + b, y + self.passo - 36 + b], fill, 36, co, 6, a=p)
            cy = y + (self.passo - 36) / 2
            T.d.ellipse([124, cy - 46, 216, cy + 46], fill=(*co, int(255 * p)))
            T.testo(170, cy, "ABCD"[k], 56, NAVY, a=p)
            T.testo(254, cy, x, self.fs, tc, a=p, anchor="lm")
        cy = BASSO - 130
        if self.tc <= t < self.tr:
            f = t - self.tc
            n = self.sec - int(f)
            T.d.arc([W / 2 - 118, cy - 118, W / 2 + 118, cy + 118], -90, -90 + 360 * (1 - f % 1), fill=(*COL["oro"], 255), width=12)
            T.testo(W / 2, cy, str(n), 130 * (1.35 - 0.35 * ease((f % 1) / 0.3)), "oro" if n > 1 else "rosso")
        elif riv:
            T.testo(W / 2, cy, "Risposta " + "ABCD"[g], 100 * min(1.05, max(.6, pop((t - self.tr) / 0.3))), "verde")

    def prep_finale(self):
        q = self.q
        b = [(q["grande"], 110, self.c(), True, 3)]
        if q.get("sotto"):
            b.append((q["sotto"], 72, "bianco", True, 3))
        if q.get("domanda"):
            b.append((q["domanda"], 76, "verde", True, 3))
        self._blocchi(b, 0.0)
        y0 = ALTO - 20                                    # lascia posto a fonti e disclaimer
        dy = y0 + (BASSO - 190 - y0 - (self.b[-1][4] + len(self.b[-1][0]) * self.b[-1][1] * 1.18 - self.b[0][4])) / 2 - self.b[0][4]
        for x in self.b:
            x[4] += dy
        self.fo = adatta("Fonti: " + q["_fonti"], 34, righe=3, minimo=28, bold=False)
        self.dur = max(3.2, self.fine + 0.9)

    def dis_finale(self, T, t):
        self._disegna(T, t)
        r, s = self.fo
        for j, x in enumerate(r):
            T.testo(W / 2, BASSO - 60 - (len(r) - j) * s * 1.3, x, s, "grigio", False)
        T.testo(W / 2, BASSO - 20, DISCLAIMER, 36, "bianco", False)
        if self.q.get("_ai"):
            T.testo(W / 2, BASSO + 34, "Voce generata con AI.", 32, "grigio", False)


# ---------- audio: musica ed effetti generati da zero ----------
def nota(f, d, tipo="sin"):
    t = np.arange(int(d * SR)) / SR
    if tipo == "sin":
        return np.sin(2 * np.pi * f * t)
    return sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4, 5))


def inv(n, a=0.005, r=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a)
    return e * np.exp(-t * (r or 5))


def musica(dur, bpm=104, seme=1):
    """base originale: quattro accordi, basso, cassa morbida e piatto leggero"""
    n = int((dur + 1) * SR)
    L, B = np.zeros(n), 60 / bpm
    giri = [[(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)], [(50, 53, 57), (57, 60, 64), (53, 57, 60), (55, 59, 62)],
            [(52, 55, 59), (48, 52, 55), (55, 59, 62), (50, 54, 57)]][seme % 3]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    rnd = np.random.default_rng(seme)

    def metti(x, t, v):
        i = int(t * SR)
        if i < n:
            x = x[: n - i]
            L[i:i + len(x)] += x * v
    k, t = 0, 0.0
    while t < dur:
        ac = giri[(k // 4) % 4]
        if k % 4 == 0:                                    # tappeto
            d = 4 * B
            for m in ac:
                x = nota(hz(m), d) + 0.4 * nota(hz(m) * 1.004, d)
                metti(x * np.minimum(1, np.minimum(np.arange(len(x)) / (0.15 * SR), (len(x) - np.arange(len(x))) / (0.2 * SR))), t, 0.055)
        te = np.arange(int(0.22 * SR)) / SR               # cassa
        metti(np.sin(2 * np.pi * (48 * te + 90 * (1 - np.exp(-te * 28)) / 28)) * np.exp(-te * 15), t, 0.42)
        for h in (0.5,):                                  # piatto in levare
            x = rnd.normal(0, 1, int(0.05 * SR)); x = np.diff(x, prepend=0)
            metti(x * inv(len(x), 0.001, 90), t + h * B, 0.045)
        for h, g in ((0, 0), (0.75, 0), (0.5, 1)):        # basso
            if g == 0 or k % 2:
                x = nota(hz(ac[0] - 24), 0.26, "saw"); metti(x * inv(len(x), 0.006, 9), t + h * B, 0.10)
        for h in range(4):                                # arpeggio
            x = nota(hz(ac[(k * 4 + h) % 3] + 12), 0.2); metti(x * inv(len(x), 0.004, 16), t + h * B / 4, 0.045)
        k += 1
        t += B
    return L


def effetto(tipo):
    rnd = np.random.default_rng(7)
    if tipo == "pop":
        t = np.arange(int(0.12 * SR)) / SR
        return 0.34 * np.sin(2 * np.pi * (420 * t + 1500 * t * t)) * np.exp(-t * 32)
    if tipo == "colpo":
        t = np.arange(int(0.5 * SR)) / SR
        return 0.75 * np.sin(2 * np.pi * (45 * t + 110 * (1 - np.exp(-t * 18)) / 18)) * np.exp(-t * 7)
    if tipo == "tic":
        x = nota(1500, 0.03); return 0.10 * x * inv(len(x), 0.001, 130)
    if tipo == "tic2":
        x = nota(980, 0.14) + 0.5 * nota(1960, 0.14); return 0.26 * x * inv(len(x), 0.002, 30)
    if tipo in ("ding", "vittoria"):
        out = np.zeros(int(0.9 * SR))
        for k, f in enumerate((1318,) if tipo == "ding" else (784, 988, 1175, 1568)):
            x = nota(f, 0.6) + 0.35 * nota(f * 2.01, 0.6)
            i = int(k * 0.085 * SR); out[i:i + len(x)] += x * inv(len(x), 0.003, 7) * 0.2
        return out
    if tipo == "sale":
        t = np.arange(int(0.8 * SR)) / SR
        return 0.10 * np.sin(2 * np.pi * (260 * t + 330 * t * t)) * np.minimum(1, (0.8 - t) * 8) * np.minimum(1, t * 10)
    if tipo == "soffio":
        x = rnd.normal(0, 1, int(0.34 * SR))
        y = np.convolve(x, np.ones(9) / 9, "same")
        n = len(y); return 0.20 * y * np.sin(np.pi * np.arange(n) / n) ** 2
    raise Stop("suono sconosciuto " + tipo)


def audio(scene, dur, seme, out):
    L = musica(dur, seme=seme) * 0.9
    t0, suoni, parla = 0.0, np.zeros(len(L)), np.zeros(len(L))
    for k, s in enumerate(scene):
        ev = list(s.ev) + ([(0.0, "soffio")] if k else [])
        for t, tp in ev:
            x = effetto(tp); i = int((t0 + t) * SR)
            x = x[: max(0, len(suoni) - i)]
            suoni[i:i + len(x)] += x
        for t, x in s.voci:
            i = int((t0 + t) * SR); x = x[: max(0, len(parla) - i)]
            parla[i:i + len(x)] += x
        t0 += s.dur
    env = np.convolve(np.abs(suoni), np.ones(2205) / 2205, "same")     # la musica si abbassa sotto gli effetti
    m = L * (1 - 0.45 * np.minimum(1, env * 12)) + suoni
    if parla.any():                                       # sotto la voce musica ed effetti stanno bassi
        ev = np.convolve(np.abs(parla), np.ones(8820) / 8820, "same")
        m = m * (0.50 - 0.30 * np.minimum(1, ev * 25)) + parla * 2.2
    n = int(dur * SR); m = m[:n]
    f = int(0.5 * SR); m[-f:] *= np.linspace(1, 0, f)
    m = np.tanh(m * 1.3); m = (m / max(1e-9, np.abs(m).max()) * 0.9 * 32767).astype("<i2")
    with open(out, "wb") as h:
        h.write(np.repeat(m, 2).tobytes())


# ---------- controlli ----------
def controlla_copione(q):
    if not str(q.get("fonti", "")).strip():
        raise Stop("manca «fonti»: servono almeno 2 fonti con data")
    sc = q.get("scene") or []
    if not 3 <= len(sc) <= 6:
        raise Stop("servono da 3 a 6 scene, meglio 4")
    if sc[0].get("tipo") != "gancio" or sc[-1].get("tipo") != "finale":
        raise Stop("la prima scena deve essere «gancio» e l'ultima «finale»")
    for i, s in enumerate(sc):
        if not hasattr(Scena, "prep_" + str(s.get("tipo"))):
            raise Stop(f"scena {i + 1}: tipo «{s.get('tipo')}» non esiste")
        tx = json.dumps({k: v for k, v in s.items() if k != "tipo"}, ensure_ascii=False).lower()
        m = re.search(r"\b(oggi|ieri|domani|stamattina|stasera)\b", tx)
        if m:
            raise Stop(f"scena {i + 1}: «{m.group(1)}» non si usa, scrivi la data")
        if (s.get("parlato") or s.get("parlato_risposta")) and not q.get("voce"):
            raise Stop("c'è il «parlato» ma manca «voce»: donna o uomo")
        m = re.search(r"\b(compra(te|lo|la|li)? (subito|ora|adesso|quest[oaie])|vendi(te)? (subito|ora|adesso|tutto)|compral[oaie]|ti conviene comprare|guadagno (sicuro|garantito)|guadagni (sicuri|garantiti)|rendimento garantito|salirà|crollerà)\b", tx)
        if m:
            raise Stop(f"scena {i + 1}: «{m.group(0)}» suona come un consiglio o una promessa, riscrivi")


def controlla(f):
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate:format=duration,size",
                        "-of", "json", f], capture_output=True, text=True)
    if p.returncode:
        raise Stop("video illeggibile")
    j = json.loads(p.stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    dur, mb = float(j["format"]["duration"]), int(j["format"]["size"]) / 1e6
    err = []
    if not v or (v["width"], v["height"], v["codec_name"]) != (W, H, "h264"):
        err.append("formato video diverso da 1080x1920 h264")
    if not a or a["codec_name"] != "aac":
        err.append("manca l'audio")
    if not DURATA[0] <= dur <= DURATA[1] + 0.2:
        err.append(f"durata {dur:.1f} s: deve stare tra {DURATA[0]} e {DURATA[1]}")
    if mb > 90:
        err.append(f"file di {mb:.0f} MB, troppo grande")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-vn", "-af", "loudnorm=print_format=json,silencedetect=n=-45dB:d=0.8", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.search(r'"input_i" : "(-?[\d.]+|-inf)"', r)
    lufs = float(m.group(1)) if m and m.group(1) != "-inf" else -99
    if lufs < -20:
        err.append(f"audio troppo basso ({lufs:.0f} LUFS)")
    if "silence_start" in r:
        err.append("ci sono momenti di silenzio")
    fz = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-an", "-vf", "fps=6,scale=270:-1,freezedetect=n=0.0004:d=2.6", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    if "freeze_start" in fz:
        err.append("lo schermo resta fermo per più di 2,5 secondi")
    return dur, mb, lufs, err


# ---------- montaggio ----------
def crea(cop, out, senza_voce=False):
    q = json.load(open(cop, encoding="utf-8"))
    controlla_copione(q)
    q["scene"][-1]["_fonti"] = euro(q["fonti"])
    if senza_voce:
        q["voce"] = None
    if q.get("voce"):
        import voce
        try:
            for s in q["scene"]:
                for a, b in (("parlato", "_parlato"), ("parlato_risposta", "_risposta")):
                    if s.get(a):
                        s[b] = voce.parla(s[a], q["voce"])[0]
                        s[b + "_t"] = s[a]
        except voce.VoceKO as e:
            raise Stop(f"VOCE: {e}")
        if not any("_parlato" in s for s in q["scene"]):
            raise Stop("«voce» scelta ma nessuna scena ha il «parlato»")
        q["scene"][-1]["_ai"] = True
    scene = [Scena(s, i) for i, s in enumerate(q["scene"])]
    dur = sum(s.dur for s in scene)
    if not DURATA[0] <= dur <= DURATA[1]:
        raise Stop(f"durata {dur:.1f} s: deve stare tra {DURATA[0]} e {DURATA[1]}, meglio 15-18 (" + ", ".join(f"scena {i + 1}: {s.dur:.1f}" for i, s in enumerate(scene)) + "). "
                   + ("Togli una scena o accorcia il parlato." if dur > DURATA[1] else "Aggiungi una scena."))
    for i, s in enumerate(scene):
        c = sorted(s.cambi) + [s.dur]
        if max(b - a for a, b in zip(c, c[1:])) > (4.2 if s.voci else 3.2):
            raise Stop(f"scena {i + 1}: troppi secondi senza novità a schermo, accorcia " + ("il parlato" if s.voci else "«durata»"))
    for s in scene:
        x = euro(s.q.get("nota", q.get("nota", ""))).strip()
        s.nota = adatta(x, 38, righe=2, minimo=32, bold=False) if x and s.q["tipo"] != "finale" else None
    sf = sfondi()
    wav = tempfile.NamedTemporaryFile(suffix=".raw", delete=False).name
    audio(scene, dur, sum(map(ord, os.path.basename(out))) if "musica" not in q else int(q["musica"]), wav)
    n = int(round(dur * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", wav, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR),
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                           "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    ant, t0, k, fi = [], 0.0, 0, 0
    pw = misura("PILLOLE DI WALL STREET", 36)
    for s in scene:
        m = int(round(s.dur * FPS))
        for j in range(m):
            t = j / FPS
            T = Tela(sf[(fi // 8) % 24].copy())
            getattr(s, "dis_" + s.q["tipo"])(T, t / s.k)
            T.box([(W - pw) / 2 - 32, 176, (W + pw) / 2 + 32, 248], COL["verde"], 36)
            T.testo(W / 2, 212, "PILLOLE DI WALL STREET", 36, NAVY)
            T.box([90, 272, W - 90, 280], (40, 58, 112), 4)
            T.box([90, 272, 90 + (W - 180) * max(0.01, (fi + 1) / n), 280], COL["oro"], 4)
            if s.nota:
                for r, x in enumerate(s.nota[0]):
                    T.testo(W / 2, BASSO + 44 + r * 46, x, s.nota[1], "grigio", False)
            if s.i and j < 5:                             # lampo breve al cambio di scena
                T.d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(46 * (1 - j / 5))))
            ff.stdin.write(T.im.tobytes())
            if j == m - 2 or (s.q["tipo"] == "quiz" and j == int((s.tc + 1.4) * FPS)):
                ant.append(T.im.resize((360, 640)))
            fi += 1
    ff.stdin.close()
    if ff.wait():
        raise Stop("ffmpeg non è riuscito a creare il video")
    os.remove(wav)
    if q.get("voce"):
        import difflib, voce
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", out, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                         capture_output=True).stdout, dtype="<f4")
        t0 = 0.0
        for i, s in enumerate(scene):
            for (t, v), b in zip(s.voci, [c for c in ("_parlato", "_risposta") if c in s.q]):
                a = int((t0 + t) * SR)
                sente = voce.ascolta(x[max(0, a - 2000):a + len(v) + 4000], SR)
                if difflib.SequenceMatcher(None, voce._norm(s.q[b + "_t"]), voce._norm(sente), autojunk=False).ratio() < 0.78:
                    raise Stop(f"VOCE: scena {i + 1}, nel video non si capisce bene «{s.q[b + '_t']}» (si sente «{sente}»)")
            t0 += s.dur
    col = min(6, len(ant)); ri = math.ceil(len(ant) / col)
    fg = Image.new("RGB", (col * 370, ri * 650), (255, 255, 255))
    for k, a in enumerate(ant):
        fg.paste(a, (k % col * 370 + 5, k // col * 650 + 5))
    fg.save(os.path.splitext(out)[0] + "_anteprima.png")
    return out


def main(a):
    try:
        if len(a) == 2 and a[0] == "controlla":
            f = a[1]
        elif len(a) in (2, 3) and a[2:] in ([], ["--senza-voce"]):
            f = crea(a[0], a[1], len(a) == 3)
        else:
            print(__doc__); return 2
        dur, mb, lufs, err = controlla(f)
    except Stop as e:
        print("STOP:", e); return 1
    except (KeyError, IndexError, TypeError, ValueError) as e:
        print("STOP: copione scritto male:", type(e).__name__, e); return 1
    if err:
        print("REEL DA SISTEMARE: " + "; ".join(err)); return 1
    ai = ""
    if a[0] != "controlla":
        v = len(a) == 2 and json.load(open(a[0], encoding="utf-8")).get("voce")
        ai = f" Voce: {v}, ETICHETTA AI SÌ." if v else " Senza voce, etichetta AI no."
    print(f"REEL OK: {dur:.1f} s, {mb:.1f} MB, audio {lufs:.0f} LUFS.{ai} Guarda l'anteprima prima di programmarlo.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
