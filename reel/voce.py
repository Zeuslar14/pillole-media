#!/usr/bin/env python3
"""Voce narrante italiana gratis per i reel di @pillolediwallstreet (0 crediti, nessun account).

  python3 voce.py prova "Testo con i numeri in lettere." uscita.wav [uomo|donna]

Modello: Supertonic 3 di Supertone (codice MIT, modello OpenRAIL-M), 31 lingue, scaricato una volta
per sessione dal registro npm (circa 190 MB con il controllo) e verificato con sha256. Ogni frase
viene riascoltata da un riconoscitore (Whisper base) e rifatta se non si capisce.
Voce della pagina: "uomo" (scelta da Luigi il 1/01/2027 dopo averne ascoltate altre: non cambiarla).
Instagram vuole l'etichetta AI sui reel con voce generata: la mette chi programma il reel.
"""
import base64, difflib, hashlib, io, json, os, re, subprocess, sys, tarfile, unicodedata, urllib.request
import numpy as np

CASA = os.path.join(os.path.expanduser("~"), ".cache", "pillole-voce")
REG = "https://registry.npmjs.org/"
VOCI = {"donna": 2, "uomo": 6}
PACC = {                                                  # pacchetto: (indirizzo, sha256 dell'archivio)
    "p1": (REG + "@3sln/donki-lle-voice-multi/-/donki-lle-voice-multi-0.1.1.tgz", "e4044a7b662183de4bd55fe46a262adef92b0399469bb70f868edc4513613f7a"),
    "p2": (REG + "@3sln/donki-lle-voice-multi-2/-/donki-lle-voice-multi-2-0.1.1.tgz", "f5e5ab0102ed807fd0698db6ad8a15d210de0b024843886f32651bfc0e720b3d"),
    "p3": (REG + "@3sln/donki-lle-voice-multi-3/-/donki-lle-voice-multi-3-0.1.1.tgz", "03e4d097a97ac66523c5d5540efb6eb0653378e1e80b0dd34f3ba6df8da9bef9"),
    "w": (REG + "tempest-whisper-base/-/tempest-whisper-base-1.0.0.tgz", "26df89b7af6dea1b35d79111bc8d4470fc239edc258a44c1a061c8fc7a8b69c5"),
}
FILE = {"duration_predictor.onnx": [("p1", 0)], "text_encoder.onnx": [("p1", k) for k in range(1, 5)],
        "vector_estimator.onnx": [("p1", 5), ("p1", 6), ("p1", 7)] + [("p2", k) for k in range(6)],
        "vocoder.onnx": [("p2", 6), ("p2", 7), ("p3", 0)], "tts.json": [("p3", 1)],
        "unicode_indexer.bin": [("p3", 2)], "voice.bin": [("p3", 3)]}
PIP = ["sherpa-onnx==2.0.4", "onnx-asr==0.14.0", "onnxruntime"]


ACCENTI = {"desideri": "desidèri", "aliquota": "àliquota", "aliquote": "àliquote", "broker": "bròker",
           "perdono": "pèrdono", "capita": "càpita"}      # parole che la voce accenta male (Luigi, 1/01/2027)


class VoceKO(Exception):
    pass


def _scarica(k):
    url, sha = PACC[k]
    for giro in range(3):
        try:
            b = urllib.request.urlopen(url, timeout=180).read()
            break
        except Exception as e:
            if giro == 2:
                raise VoceKO(f"scarico non riuscito ({type(e).__name__})")
    if hashlib.sha256(b).hexdigest() != sha:
        raise VoceKO("il pacchetto della voce è cambiato: non lo uso")
    return tarfile.open(fileobj=io.BytesIO(b), mode="r:gz")


def prepara():
    """scarica e ricompone i file; sono solo dati, nessun codice dei pacchetti viene eseguito"""
    ok = os.path.join(CASA, "pronto")
    if not os.path.exists(ok):
        os.makedirs(CASA, exist_ok=True)
        t = {k: _scarica(k) for k in PACC}
        for n, parti in FILE.items():
            with open(os.path.join(CASA, n), "wb") as h:
                for p, c in parti:
                    s = t[p].extractfile(f"package/c/{c:03d}.js").read().decode()
                    m = re.fullmatch(r'\s*export default "([A-Za-z0-9+/=]*)";\s*', s)
                    if not m:
                        raise VoceKO("formato del pacchetto della voce non riconosciuto")
                    h.write(base64.b64decode(m.group(1), validate=True))
        for n in ("config.json", "generation_config.json", "tokenizer.json", "onnx/encoder_model_int8.onnx", "onnx/decoder_model_merged_int8.onnx"):
            with open(os.path.join(CASA, os.path.basename(n)), "wb") as h:
                h.write(t["w"].extractfile("package/model/" + n).read())
        j = json.load(open(os.path.join(CASA, "tokenizer.json"), encoding="utf-8"))
        json.dump(j["model"]["vocab"], open(os.path.join(CASA, "vocab.json"), "w", encoding="utf-8"), ensure_ascii=False)
        json.dump({a["content"]: a["id"] for a in j["added_tokens"]}, open(os.path.join(CASA, "added_tokens.json"), "w", encoding="utf-8"), ensure_ascii=False)
        open(ok, "w").close()
    try:
        import sherpa_onnx, onnx_asr                       # noqa: F401
    except ImportError:
        r = subprocess.run([sys.executable, "-m", "pip", "install", "--break-system-packages", "-q", *PIP], capture_output=True, text=True)
        if r.returncode:
            raise VoceKO("installazione del motore della voce non riuscita")


_m = {}


def _motori():
    if not _m:
        prepara()
        try:
            import sherpa_onnx as s, onnx_asr
            f = lambda n: os.path.join(CASA, n)
            mod = s.OfflineTtsSupertonicModelConfig(f("duration_predictor.onnx"), f("text_encoder.onnx"), f("vector_estimator.onnx"),
                                                    f("vocoder.onnx"), f("tts.json"), f("unicode_indexer.bin"), f("voice.bin"))
            _m["s"] = s
            _m["tts"] = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=mod, num_threads=2, provider="cpu"), max_num_sentences=1))
            _m["asr"] = onnx_asr.load_model("whisper", CASA, quantization="int8")
        except Exception as e:
            raise VoceKO(f"motore della voce non partito ({type(e).__name__})")
    return _m


U = "zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove".split()
D = ["", "", "venti", "trenta", "quaranta", "cinquanta", "sessanta", "settanta", "ottanta", "novanta"]


def lettere(n):
    """numero intero in lettere, serve solo per il confronto"""
    if n < 20:
        return U[n]
    if n < 100:
        d, u = divmod(n, 10)
        x = D[d]
        return x if not u else (x[:-1] if u in (1, 8) else x) + U[u]
    if n < 1000:
        c, r = divmod(n, 100)
        return ("" if c == 1 else U[c]) + "cento" + (lettere(r) if r else "")
    if n < 10 ** 6:
        m, r = divmod(n, 1000)
        return ("mille" if m == 1 else lettere(m) + "mila") + (lettere(r) if r else "")
    m, r = divmod(n, 10 ** 6)
    return ("unmilione" if m == 1 else lettere(m) + "milioni") + (lettere(r) if r else "")


def _norm(t):
    t = re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", t.lower()).replace("%", " per cento").replace("€", " euro").replace("$", " dollari")
    t = re.sub(r"(?<=\d),(?=\d)", " virgola ", t)
    t = re.sub(r"\d+", lambda m: " " + lettere(int(m.group())) + " ", t)
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).replace("h", "")
    return re.sub(r"[^a-z]", "", t)


def controlla_testo(t):
    t = t.strip()
    if re.search(r"[\d%€$+=/&#@*_<>\[\]{}|]", t):
        raise VoceKO(f"nel parlato i numeri e i simboli vanno scritti in lettere: «{t}»")
    if len(t) < 3 or len(t) > 260:
        raise VoceKO(f"parlato troppo {'corto' if len(t) < 3 else 'lungo, accorcialo'}: «{t[:60]}»")
    t = re.sub(r"[A-Za-zàèéìòù]+", lambda m: ACCENTI.get(m.group().lower(), m.group()) if m.group().islower() else m.group(), t)
    return t if t[-1] in ".!?" else t + "."


def ascolta(x, sr):
    n = int(len(x) * 16000 / sr)
    y = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), np.convolve(x, np.ones(3) / 3, "same")).astype("float32")
    return _motori()["asr"].recognize(y, sample_rate=16000, language="it")


def parla(testo, chi="uomo", velocita=1.08, soglia=0.86):
    """-> (campioni a 44100 Hz, somiglianza, testo riascoltato). Rifà la frase se non si capisce bene."""
    testo = controlla_testo(testo)
    if chi not in VOCI:
        raise VoceKO("voce: scegli donna o uomo")
    m = _motori()
    best = None
    for passi in (10, 12, 8, 14):
        g = m["s"].GenerationConfig()
        g.sid, g.speed, g.num_steps, g.extra = VOCI[chi], velocita, passi, {"lang": "it"}
        a = m["tts"].generate(testo, g)
        x = np.array(a.samples, dtype="float64")
        if not len(x) or np.abs(x).max() < 1e-3:
            continue
        k = np.where(np.abs(x) > 0.02 * np.abs(x).max())[0]           # via il silenzio ai bordi
        x = x[max(0, k[0] - 1500):k[-1] + 3500]
        if a.sample_rate != 44100:
            n = int(len(x) * 44100 / a.sample_rate)
            x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
        x = x / np.sqrt(np.mean(x[np.abs(x) > 0.05 * np.abs(x).max()] ** 2)) * 0.16
        s = ascolta(x, 44100)
        v = difflib.SequenceMatcher(None, _norm(testo), _norm(s), autojunk=False).ratio()
        if best is None or v > best[1]:
            best = (x, v, s)
        if v >= 0.95:
            break
    if best is None or best[1] < soglia:
        raise VoceKO(f"frase poco chiara, riscrivila più semplice: «{testo}»" + (f" (si sente: «{best[2]}»)" if best else ""))
    return best


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] != "prova":
        print(__doc__); sys.exit(2)
    try:
        x, v, s = parla(sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else "uomo")
    except VoceKO as e:
        print("VOCE NON DISPONIBILE:", e); sys.exit(1)
    import wave
    with wave.open(sys.argv[3], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    print(f"VOCE OK: {len(x) / 44100:.1f} s, chiarezza {v * 100:.0f}%, si sente: «{s}»")
