# 1. Si parte da un'immagine che ha già Python dentro
FROM python:3.12-slim

# 2. La cartella di lavoro, dentro il container
WORKDIR /app

# 3. Prima solo la lista delle librerie...
COPY requirements.txt .

# 4. ...e si installano
RUN pip install --no-cache-dir -r requirements.txt

# 5. Poi tutto il resto del codice
COPY . .

# 6. La porta su cui ascolta l'API
EXPOSE 8000

# 7. Il comando che parte quando si accende il container
CMD ["fastapi", "run", "main.py", "--port", "8000"]
