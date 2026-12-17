# Riserva JOLLY di @pillolediwallstreet
Argomenti senza scadenza: escono nei giorni liberi (nessun post a data fissa, nessuna notizia forte). Aggiornato il 17/12/2026 (riserva: 2 jolly PRONTI + 1 in bozza; da preparare dal punto 3).
Stato: PRONTO (materiale finito, non programmato), PROGRAMMATO (già su Metricool/vidIQ, ma spostabile se arriva una notizia), DA PREPARARE, USATO.

## COME SI PUBBLICA UN REEL JOLLY (importante)
NON usare vidiq_instagram_publish_reel: pubblica subito. Per programmare all'ora giusta: vidiq_video_upload (url = videoUrl; dà uploadId e videoUrl), poi vidiq_social_post_draft_create (INSTAGRAM, platformAccountId 30100324122892588, publishAt nel futuro con fuso, text = caption, media = video, ready true), poi vidiq_social_post_publish con postId e ultima revision. Verifica con vidiq_social_post_list.

## PRONTI / PROGRAMMATI
- Carosello "Previdenza complementare" (8 slide) | PRONTO | cartella 2026-12/previdenza-complementare/ (slide-01..08.png) | caption jolly/previdenza-caption.txt | dati verificati il 7/12/2026 (se esce dopo il 17/12/2026: ricontrollare tetto 5.300 €, ISC COVIP, scaglioni IRPEF, eventuali decreti attuativi) | rifacimento: cancellare dopo l'uscita il vecchio post https://www.instagram.com/p/C8WwSyXiT0y/
- Carosello "PIC vs PAC" (8 slide) | PRONTO | cartella 2026-12/pic-vs-pac/ (slide-01..08.png) | caption jolly/pic-pac-caption.txt | hook alternativi jolly/pic-pac-hook.txt | dati verificati il 10/12/2026 (studi Vanguard 2023 e Northwestern Mutual; se esce dopo il 20/12/2026: ricontrollare che le due fonti siano invariate) | rifacimento del post del 09/09/2024
- Carosello "Conto deposito vs ETF monetari" | IN BOZZA su Metricool (draft, non esce) dal 10/12 | da AGGIORNARE dopo la riunione BCE del 17/12 (tassi €STR e BCE nel testo e nelle slide sono del 3/12) e poi trattare come PRONTO; Metricool id 461990899 uuid -5354006260370879068

## POST A DATA FISSA GIÀ PROGRAMMATI (non jolly)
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

## CON FINESTRA (non sono jolly liberi)
- Stagione degli utili: solo tra il 12/01 e il 30/01/2027

## USATI
- Pianificazione finanziaria: pubblicato il 9/12/2026
- Reel "La leva": PROGRAMMATO vidIQ gio 17/12/2026 18:30 (post 1f645b0d-a839-46d7-961e-c502f11c7c38)
- Budgeting: pubblicato il 13/12/2026 alle 18:30 (spostato dalla programmazione di lun 14/12; il vecchio post C8ULUr9ixl9 va cancellato da Luigi)

## IDEE IN ATTESA (non partire senza il via di Luigi)
- Serie quiz in stile Salesforce (reel senza voce, domanda + 3 risposte + conto alla rovescia + rivelazione). Due filoni: 'PERCHÉ?' per le notizie (titolo che scende dopo utili buoni, ecc.) e 'QUANTO?' per i calcoli evergreen (-50% poi +50% = 75; 1.000 € fermi con inflazione 5,5% = circa 948; interesse composto; leva 10 e -10%; mito o realtà). Costruzione locale, 0 crediti. Luigi (6/12): tenerlo a mente per altri casi, non partire ora.
