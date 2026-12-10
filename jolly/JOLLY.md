# Riserva JOLLY di @pillolediwallstreet
Argomenti senza scadenza: escono nei giorni liberi (nessun post a data fissa, nessuna notizia forte). Aggiornato il 7/12/2026.
Stato: PRONTO (materiale finito, non programmato), PROGRAMMATO (già su Metricool/vidIQ, ma spostabile se arriva una notizia), DA PREPARARE, USATO.

## COME SI PUBBLICA UN REEL JOLLY (importante)
NON usare vidiq_instagram_publish_reel: pubblica subito. Per programmare all'ora giusta: vidiq_video_upload (url = videoUrl; dà uploadId e videoUrl), poi vidiq_social_post_draft_create (INSTAGRAM, platformAccountId 30100324122892588, publishAt nel futuro con fuso, text = caption, media = video, ready true), poi vidiq_social_post_publish con postId e ultima revision. Verifica con vidiq_social_post_list.

## PRONTI / PROGRAMMATI
- Reel "La leva" (versione statica: a Luigi non piace ma lo pubblichiamo comunque; i prossimi reel seguono jolly/STILE-REEL.md) | PRONTO | canale vidIQ (reel) | videoUrl https://assets.vidiq.com/compositions/4d34930b-94d5-49f0-8e72-e4b5a5a275af/nbnn91x2h9hupav9fxuup1tq.mp4 (se non risponde: vidiq_job_poll mcpJobId job_c7d35c76-7dc9-459a-a074-54c387f1916e) | caption esatta nel prompt del task trig_016A3Ji1w6A1bDJdJNamy2Go (disattivato il 5/12; il testo della caption è copiato in jolly/leva-caption.txt)
- Carosello "Previdenza complementare" (8 slide) | PRONTO | cartella 2026-12/previdenza-complementare/ (slide-01..08.png) | caption jolly/previdenza-caption.txt | dati verificati il 7/12/2026 (se esce dopo il 17/12/2026: ricontrollare tetto 5.300 €, ISC COVIP, scaglioni IRPEF, eventuali decreti attuativi) | rifacimento: cancellare dopo l'uscita il vecchio post https://www.instagram.com/p/C8WwSyXiT0y/
- Carosello "Pianificazione finanziaria" | PROGRAMMATO Metricool mer 9/12 10:00 | spostabile
- Carosello "Budgeting" | PROGRAMMATO Metricool lun 14/12 18:30 | spostabile (spostato il 10/12: la settimana 7-13/12 era già a 5 post con le notizie)
- Carosello "Conto deposito vs ETF monetari" | IN BOZZA su Metricool (draft, non esce) dal 10/12 | da AGGIORNARE dopo la riunione BCE del 17/12 (tassi €STR e BCE nel testo e nelle slide sono del 3/12) e poi trattare come PRONTO; Metricool id 461990899 uuid -5354006260370879068

## DA PREPARARE (in quest'ordine, 2-3 alla volta, dal task del lunedì/giovedì)
1. PRIORITÀ (Luigi, 10/12/2026): "Warren Buffett: cosa ci lascia" — è morto l'1/12/2026 a 96 anni (comunicato Berkshire; confermato da CNBC, NPR, Washington Post il 1-2/12). Notizia virale: va preparato SUBITO e pubblicato come NOTIZIA (non come jolly) appena pronto, al primo slot libero, anche oltre i 5 post della settimana. Taglio: non un necrologio, ma 4-5 lezioni concrete di investimento con numeri verificati (rendimento storico di Berkshire vs S&P 500 con anni e fonte, lettera agli azionisti, consiglio sull'ETF S&P 500 alla moglie, liquidità record di Berkshire con data, Greg Abel CEO dal 1/1/2026). Ogni cifra in 2 fonti con data; niente citazioni lunghe; niente patrimonio se le fonti divergono.
2. PIC vs PAC (vecchio 09/09/2024; aggiungi esempio numerico)
3. Interesse composto "Inizia presto" (vecchio 16/06/2024)
4. Regola 50/30/20 rifatta (vecchio 13/08/2024; Warren 2005 verificata in 2 fonti)
5. Come scegliere il broker (senza raccomandare un broker, senza promo)
6. Ribilanciamento del portafoglio (backtest non fonte: non riusarlo)
7. Le tasse sugli investimenti in Italia (solo fonti ufficiali, data)
8. Cosa insegna Malkiel (A spasso per Wall Street, nessuna citazione lunga)
9. Diversificazione: perché non bastano più titoli
10. Inflazione e tassi di interesse (vecchio 30/10/2024; ricontrolla dati; il carosello sull'inflazione di Istat esce il 6/12, non duplicarlo)
11. Apple Intelligence aggiornato (solo se c'è ancora attualità)
12. Secondo reel sul reset giornaliero degli ETF a leva
13. Oro e Bitcoin: ha senso tenere un bene che non produce reddito? (idea di Luigi, 6/12/2026). Angolo: azioni = utili e dividendi, obbligazioni = cedole, oro e Bitcoin = nessun flusso, il rendimento dipende solo dal prezzo a cui li rivendi. Pro e contro in modo equilibrato (diversificazione, riserva di valore, volatilità, costi di custodia, drawdown storici), nessun consiglio. Dati (rendimenti e cali massimi) solo con date e in 2 fonti.

## CON FINESTRA (non sono jolly liberi)
- Stagione degli utili: solo tra il 12/01 e il 30/01/2027

## USATI
(nessuno ancora tramite il sistema jolly)

## IDEE IN ATTESA (non partire senza il via di Luigi)
- Serie quiz in stile Salesforce (reel senza voce, domanda + 3 risposte + conto alla rovescia + rivelazione). Due filoni: 'PERCHÉ?' per le notizie (titolo che scende dopo utili buoni, ecc.) e 'QUANTO?' per i calcoli evergreen (-50% poi +50% = 75; 1.000 € fermi con inflazione 5,5% = circa 948; interesse composto; leva 10 e -10%; mito o realtà). Costruzione locale, 0 crediti. Luigi (6/12): tenerlo a mente per altri casi, non partire ora.
