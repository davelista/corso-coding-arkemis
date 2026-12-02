# Il vagone fantasma della Linea Menta · Soluzione

**Colpevole:** Furio Ganassi, manutentore della squadra Notte 3.
**Mandante (extra):** Ercole Ravanelli, ristoratore rivale dello chef.

Le query complete sono in `soluzione.sql`, l'output atteso in `soluzione_output.txt`. Provalo da solo almeno una volta prima della lezione (30 minuti): `createdb giallo && psql -d giallo -f giallo.sql`.

## Il percorso

| # | Cosa si cerca | Concetti | Risultato |
|---|---|---|---|
| 1 | Il verbale del 13/10 sulla Linea Menta | `WHERE`, `LIKE` | Due verbali: il piccione (depistaggio) e la scomparsa. Due testimoni senza nome |
| 2a | Il sassofonista di Porta Codice | `JOIN` licenze_artisti → persone | Fernando Pozzi (a Porta Codice suonano in tre; a Piazza Query c'è un altro sassofonista) |
| 2b | La signora all'ultimo civico di Via dei Tornelli | `ORDER BY civico DESC LIMIT 1` | Adalgisa Brivio, civico 41 |
| 3 | Le loro testimonianze | `JOIN` testimonianze → persone | Giacca da manutentore, abbonamento **annuale** che inizia con **MN-77**, ore 23:49. Porta di servizio di Vecchia Fiera aperta con un badge **all'1:12** |
| 4 | Pista abbonamento | `JOIN` a tre tabelle, `LIKE`, `BETWEEN` | Due sospettati: Tiziano Bellotti (idraulico, 23:47) e Furio Ganassi (manutentore, 23:49) |
| 5 | Chi è sceso dal treno | `WHERE ... IN` | Bellotti esce a Piazza Query alle 23:59: era sul treno arrivato. Ganassi non esce da nessun tornello |
| 6 | Pista badge | `JOIN` accessi_badge → dipendenti → persone | Badge B-0451 di **Ugo Ferri**, squadra Notte 3, il **14** ottobre all'1:12 |
| 7 | Ugo era in ferie | `JOIN` con ferie | A Cagliari dal 5 al 18 ottobre: qualcuno ha usato il suo badge |
| 8 | La squadra di Ugo | `JOIN` dipendenti → persone → abbonamenti | Nella Notte 3 l'unico con MN-77 annuale è Furio Ganassi |

`SELECT verifica('Furio Ganassi');` risponde ESATTO e **mostra la confessione**, che contiene gli indizi per il mandante: chiamava da un fisso, dopo le 22, telefonate sotto il minuto, tre bonifici.

## Extra: il mandante

| # | Cosa si cerca | Concetti | Risultato |
|---|---|---|---|
| E1 | Chi ha fatto tre bonifici a Ganassi | `GROUP BY`, `HAVING COUNT(*) = 3` | Due persone: la mamma Rosaria (3 × 50 €, «per la palestra») ed Ercole Ravanelli (6.000 € in tutto) |
| E2 | Chi lo chiamava da un fisso dopo le 22 | `JOIN` telefonate → telefoni → persone, `GROUP BY`, `MAX(durata_sec)` | La mamma (13 telefonate da quasi un'ora), una ristoratrice (una sola) e Ravanelli (4 telefonate sotto il minuto) |
| E3 | L'incrocio | — | Ercole Ravanelli |

## I depistaggi, e cosa insegnano

- **Il piccione** del verbale delle 18:20: leggere bene, non fermarsi alla prima riga.
- **Gli abbonamenti MN-77 mensili** passati nella stessa finestra: serve filtrare anche il tipo.
- **Un MN-77 annuale alle 22:10** e uno a Largo Commit alle 23:45: serve filtrare orario e stazione.
- **L'1:12 del 14**, non del 13: le date dopo mezzanotte.
- **Il badge di Ugo**: il dato dice chi è il titolare, non chi l'ha usato.
- **La mamma**: tre bonifici e telefonate dopo le 22, ma lunghissime. Serve un secondo aggregato.
- **Il sous-chef** che «odia» lo chef: movente, ma nessun dato contro di lui.

## In aula

- **Scorciatoie possibili.** Leggere direttamente tutte le testimonianze, oppure partire dalla porta di Vecchia Fiera. Vanno bene: è sempre ragionamento con le query. Chi prova tutti i nomi con `verifica` deve saper scrivere quella query: applauso.
- **12:00, pausa.** Chi non ha ancora trovato i due testimoni riceve l'aiuto 1 in chat.
- **12:40.** Chi è fermo da 15 minuti apre l'aiuto successivo.
- **12:50, chiusura.** Fai raccontare la soluzione a una coppia che l'ha trovata, partendo dalla sua bacheca su Mural, e chiedi a un'altra coppia la strada diversa che ha preso.
- **Chi finisce presto.** Prima il mandante, poi SQL Murder Mystery (mystery.knightlab.com), in inglese, nel browser.
