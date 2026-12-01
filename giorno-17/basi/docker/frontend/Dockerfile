# DOCKERFILE DEL FRONTEND (Next.js)
# Dove va: nella cartella del frontend, accanto a package.json e package-lock.json.
# Costruire:  docker build -t progetto-web .
# Accendere:  docker run -p 3000:3000 progetto-web      poi http://localhost:3000

# 1. Si parte da un'immagine che ha già Node dentro (alpine: la versione leggera)
FROM node:24-alpine

# 2. La cartella di lavoro, dentro il container
WORKDIR /app

# 3. Prima solo la lista delle librerie...
COPY package.json package-lock.json ./

# 4. ...e si installano, esattamente come in package-lock.json
RUN npm ci

# 5. Poi tutto il resto del codice
COPY . .

# 6. L'indirizzo dell'API. Le variabili NEXT_PUBLIC_ finiscono dentro il sito
#    al momento della build, quindi si danno qui, non a docker run.
#    È il browser a chiamare l'API: l'indirizzo deve funzionare dal browser,
#    quindi localhost:8000, non il nome del servizio di Compose.
#    Se nel vostro codice l'indirizzo è scritto a mano, questa riga non cambia niente.
ARG NEXT_PUBLIC_API_URL=http://localhost:8000
ENV NEXT_PUBLIC_API_URL=$NEXT_PUBLIC_API_URL

# 7. Si costruisce il sito, come farà Vercel
RUN npm run build

# 8. La porta di Next.js
EXPOSE 3000

# 9. Il comando che parte: il sito costruito, in modalità produzione
CMD ["npm", "start"]
