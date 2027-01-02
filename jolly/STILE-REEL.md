# Come si fa un reel (1/01/2027, approvato da Luigi: "sì per tutto", a 0 crediti)
Dal 1/01/2027 notizie e jolly escono come reel (prova fino al 31/01/2027: da metà ottobre i reel hanno raggiunto in media 30 persone, caroselli e immagini 4). I reel si fanno con i programmi della cartella `reel/` di questo repo: niente crediti vidIQ.

VOCE SCELTA: Alessandro di AnyToSpeech (voice "Charon", provider "gemini", language "it"; Luigi, 2/01/2027). RISERVA: "uomo" di reel/voce.py. Musica fissa 593. Con voce il reel si monta con lo script alessandro.py del task (reel.py da solo distorce). Nel copione resta "voce":"uomo". Se una parola è letta male nella riserva, aggiungila con l'accento in ACCENTI dentro reel/voce.py.

## Passi
1. COPIONE. Copia `reel/esempio.json` e cambia i testi (istruzioni complete in cima a `reel/reel.py`). DURATA 15-18 secondi, mai oltre 20 (Luigi, 1/01/2027: chi guarda i nostri reel si ferma in media 6-7 secondi; il programma blocca quelli più lunghi). 4 scene: gancio, la cosa che sorprende (numero, quiz o confronto), la prova, finale con domanda. UN solo concetto: il resto va nella caption. Il numero più forte entro i primi 6 secondi. Tipi: gancio, testo, numero, barre, colonne, linea, elenco, quiz, finale. Usa scene diverse tra loro, mai tre scene di solo testo di fila.
2. GANCIO. È anche la copertina: deve capirsi da solo, al massimo 10 parole, con un numero, una contraddizione o una domanda.
3. PARLATO. Una frase breve per scena (meno di 10 parole, circa 35 in tutto il reel), da persona che parla, non da annuncio. Nei quiz il parlato della domanda si può lasciare fuori: basta quello del gancio e della risposta. Racconta la scena, non legge ad alta voce le scritte. Numeri, percentuali e simboli in lettere ("trentasei per cento", "milleseicento euro"); nomi stranieri difficili: meglio evitarli o lasciarli solo scritti. Se una parola si può accentare in due modi (es. desidèri / desìderi) scrivi l'accento giusto nel parlato; le più comuni le corregge già il programma. Regole anti-AI e niente consigli come in REGOLE.md sez. 1.
4. NUMERI. Ogni cifra ricalcolata in python e con 2 fonti datate; gli esempi inventati hanno "nota": "Esempio di fantasia". Una quota di spesa non è una quota di stipendio: se il confronto è impreciso, scrivilo nella nota.
5. VIDEO. `python3 reel/reel.py <copione.json> <uscita.mp4>`. Il programma controlla testi, durata, audio, silenzi, schermo fermo e riascolta la voce. Deve rispondere REEL OK. Se dice STOP, correggi il copione come indicato; mai modificare il programma. Se dice STOP: VOCE e non basta riscrivere la frase, rifai con `--senza-voce` (musica ed effetti restano).
6. ANTEPRIMA. Apri `<uscita>_anteprima.png` con Read e guarda ogni scena: testo tagliato o sovrapposto, numeri uguali al copione e alla caption. L'anteprima non va nel repo.

## PUBBLICAZIONE
- Commit e push di copione e video (author Claude noreply@anthropic.com), URL raw con HTTP 200.
- vidIQ, 0 crediti: vidiq_video_upload (url = URL raw), poi vidiq_social_post_draft_create (INSTAGRAM, platformAccountId 30100324122892588, publishAt futuro con fuso, text = caption, media = video), poi vidiq_social_post_publish con postId e ultima revision; verifica con vidiq_social_post_list. Mai vidiq_instagram_publish_reel: pubblica subito.
- Se vidIQ non risponde: Metricool createScheduledPost, Instagram tipo REEL (conta nei 20 al mese).
- ETICHETTA AI: se il reel ha la voce generata metti isAiGenerated true (vale su vidIQ e su Metricool). Instagram la richiede per "un reel narrato con una voce fuori campo realistica generata dall'AI"; senza etichetta il contenuto può non essere più consigliato a chi non ci segue, con l'etichetta la distribuzione non cambia (TechCrunch, 2/12/2026). Reel senza voce: nessuna etichetta. Nella caption aggiungi la riga "Voce generata con AI."
- Il reel va a Luigi nel messaggio con il parlato scritto.

## CREDITI vidIQ
Il reel di base non ne usa. Come spenderli (ricerca dei ganci, musica, immagini o clip sui reel più promettenti) è scritto in regole/REGOLE.md sez. 6-7, il piano approvato da Luigi il 1/01/2027, che vale più di questo file se dicono cose diverse. La voce resta sempre quella scelta da Luigi.

# Stile dei reel di @pillolediwallstreet (deciso da Luigi il 5/12/2026)
Luigi: il reel "La leva" è statico, non gli piace; gli piace il reel quiz Salesforce. I prossimi reel vanno fatti in modo dinamico. Riferimento da cui prendere l'impostazione (non da copiare): reel di @cronache_di_borsa sul lucchetto di Cloudflare.

Cosa funziona nel riferimento (osservato su 17 secondi del reel, ritmo di un cambio ogni 1-2 s):
1. Titolo grande in alto, una o due parole, che cambia a ogni concetto (una parola in colore).
2. Un'immagine concreta per ogni frase del parlato (oggetti reali: lucchetto, bottiglie, scatolette, un volto, un grafico che crolla), non schede di testo.
3. Gli elementi entrano uno alla volta e si accumulano (prima le bottiglie, poi le scatolette).
4. Citazioni in forma di post/tweet con evidenziatore giallo sulle parole chiave.
5. Sottotitoli parola per parola sul parlato, parola corrente evidenziata.
6. Voce narrante continua; l'ultimo titolo è una domanda che apre la spiegazione.

Regole per i nostri reel:
- Mai più di 2 secondi senza che cambi qualcosa a schermo.
- Un'immagine o un elemento nuovo per ogni frase; i numeri compaiono animati (contatore, barra, grafico che si disegna).
- Sottotitoli parola per parola con parola evidenziata (colore oro (250,204,21)).
- Voce narrante, musica ed effetti sincronizzati con i cambi: li fa reel/reel.py.
- Identità nostra: sfondo navy (11,21,48)→(19,41,107), verde #22C55E, rosso #F87171, oro, pill 'PILLOLE DI WALL STREET'. Non copiare grafica, font o illustrazioni del riferimento.
- Costruzione con reel/reel.py (vedi sopra); immagini originali (disegni vettoriali o generati), mai foto o illustrazioni di altri.
- Jolly e quiz: lo script arriva a Luigi almeno 24 ore prima dell'uscita. Notizie: lo script è nel messaggio con cui lo avvisi.
