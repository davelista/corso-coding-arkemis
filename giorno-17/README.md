# Giorno 17 · La borsa e il metro

La mattina due attrezzi che trovate in ogni team. **Docker**, la borsa di Mary Poppins: un container porta con sé il programma e tutto quello che gli serve, e parte uguale su qualsiasi computer. **GitHub Actions**, il suo metro: a ogni pull request un computer nuovo scarica il vostro codice e lo misura, verde o rosso. Il pomeriggio è del vostro progetto: giovedì si va online.

| Quando | Cosa | Dove |
|---|---|---|
| 9:15 | Quiz: la porta e le domande | AhaSlides |
| 9:45 | Docker: lo mostro io, voi guardate | `giorno-17/borsa-api/` |
| 11:00 | GitHub Actions: il workflow, riga per riga | `giorno-17/esempi/controlli.yml` |
| 11:45 | Esercizio: il primo semaforo verde | il repo del **vostro progetto** |
| 14:00 | Il vostro progetto, e la lista per giovedì | il repo del vostro progetto |

Per avere la cartella di oggi:

```bash
cd ~/corso-coding-arkemis
git switch main
git pull
```

## borsa-api: la demo su Docker

Un FastAPI piccolo come quelli che conoscete, con due file in più: `Dockerfile` (la ricetta) e `.dockerignore` (cosa lasciare fuori dalla borsa). **Docker oggi non serve installarlo.** Chi l'ha già, o vuole provarlo a casa con [Docker Desktop](https://www.docker.com/products/docker-desktop/):

```bash
cd ~/corso-coding-arkemis/giorno-17/borsa-api
docker build -t borsa-api .                       # prepara la borsa: l'immagine
docker run -p 8000:8000 borsa-api                 # apre la borsa: il container
# poi http://localhost:8000/docs
docker run -p 8000:8000 -e TATA="Mary" borsa-api  # con una variabile d'ambiente
```

| Comando | Cosa fa |
|---|---|
| `docker build -t nome .` | Costruisce l'immagine dal Dockerfile di questa cartella |
| `docker images` | Elenca le immagini |
| `docker run -p 8000:8000 nome` | Accende un container; `-p` collega porta del computer : porta del container |
| `docker ps` | Elenca i container accesi, con il loro ID |
| `docker logs <id>` | Mostra cosa ha scritto il programma |
| `docker stop <id>` | Spegne il container |

## L'esercizio: il primo semaforo verde

Si lavora nel repo **del vostro progetto**, non in quello del corso. Nelle stanze, a turno: uno condivide e fa, gli altri leggono e controllano.

1. Nel repo del progetto: `git switch main`, `git pull`, `git switch -c controlli`
2. Nella cartella principale create `.github`, dentro `workflows`, dentro `controlli.yml`
3. Dentro copiate [`esempi/controlli.yml`](esempi/controlli.yml). Cambiate `frontend` con il nome della cartella dove c'è il vostro `package.json` (un punto `.` se è nella cartella principale)
4. Sul vostro computer, nella cartella del frontend: `npx eslint .` e `npm run build`. Errori? Si sistemano prima del push
5. `git add .`, `git commit -m "Aggiungo i controlli"`, `git push -u origin controlli`, e aprite la pull request
6. Guardate il pallino: giallo, poi verde. Poi scrivete un apostrofo in un testo JSX (`L'ombra`), push: rosso. Leggete il log, correggete con `{"L'ombra"}`, push: verde

**Fatto quando:** nella vostra PR «Controlli / frontend» ha la spunta verde, dopo essere stato rosso una volta.

**Per chi corre:** in fondo a `controlli.yml` c'è il job `backend`, commentato. Selezionate le righe da `# backend:` fino in fondo e premete Ctrl+/ (Cmd+/ su Mac). Controlla il Python con Ruff. Rosso? Sul vostro computer `pip install ruff`, poi `ruff check --fix .`.

### Se qualcosa non va

| Se vedete | Cosa fate |
|---|---|
| La scheda Actions è vuota | Il file non è in `.github/workflows`: il punto, la s finale. O non avete fatto push |
| `Invalid workflow file` | Il rientro è sbagliato: spazi, mai Tab. Ricopiate il file e cambiate solo `frontend` |
| `No such file or directory` | `frontend` non è il nome giusto: la cartella dove c'è il `package.json` |
| `npm ci` … `package-lock.json` | Il `package-lock.json` non è nel repo: `git add`, commit, push |
| `eslint: not found` | ESLint non è installato nel frontend: `npm i -D eslint eslint-config-next` |
| `error` … `react/no-unescaped-entities` | È il metro che funziona: `npx eslint .` in locale, correggete, push |
| Build: `fetch failed`, `ECONNREFUSED` | Una pagina chiama l'API mentre si costruisce: spostate la chiamata in `useEffect` |

## Prima di giovedì, la lista

| Cosa | Perché | Come controllo |
|---|---|---|
| `package-lock.json` nel repo | Vercel installa le librerie da lì | Su GitHub, nella cartella del frontend, c'è |
| `requirements.txt` completo | Vercel installa solo quello che c'è scritto | Venv acceso: `pip freeze > requirements.txt` |
| `.env` fuori da Git | Su GitHub i segreti li legge chiunque | Su GitHub il `.env` non c'è; è nel `.gitignore` |
| `.env.example` nel repo | La lista delle variabili, senza i valori | `DATABASE_URL=`, `SECRET_KEY=` e le altre |
| Dove c'è `localhost:8000` | Giovedì l'indirizzo dell'API cambia | Ctrl+Shift+F nel frontend: segnatevi i file |
| Tutto su `main`, verde | Giovedì Vercel prende `main` | Spunta verde accanto all'ultimo commit |
