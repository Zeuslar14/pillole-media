# Riserva JOLLY di @pillolediwallstreet
Argomenti senza scadenza: escono nei giorni liberi (nessun post a data fissa, nessuna notizia forte). Aggiornato il 20/12/2026 (aggiunti 15 dichiarativo/amministrato e 16 come investire; riserva: 2 jolly PRONTI (PIC vs PAC e Conto deposito in bozza); da preparare dal punto 3; aggiunto il 14 - fondo di emergenza).
Stato: PRONTO (materiale finito, non programmato), PROGRAMMATO (già su Metricool/vidIQ, ma spostabile se arriva una notizia), DA PREPARARE, USATO.

## COME SI PUBBLICA UN REEL JOLLY (importante)
NON usare vidiq_instagram_publish_reel: pubblica subito. Per programmare all'ora giusta: vidiq_video_upload (url = videoUrl; dà uploadId e videoUrl), poi vidiq_social_post_draft_create (INSTAGRAM, platformAccountId 30100324122892588, publishAt nel futuro con fuso, text = caption, media = video, ready true), poi vidiq_social_post_publish con postId e ultima revision. Verifica con vidiq_social_post_list.

## PRONTI / PROGRAMMATI
- Carosello "PIC vs PAC" (8 slide) | PRONTO | cartella 2026-12/pic-vs-pac/ (slide-01..08.png) | caption jolly/pic-pac-caption.txt | hook alternativi jolly/pic-pac-hook.txt | dati verificati il 10/12/2026 (studi Vanguard 2023 e Northwestern Mutual; se esce dopo il 20/12/2026: ricontrollare che le due fonti siano invariate) | rifacimento del post del 09/09/2024
- Carosello "Conto deposito vs ETF monetari" (8 slide) | PRONTO, salvato come BOZZA su Metricool (draft true, data segnaposto 28/12 18:30: lo scouting la sposta e toglie il draft) | id 474092075 uuid -5354006260370879068 | cartella 2026-12/conto-deposito-etf/ | caption jolly/conto-deposito-caption.txt | aggiornato il 18/12/2026 dopo la BCE del 17/12 (depositi 2,75%, €STR circa 2,44% a dicembre); tolti STEP, slide ISIN (non riverificabili oggi) e CTA in vecchio stile; caption riscritta secondo REGOLE.md | se esce dopo il 28/12/2026: ricontrollare €STR (il rialzo BCE è in vigore da fine dicembre)

## POST A DATA FISSA GIÀ PROGRAMMATI (non jolly)
- Carosello BCE (8 slide, 2026-12/bce/) | PROGRAMMATO Metricool ven 18/12 18:30 | completato il 18/12/2026 mattina con l'esito del 17/12 (slide 1, 6, 7 e caption; tassi verificati su ANSA, Sky TG24, Investing.com/OraFinanza) e tolto il draft | id 474089225 uuid -3886925959494810428
- Carosello "Rally di Natale" (7 slide, 2026-12/rally-di-natale/) | PROGRAMMATO Metricool lun 21/12 18:30 | id 465998260 uuid 8596488195737927937 | dati verificati il 13/12/2026 (LPL, CME 20/12/2024, Wikipedia/Almanac, NYSE); il risultato reale va nel post del 31/12 o nel recap del 2/01

## DA PREPARARE (in quest'ordine, 2-3 alla volta, dal task del lunedì/giovedì)
3. Interesse composto "Inizia presto" (vecchio 16/06/2024)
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
17. Il rischio non è la leva, è la concentrazione (spunto dal post sulla leva): perché un indice concentrato in pochi titoli può fare più male di uno strumento a leva ben capito. Si collega al reel "La leva" (17/12) e al post sull'S&P 500 equal weight (24/11/2026), da non ripetere. Dati con date e 2 fonti.
18. Bias cognitivi e home bias dell'investitore italiano: quanto pesa l'Italia nei portafogli degli italiani rispetto al peso del mercato italiano nel mondo (fonti: Banca d'Italia, Consob, indici MSCI con data). Nessun consiglio.
19. Quiz "il tuo intuito sbaglia" (spunto dal post sul quiz sull'intuito): 3-4 domande con numeri (es. -50% poi +50%, percentuali di rialzo e ribasso). Fa parte della serie quiz in IDEE IN ATTESA: non partire senza il via di Luigi.
20. Catturare il rialzo ma non tutto il ribasso (spunto sul portafoglio 75/50): l'asimmetria tra perdite e recuperi, esempi con numeri, cosa significa "upside/downside capture". Solo spiegazione, nessun portafoglio proposto.
21. Copertura valutaria negli ETF azionari per un investitore in euro: cosa cambia con e senza hedging, costi, esempio con date e 2 fonti. Nessun prodotto consigliato.
22. P2P lending e piattaforme: perché il rendimento alto ha un rischio di piattaforma (casi reali verificati, fonti ufficiali, Consob/Banca d'Italia). Nessun nome di piattaforma senza fatto verificato.

## CON FINESTRA (non sono jolly liberi)
- Stagione degli utili: solo tra il 12/01 e il 30/01/2027

## USATI
- Pianificazione finanziaria: pubblicato il 9/12/2026
- Reel "La leva": PROGRAMMATO vidIQ gio 17/12/2026 18:30 (post 1f645b0d-a839-46d7-961e-c502f11c7c38)
- Carosello "Previdenza complementare" (8 slide, 2026-12/previdenza-complementare/): PROGRAMMATO Metricool dom 20/12/2026 18:30 (id 476747469 uuid 8765458712350640038); il vecchio post https://www.instagram.com/p/C8WwSyXiT0y/ va cancellato da Luigi dopo l'uscita
- Budgeting: pubblicato il 13/12/2026 alle 18:30 (spostato dalla programmazione di lun 14/12; il vecchio post C8ULUr9ixl9 va cancellato da Luigi)

## IDEE IN ATTESA (non partire senza il via di Luigi)
- Serie quiz in stile Salesforce (reel senza voce, domanda + 3 risposte + conto alla rovescia + rivelazione). Due filoni: 'PERCHÉ?' per le notizie (titolo che scende dopo utili buoni, ecc.) e 'QUANTO?' per i calcoli evergreen (-50% poi +50% = 75; 1.000 € fermi con inflazione 5,5% = circa 948; interesse composto; leva 10 e -10%; mito o realtà). Costruzione locale, 0 crediti. Luigi (6/12): tenerlo a mente per altri casi, non partire ora.
