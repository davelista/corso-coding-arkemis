# Le basi, pronte da copiare

File già scritti per il **vostro progetto**: il metro (GitHub Actions) e la borsa (Docker). Si copiano, si cambia il nome di una cartella, e funzionano.

Tutti partono da questa struttura. La vostra è diversa? Va bene: cambiate i nomi `frontend` e `backend` nei file con quelli delle vostre cartelle.

```
il-vostro-progetto/
├── .github/workflows/controlli.yml   ← uno dei tre file di github-actions
├── compose.yaml                      ← da docker/
├── .env                              ← da docker/.env.example, MAI su GitHub
├── frontend/
│   ├── Dockerfile                    ← da docker/frontend/
│   ├── .dockerignore                 ← da docker/frontend/
│   ├── package.json
│   └── package-lock.json
└── backend/
    ├── Dockerfile                    ← da docker/backend/
    ├── .dockerignore                 ← da docker/backend/
    ├── main.py
    └── requirements.txt
```

> Su Mac e in VS Code i file che iniziano con il punto (`.github`, `.dockerignore`, `.env.example`) a volte non si vedono nel Finder: apriteli da VS Code. Su GitHub si vedono sempre.

## 1 · Il metro: GitHub Actions

Scegliete **un** file, copiatelo nel vostro repo in `.github/workflows/controlli.yml` (il nome di destinazione è sempre questo).

| File | Per chi | Cosa controlla |
|---|---|---|
| [`controlli-completo.yml`](github-actions/controlli-completo.yml) | Chi ha frontend e backend | ESLint e build del frontend, Ruff sul backend |
| [`controlli-frontend.yml`](github-actions/controlli-frontend.yml) | Chi ha solo il frontend, o lo vuole controllare da solo | ESLint e build |
| [`controlli-backend.yml`](github-actions/controlli-backend.yml) | Chi non ha ancora il frontend | Ruff sul Python |

Dentro ogni file ci sono **comandi in più, spenti** (le righe con `#` dopo `IN PIÙ`). Per accenderne uno: selezionate le sue righe, **non** quella che inizia con `IN PIÙ`, e premete Ctrl+/ (Cmd+/ su Mac).

| Comando in più | Cosa fa | Cosa serve prima |
|---|---|---|
| `npx prettier . --check` | Controlla che il codice sia in ordine, senza cambiarlo | Prettier installato nel frontend (lunedì) |
| `npm test` | Lancia i test del frontend | Uno script `"test"` in `package.json` |
| `ruff format --check .` | Come Prettier, ma per il Python | Niente: Ruff c'è già |
| `pip install -r requirements.txt pytest` e `pytest` | Lancia i test del backend | Almeno un file `test_*.py` |
| `docker build -t prova-backend …` | Controlla che l'immagine Docker si costruisca | Il Dockerfile nel backend (sotto) |

Prima di ogni push, gli stessi controlli sul vostro computer:

```bash
# nel frontend
npx eslint .
npm run build
npx prettier . --check     # se l'avete acceso

# nel backend, venv acceso
pip install ruff
ruff check .               # trova gli errori
ruff check --fix .         # sistema da solo quelli facili
ruff format .              # mette in ordine la forma (se avete acceso ruff format --check)
```

## 2 · La borsa: Docker

Per il progetto **Docker non è obbligatorio**: giovedì il deploy si fa su Vercel, senza Docker. Questi file servono a chi vuole provarlo, o a farlo girare tutto insieme sul proprio computer.

| File | Dove va | A cosa serve |
|---|---|---|
| [`docker/backend/Dockerfile`](docker/backend/Dockerfile) | Nella cartella del backend | La ricetta dell'immagine dell'API |
| [`docker/backend/.dockerignore`](docker/backend/.dockerignore) | Nella cartella del backend | Cosa non copiare: `.venv`, `.env`… |
| [`docker/frontend/Dockerfile`](docker/frontend/Dockerfile) | Nella cartella del frontend | La ricetta dell'immagine del sito |
| [`docker/frontend/.dockerignore`](docker/frontend/.dockerignore) | Nella cartella del frontend | Cosa non copiare: `node_modules`, `.next`… |
| [`docker/compose.yaml`](docker/compose.yaml) | Nella cartella principale | Accende database, API e sito insieme |
| [`docker/.env.example`](docker/.env.example) | Nella cartella principale, **copiato in `.env`** | I valori delle variabili |

### Un pezzo alla volta, con docker run

```bash
# il backend
cd backend
docker build -t progetto-api .
docker run -p 8000:8000 --env-file .env progetto-api        # poi http://localhost:8000/docs

# il frontend
cd frontend
docker build -t progetto-web .
docker run -p 3000:3000 progetto-web                        # poi http://localhost:3000
```

Attenzione: con `docker run` il backend non trova il database se nel `.env` c'è `localhost`, perché dentro il container `localhost` è il container stesso. Con Docker Desktop, per il Postgres del vostro computer scrivete `host.docker.internal` al posto di `localhost`. Oppure usate Compose, qui sotto.

### Tutto insieme, con Compose

```bash
cp .env.example .env               # una volta sola, poi mettete i valori veri
docker compose up --build -d       # accende tutto
docker compose ps                  # chi è acceso
docker compose logs -f api         # cosa scrive il backend (Ctrl+C per uscire)
docker compose down                # spegne tutto, i dati del database restano
docker compose down -v             # spegne tutto e CANCELLA i dati del database
```

Poi: sito su http://localhost:3000, API su http://localhost:8000/docs. Con Compose il database si chiama `db`: nel `.env` l'indirizzo è `...@db:5432/...`.

### Gli altri comandi di Docker

| Comando | Cosa fa |
|---|---|
| `docker images` | Le immagini che avete |
| `docker ps` | I container accesi (`docker ps -a`: anche quelli spenti) |
| `docker run -d --name api -p 8000:8000 progetto-api` | Accende in sottofondo, con un nome |
| `docker logs api` | Cosa ha scritto il programma |
| `docker stop api` | Spegne il container |
| `docker rm api` | Lo cancella (prima va spento) |
| `docker exec -it api sh` | Apre un terminale dentro il container (`exit` per uscire) |
| `docker image prune` | Cancella le immagini vecchie che non usate più |

### Se qualcosa non va

| Se vedete | Cosa fate |
|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktop è spento: apritelo |
| `port is already allocated` | Quella porta è occupata: spegnete l'altro programma, o usate `-p 9000:8000` |
| `Conflict. The container name "/api" is already in use` | `docker rm api`, poi di nuovo `docker run` |
| `pg_config executable not found` (durante la build) | In `requirements.txt` usate `psycopg2-binary` o `psycopg[binary]` |
| `exec: "fastapi": executable file not found` | In `requirements.txt` serve `fastapi[standard]`, oppure usate la riga `uvicorn` del Dockerfile |
| Il sito si apre ma non arrivano i dati | Il CORS del backend deve permettere `http://localhost:3000` |
