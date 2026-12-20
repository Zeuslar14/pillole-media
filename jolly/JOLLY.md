# Riserva JOLLY di @pillolediwallstreet
Argomenti senza scadenza: escono nei giorni liberi (nessun post a data fissa, nessuna notizia forte). Aggiornato il 20/12/2026 dal task jolly: preparato "Interesse composto" (3 jolly PRONTI); prima, sempre il 20/12: aggiunti 15 dichiarativo/amministrato e 16 come investire; riserva: 2 jolly PRONTI (PIC vs PAC e Conto deposito in bozza); da preparare dal punto 3; aggiunto il 14 - fondo di emergenza).
Stato: PRONTO (materiale finito, non programmato), PROGRAMMATO (già su Metricool/vidIQ, ma spostabile se arriva una notizia), DA PREPARARE, USATO.

## COME SI PUBBLICA UN REEL JOLLY (importante)
NON usare vidiq_instagram_publish_reel: pubblica subito. Per programmare all'ora giusta: vidiq_video_upload (url = videoUrl; dà uploadId e videoUrl), poi vidiq_social_post_draft_create (INSTAGRAM, platformAccountId 30100324122892588, publishAt nel futuro con fuso, text = caption, media = video, ready true), poi vidiq_social_post_publish con postId e ultima revision. Verifica con vidiq_social_post_list.

## PRONTI / PROGRAMMATI
- Carosello "PIC vs PAC" (8 slide) | PRONTO | cartella 2026-12/pic-vs-pac/ (slide-01..08.png) | caption jolly/pic-pac-caption.txt | hook alternativi jolly/pic-pac-hook.txt | dati verificati il 10/12/2026 (studi Vanguard 2023 e Northwestern Mutual; ricontrollato il 20/12/2026: studio Vanguard ancora online e invariato; ricontrollare se esce dopo il 30/12/2026) | rifacimento del post del 09/09/2024
- Carosello "Conto deposito vs ETF monetari" (8 slide) | PRONTO, salvato come BOZZA su Metricool (draft true, data segnaposto 28/12 18:30: lo scouting la sposta e toglie il draft) | id 474092075 uuid -5354006260370879068 | cartella 2026-12/conto-deposito-etf/ | caption jolly/conto-deposito-caption.txt | aggiornato il 18/12/2026 dopo la BCE del 17/12 (depositi 2,75%, €STR circa 2,44% a dicembre); tolti STEP, slide ISIN (non riverificabili oggi) e CTA in vecchio stile; caption riscritta secondo REGOLE.md | se esce dopo il 28/12/2026: ricontrollare €STR (il rialzo BCE è in vigore da fine dicembre)
- Carosello "Interesse composto: inizia 10 anni prima" (8 slide, PIL) | PRONTO | cartella 2026-12/interesse-composto/ (slide-01..08.png) | caption jolly/interesse-composto-caption.txt | preparato il 20/12/2026: esempi ipotetici calcolati in python (150 €/mese al 5% lordo, capitalizzazione mensile: Anna 25-65 = 229.900 €, Marco 35-65 = 125.400 €, Anna che smette a 35 = 104.500 €; regola del 72; costi 0,3% vs 2%), tasse 26%/12,5% verificate su Agenzia Entrate circ. 19/E 2014 e QuiFinanza | rifacimento del post del 16/06/2024 (vecchio post non riletto: browser non disponibile nel cloud) | numeri Q4 del quiz diversi (200 €/mese 20 anni): se esce prima il quiz, non conflitto | hook alternativi: "Anna ha versato 18.000 € in più. Alla fine ha 104.500 € in più." / "Smette di versare a 35 anni e quasi raggiunge chi versa fino a 65"

## POST A DATA FISSA GIÀ PROGRAMMATI (non jolly)
- Carosello BCE (8 slide, 2026-12/bce/) | PROGRAMMATO Metricool ven 18/12 18:30 | completato il 18/12/2026 mattina con l'esito del 17/12 (slide 1, 6, 7 e caption; tassi verificati su ANSA, Sky TG24, Investing.com/OraFinanza) e tolto il draft | id 474089225 uuid -3886925959494810428
- Carosello "Rally di Natale" (7 slide, 2026-12/rally-di-natale/) | PROGRAMMATO Metricool lun 21/12 18:30 | id 465998260 uuid 8596488195737927937 | dati verificati il 13/12/2026 (LPL, CME 20/12/2024, Wikipedia/Almanac, NYSE); il risultato reale va nel post del 31/12 o nel recap del 2/01

## DA PREPARARE (in quest'ordine, 2-3 alla volta, dal task del lunedì/giovedì)
4. Regola 50/30/20 rifatta (vecchio 13/08/2024; Warren 2005 verificata in 2 fonti)
5. Come scegliere il broker (senza raccomandare un broker, senza promo)
6. Ribilanciamento del portafoglio (backtest non fonte: non riusarlo)
7. Le tasse sugli investimenti in Italia (solo fonti ufficiali, data)
8. Cosa insegna Malkiel (A spasso per Wall Street, nessuna citazione lunga)
9. Diversificazione: perché non bastano più titoli
11. Apple Intelligence aggiornato (solo se c'è ancora attualità)
12. Secondo reel sul reset giornaliero degli ETF a leva
13. Oro e Bitcoin: ha senso tenere un bene che non produce reddito? (idea di Luigi, 6/12/2026). Angolo: azioni = utili e dividendi, obbligazioni = cedole, oro e Bitcoin = nessun flusso, il rendimento dipende solo dal prezzo a cui li rivendi. Pro e contro in modo equilibrato (diversificazione, riserva di valore, volatilità, costi di custodia, drawdown storici), nessun consiglio. Dati (rendimenti e cali massimi) solo con date e in 2 fonti.
14. Fondo di emergenza rifatto (rifacimento di un vecchio post generico senza dati: quante mensilità di spese, dove tenerlo — conto deposito/liquidità, non investito —, perché prima del PAC). Dati con fonte se citi un numero di mensilità consigliato, altrimenti solo logica.
15. Regime dichiarativo contro regime amministrato (richiesta Luigi 20/12/2026). Come funzionano le tasse sulle plusvalenze in Italia con i due regimi, chi fa il sostituto d'imposta, minusvalenze compensabili (fino a 4 anni, solo nel dichiarativo), quando conviene sapere la differenza scegliendo un broker. Solo fonti ufficiali (Agenzia delle Entrate) con data, nessun broker raccomandato. Collegato al punto 5 e al 7: se si fa prima il 7, evitare di ripetere gli stessi dati.
16. Come investire: da dove si parte (richiesta Luigi 20/12/2026). Non ripetere "Pianificazione finanziaria" (9/12/2026): qui il passo dopo, cioè a grandi linee obiettivo e orizzonte, costi, diversificazione, PAC, emozioni. Solo logica ed esempi numerici con date e 2 fonti, nessun prodotto consigliato, nessun consiglio personalizzato.

## SPUNTI da The Italian Leather Sofa (blog di Nicola Protasoni, theitalianleathersofa.com; Luigi 20/12/2026: prendere spunto per alcuni post)
Regole: è solo ispirazione di tema e angolo. Il blog è in inglese, scrive di portafogli e di sé: niente copia di testi, esempi o portafoglio modello (suonerebbe come consiglio), niente citazioni lunghe. Ogni cifra va verificata in 2 fonti indipendenti, il blog non conta come fonte. Riscrivi in italiano, voce editoriale, esempi numerici nostri. Riguarda il blog ogni tanto per nuovi spunti e aggiungili qui.
ALTRO BLOG DA CUI PRENDERE SPUNTO (Luigi 20/12/2026): il blog di Mr. Rip (Rip, investitore passivo italiano, ospite di Nicola Protasoni). Stesse identiche regole: solo ispirazione di tema e angolo, niente copia, niente citazioni lunghe, dati verificati in 2 fonti indipendenti. URL ufficiale non confermato: cercalo con WebSearch ("Mr Rip blog") e scrivilo qui appena sicuro; NON usare investitorecomune.it (è il blog di Simone, un'altra persona). Se non lo trovi, dillo a Luigi e chiedi il link.
17. Il rischio non è la leva, è la concentrazione (spunto dal post sulla leva): perché un indice concentrato in pochi titoli può fare più male di uno strumento a leva ben capito. Si collega al reel "La leva" (17/12) e al post sull'S&P 500 equal weight (24/11/2026), da non ripetere. Dati con date e 2 fonti.
18. Bias cognitivi e home bias dell'investitore italiano: quanto pesa l'Italia nei portafogli degli italiani rispetto al peso del mercato italiano nel mondo (fonti: Banca d'Italia, Consob, indici MSCI con data). Nessun consiglio.
19. Quiz "il tuo intuito sbaglia" (spunto dal post sul quiz sull'intuito): 3-4 domande con numeri (es. -50% poi +50%, percentuali di rialzo e ribasso). Fa parte della serie quiz: via di Luigi il 20/12/2026, vedi QUIZ IN CANTIERE.
20. Catturare il rialzo ma non tutto il ribasso (spunto sul portafoglio 75/50): l'asimmetria tra perdite e recuperi, esempi con numeri, cosa significa "upside/downside capture". Solo spiegazione, nessun portafoglio proposto.
21. Copertura valutaria negli ETF azionari per un investitore in euro: cosa cambia con e senza hedging, costi, esempio con date e 2 fonti. Nessun prodotto consigliato.
22. P2P lending e piattaforme: perché il rendimento alto ha un rischio di piattaforma (casi reali verificati, fonti ufficiali, Consob/Banca d'Italia). Nessun nome di piattaforma senza fatto verificato.
ALTRE FONTI DI SPUNTI (Luigi 20/12/2026): il sito italiapersonalfinance.it (wiki della community r/ItaliaPersonalFinance: percorso per chi inizia, previdenza, tasse e fisco, investimenti) e il subreddit r/ItaliaPersonalFinance. Il sito si legge con WebFetch (riletto il 20/12/2026: articoli senza date). Reddit è bloccato per WebFetch: non aggirare il blocco (niente mirror, niente curl). Prova WebSearch per trovare discussioni con molte interazioni; se non esce nulla di utile, dillo a Luigi e chiedigli di incollare titolo e numero di voti/commenti dei post che lo colpiscono. Idea: un post con molte interazioni segnala una domanda vera del pubblico italiano. Regole: da Reddit prendi solo il TEMA e la domanda (mai nomi utente, mai citazioni o storie personali di utenti, mai scrivere "su Reddit dicono"); la risposta si costruisce con fonti ufficiali e 2 fonti indipendenti con data, non con le risposte degli utenti. Se il post parla di un caso personale, generalizza.
23. Buoni Fruttiferi Postali (spunto dalla wiki IPF): come funzionano, tasse al 12,5%, rendimento netto contro conto deposito e BTP, solo con tassi e regole presi dal sito ufficiale di Poste Italiane / MEF con data. Nessuna raccomandazione. Collegare al post sul conto deposito (da uscire il 28/12) senza ripetere i numeri.
24. Soldi e coppia: come si gestiscono i soldi in una relazione (conto comune o separato, quote in proporzione allo stipendio, fondo spese comuni). Taglio pratico con esempio numerico di fantasia, nessun consiglio personale.
25. Il primo investimento, in che ordine (spunto dalla guida base della wiki IPF): non ripetere "Pianificazione finanziaria" (9/12) né il punto 16; scegliere un angolo diverso, per esempio gli errori del primo anno. Fare solo se il punto 16 è già stato preparato.

## QUIZ IN CANTIERE (via di Luigi 20/12/2026: "metti in cantiere qualche quiz, l'ultimo è andato benissimo")
Formato: reel quiz in stile Salesforce (6/12/2026, file 2026-12/reels/quiz-salesforce/quiz_salesforce.mp4): domanda, 3 risposte, conto alla rovescia, rivelazione con il calcolo. Rispetta jolly/STILE-REEL.md (dinamico, un cambio ogni 1-2 s, palette nostra, costruzione locale con PIL + ffmpeg, 0 crediti, effetti sonori sincronizzati; niente grafica copiata). Prima di costruire scrivi lo script e mandalo a Luigi nel messaggio (lui vuole vedere gli script); il reel resta PRONTO e non esce finché non serve come jolly. Un quiz ogni 2 giorni vuoti, alternato a un carosello. Pubblicazione come reel jolly (vidIQ, vedi COME SI PUBBLICA UN REEL JOLLY). Dopo il primo che esce, guarda i numeri del profilo e scrivi qui cosa ha funzionato.
Ogni numero va calcolato con python e riportato nello script; le cifre di mercato, tasse e inflazione hanno fonte e data; gli esempi con cifre di fantasia lo dicono. Mai consigli.
Filone QUANTO? (calcoli evergreen, si preparano nei giorni vuoti, in quest'ordine):
Ordine deciso dopo la ricerca del 20/12/2026 (dettagli, fonti e numeri in jolly/quiz-ricerca.md; leggilo prima di costruire):
Q4. Interesse composto: 200 euro al mese per 20 anni, quanto vale e quanto hai versato? (48.000 versati; 82.207 al 5% ipotetico lordo, 65.660 al 3%, 104.185 al 7%; circa 73.300 al 5% dopo il 26% sul guadagno). PRIMO da costruire. Tenerlo separato dal carosello "Inizia presto".
Q5. Mito o realtà: "gli ETF a distribuzione rendono di più" (diff. solo di tassa rimandata; esempio ipotetico 25.400 contro 26.300). Prima verifica la fiscalità con fonte ufficiale; NON toccare le minusvalenze (fonti in conflitto).
Q6. Valore atteso e perdite (50.000 sicuri contro 50% di 120.000, e versione con perdite). Fonte primaria Kahneman e Tversky 1979 da verificare.
Q1. -50% poi +50%: quanto resta di 100 euro? (75). Solo dopo il 15/01/2027: già toccato il 4/12 e il 19/12. Usare i cali veri dell'S&P 500 con seconda fonte.
Q3. Si fonde con il punto 12: non "leva 10" (già nel reel del 17/12) ma ETF 2x dopo +10% e -10% (indice 99, ETF 96). Serve fonte ufficiale sul reset giornaliero.
Q2. Inflazione: dato Istat definitivo di novembre = +5,4% (16/12/2026), quindi 1.000 euro = circa 949, non 948. Già nel post del 7/12: aspettare il nuovo dato del 5/01/2027 e cambiare angolo (energia regolamentata +62,8% contro carrello +2,2%).
Filone PERCHÉ? (notizie): si fa solo quando c'è una notizia forte adatta (titolo che scende dopo utili buoni, crollo senza notizie, ecc.), con 2 fonti e data; esce come post di notizia, non come jolly.

## CON FINESTRA (non sono jolly liberi)
- Stagione degli utili: solo tra il 12/01 e il 30/01/2027

## USATI
- Pianificazione finanziaria: pubblicato il 9/12/2026
- Reel "La leva": PROGRAMMATO vidIQ gio 17/12/2026 18:30 (post 1f645b0d-a839-46d7-961e-c502f11c7c38)
- Carosello "Previdenza complementare" (8 slide, 2026-12/previdenza-complementare/): PROGRAMMATO Metricool dom 20/12/2026 18:30 (id 476747469 uuid 8765458712350640038); il vecchio post https://www.instagram.com/p/C8WwSyXiT0y/ va cancellato da Luigi dopo l'uscita
- Budgeting: pubblicato il 13/12/2026 alle 18:30 (spostato dalla programmazione di lun 14/12; il vecchio post C8ULUr9ixl9 va cancellato da Luigi)

## IDEE IN ATTESA (non partire senza il via di Luigi)
- (spostata in cantiere il 20/12/2026, vedi sezione QUIZ IN CANTIERE)
