# DOCKERFILE DEL BACKEND (FastAPI)
# Dove va: nella cartella del backend, accanto a main.py e requirements.txt.
# Costruire:  docker build -t progetto-api .
# Accendere:  docker run -p 8000:8000 --env-file .env progetto-api

# 1. Si parte da un'immagine che ha già Python dentro
FROM python:3.12-slim

# 2. La cartella di lavoro, dentro il container
WORKDIR /app

# 3. Prima solo la lista delle librerie (l'impasto della pizza)...
COPY requirements.txt .

# 4. ...e si installano. Si rifà solo se cambia requirements.txt
#    Per PostgreSQL in requirements.txt usate psycopg[binary] o psycopg2-binary:
#    le versioni senza "binary" qui non si installano.
RUN pip install --no-cache-dir -r requirements.txt

# 5. Poi tutto il resto del codice (il condimento)
COPY . .

# 6. La porta su cui ascolta l'API
EXPOSE 8000

# 7. Il comando che parte quando si accende il container.
#    fastapi run ascolta su 0.0.0.0, cioè anche da fuori del container.
#    Serve fastapi[standard] in requirements.txt. Se avete solo fastapi e uvicorn,
#    usate la riga commentata qui sotto al posto di questa.
CMD ["fastapi", "run", "main.py", "--port", "8000"]
# CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
