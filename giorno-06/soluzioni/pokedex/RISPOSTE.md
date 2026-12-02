# Il Pokédex del professor Oak · risposte

Controllate su pokeapi.co il 15 novembre 2026. `verifica.py` accetta anche le varianti ovvie (maiuscole, «460 kg», «404 Not Found», «poison e ghost», l'header intero con `; charset=utf-8`).

| # | Richiesta | Risposta | Dove si legge |
|---|---|---|---|
| 1 | `GET /pokemon/pikachu` | **electric** | `types[0].type.name` |
| 2 | `GET /pokemon/133` | **eevee** | `name` |
| 3 | `GET /pokemon/snorlax` | **460** (kg) | `weight` = 4600 ettogrammi |
| 4 | `GET /pokemon/bulbasaur` | **chlorophyll** | `abilities`, quella con `is_hidden: true` (l'altra è overgrow) |
| 5 | `curl -i …/pokemon/missingno` | **404** | Prima riga; il corpo è `{"status":404,"message":"Not Found"}` |
| 6 | `curl -i …/pokemonn/pikachu` | **400** | Corpo: `"Invalid endpoint or resource formatting"` |
| 7 | `curl -i …/pokemon/pikachu` | **application/json** | Header `content-type: application/json; charset=utf-8` |
| 8 | `GET /pokemon?limit=1&offset=150` | **mew** | `results[0].name` |
| 9 | `/pokemon/pikachu` → `species.url` → `/pokemon-species/25/` | **pichu** | `evolves_from_species.name` |
| 10 | `/pokemon?limit=1&offset=93` → `/pokemon/94/` | **ghost, poison** | È **Gengar**: l'ombra che si è mangiata i dati |
| 11 | `/pokemon-species/eevee` → `evolution-chain/67` | **8** | `chain.evolves_to`: vaporeon, jolteon, flareon, espeon, umbreon, leafeon, glaceon, sylveon |

## Spunti per il confronto finale

- **5 contro 6**: 404 = l'indirizzo è giusto ma quella risorsa non c'è; 400 = l'indirizzo stesso è sbagliato. In tutti e due i casi è «colpa» del client: famiglia 4xx.
- **Maiuscole**: `/pokemon/Pikachu` funziona lo stesso (PokeAPI converte in minuscolo). Non è una regola di HTTP: dipende da come è scritto il server. In FastAPI, per esempio, `/navi` e `/Navi` sono due percorsi diversi: il secondo dà 404.
- **La POST** (domanda per chi finisce prima): risponde **403** con una pagina HTML. PokeAPI è di sola lettura: accetta solo GET. Un'API che progettiamo noi direbbe meglio 405 (Method Not Allowed), e in JSON: oggi pomeriggio, con FastAPI, lo vedono succedere da soli.
- **offset da 0**: lo stesso «si conta da 0» degli indici delle liste in Python (`nomi[0]`).
- **Seguire i link** (9, 10, 11): una risposta contiene gli indirizzi delle richieste successive. Il frontend fa esattamente questo.
- Il campo `count` della lista (1351 oggi) cambia quando escono Pokémon nuovi: per questo non è una domanda.

## Domande bonus (12–19) · verificate il 16 novembre 2026

| # | Risposta | Note |
|---|---|---|
| 12 | 1351 | Il numero cresce con i giochi nuovi: se cambia, va rigenerata l'impronta in `verifica_extra.py` |
| 13 | bug, steel, grass, ice | `verifica_extra.py` accetta anche i nomi italiani (coleottero, acciaio, erba, ghiaccio) |
| 14 | forest, 190 | Sta in `/pokemon-species/pikachu`, non in `/pokemon/pikachu` |
| 15 | Fulmine, 90 | |
| 16 | spearow | `next` = `…/pokemon?offset=20&limit=20`: si collega alla domanda 8 |
| 17 | 200, 404 | La PokeAPI accetta le maiuscole: «come si comporta un'API lo scopri provando» |
| 18 | — | Da discutere: di solito la seconda volta è più veloce (cache del browser o del server), ma non è garantito |
| 19 | Host, User-Agent, Accept | |
