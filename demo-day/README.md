# Demo Day – Come preparare la presentazione

Corso intensivo di coding · Demo Day, 4 dicembre 2026

## Il formato

Avete 10 minuti a testa: 5 di presentazione, con la demo dal vivo dentro, e 5 di domande. Si fa tutto su Discord, condividendo lo schermo, e non serve aver messo l'app online: potete mostrarla anche in locale. Non conta avere l'app con più funzioni: conta far capire in fretta che problema risolve, farla vedere funzionare e saper spiegare perché l'avete costruita così.

- **Il totale è fisso, le parti no.** Dopo 5 minuti si passa alle domande, anche a metà frase. I tempi delle singole parti sono consigliati: gestiteli come serve alla vostra app.
- **Poche funzionalità, fatte bene.** Una o due, non tutte.
- **Le domande non sono un esame.** Vi chiederanno perché avete fatto certe scelte e come avete risolto certi problemi, non la teoria.

## La scaletta

La demo va messa presto, quando l'attenzione è più alta; la parte su come è fatta l'app va subito prima delle domande, così chi ascolta ha appena visto di cosa state parlando. È la struttura della prova generale del giorno 18: metà del tempo è demo. I tempi qui sotto sono consigliati: se la demo è più corta, avete più spazio per spiegare come è fatta l'app, e viceversa.

| Tempo consigliato | Parte | Cosa dite o mostrate | Cosa c'è a schermo |
| --- | --- | --- | --- |
| 0:00 – 0:45 | Apertura | Nome dell'app, il problema raccontato con una scena, per chi è | Slide 1 |
| 0:45 – 3:15 | Demo dal vivo | Il flusso principale dall'inizio alla fine, 1–2 funzionalità | L'app |
| 3:15 – 4:30 | Come è fatta | Architettura e la scelta tecnica di cui siete fieri | Slide 2–3 |
| 4:30 – 5:00 | Chiusura | Cosa fareste con un'altra settimana, link al repo (e all'app, se è online) | Slide 4 |
| 5:00 – 10:00 | Domande | Risposte brevi; se serve, aprite una slide di riserva | Slide di riserva |

## Le slide

Bastano 4 slide, più 3 o 4 di riserva per le domande. Le slide danno il contesto: non sostituiscono la demo.

| # | Slide | Cosa contiene |
| --- | --- | --- |
| 1 | Il problema | Nome dell'app e vostro nome; una scena concreta: chi ha il problema e perché oggi è scomodo |
| 2 | Come è fatta | Lo schema a blocchi: browser → frontend Next.js → API FastAPI → database PostgreSQL, con dove gira ogni pezzo |
| 3 | La scelta di cui sono fiero | Una sola scelta (come avete organizzato i dati, il login, un componente, un bug risolto) e il perché |
| 4 | E dopo | 2–3 cose che fareste con un'altra settimana, link al repo GitHub (e all'app, se è online) |

Regole di forma:

- Un'idea per slide, poche parole, testo grande (almeno 24 pt).
- Niente pagine di codice: se serve, un pezzo di 5–10 righe, ingrandito e spiegato.
- Dati e architettura disegnati a caselle e frecce, come in aula.
- Lo strumento è libero (Google Slides, PowerPoint, Canva): conta che si legga bene condiviso su Discord.

## La demo dal vivo

La demo racconta una storia: un utente arriva con un problema ed esce con il problema risolto. Scegliete un solo flusso e mostratelo dall'inizio alla fine.

Cosa mostrare, in quest'ordine:

1. Partite da dove comincia l'utente (la home o la lista principale), non dal README o dal codice.
2. Il login si fa di passaggio, con un utente già creato.
3. Una o due funzionalità principali: create qualcosa, fatelo comparire, modificatelo o eliminatelo.
4. Se avete i permessi e c'è tempo, mostrate cosa succede quando un utente prova a fare una cosa che non gli è permessa.
5. Chiudete sulla schermata che fa capire che il problema è risolto.

Come prepararla:

- **Dati di esempio realistici**, già nel database: nomi veri, niente «asdf» o «test1».
- **Un copione scritto**: cosa cliccate e cosa dite a ogni passaggio. Provatelo almeno due volte con il cronometro.
- **Schermo pulito**: zoom del browser al 125–150%, notifiche spente, schede inutili chiuse, condividete solo la finestra del browser.
- **Online o in locale**: il deploy non è obbligatorio, potete mostrare l'app in locale. Avviatela un quarto d'ora prima; se è online, apritela per tempo, perché la prima risposta dopo un po' di inattività può essere lenta.
- **Piano B**: se l'app non parte, un video di 2 minuti o degli screenshot; se la mostrate online, tenete pronta anche la versione in locale. Un piano B usato con calma non toglie punti.

## Le domande

Le domande riguardano le vostre scelte, non la teoria. Non c'è una risposta giusta: conta saper spiegare cosa avete fatto e perché.

| Tema | Domande tipo | Cosa tenere pronto |
| --- | --- | --- |
| I dati | «Perché hai organizzato i dati in queste tabelle?» «Come sono collegate queste due?» «Cosa succede ai dati collegati se elimino un elemento?» «Perché questo campo è obbligatorio e quest'altro no?» | Lo schema dei dati disegnato |
| Login e permessi | «Come funziona il login?» «Come salvi le password, e perché non in chiaro?» «Chi può fare cosa nella tua app?» «Cosa succede se un utente prova a modificare i dati di un altro?» | Il flusso: password con hash, token, permessi |
| Front e back | «Come parla il frontend con il backend?» «Cosa succede quando premo questo pulsante, dal click al database?» «Cosa vede l'utente se il backend non risponde?» | Le rotte principali, fetch, CORS |
| L'interfaccia | «Perché hai diviso la pagina in questi componenti?» «Dove tieni lo stato, e perché lì?» «Perché hai usato shadcn e Tailwind?» | I componenti di una pagina, disegnati a caselle |
| Online | «Dove gira l'app?» «Cosa hai cambiato, o cambieresti, per metterla online?» «Dove tieni le chiavi segrete?» | Vercel, variabili d'ambiente, CORS di produzione |
| Il prodotto | «Perché proprio questo problema?» «Perché questa funzionalità prima delle altre?» «Cosa hai deciso di lasciare fuori, e perché?» «Chi la userebbe davvero?» | La board del progetto |
| Il metodo | «Come hai organizzato il lavoro nei giorni di sprint?» «Come hai usato l'AI e come hai controllato quello che ti dava?» «Come hai verificato che una funzionalità funzionasse davvero?» | Un prompt che hai usato e cosa hai corretto nella risposta |
| Le difficoltà | «Qual è stato il bug più ostinato, e come l'hai trovato?» «Cosa rifaresti in modo diverso?» «Se avessi un'altra settimana, cosa aggiungeresti?» «Cosa sai fare oggi che prima del corso non sapevi?» | Una storia breve, con il finale |

Come rispondere:

- **In tre tempi**: cosa ho fatto, perché, cosa avrei potuto fare diversamente. Dai 30 ai 60 secondi.
- **Se non sapete, ditelo**: «Non l'ho fatto, ma lo farei così» vale più di una risposta inventata.
- **Se la domanda non è chiara**, ripetetela con parole vostre prima di rispondere.
- **Su FastAPI e Next.js** va benissimo dire che sono gli strumenti del corso; aggiungete cosa vi è piaciuto e cosa vi ha messo in difficoltà.

Slide di riserva, dopo la slide 4 (si aprono solo se qualcuno chiede):

- Lo schema dei dati, con le relazioni tra le tabelle
- Il flusso del login, passo per passo
- Un pezzo di codice di cui siete fieri, 10 righe al massimo
- La board del progetto su GitHub Projects

## Checklist

La sera prima:

- [ ] Le 4 slide e quelle di riserva sono pronte e si leggono condivise su Discord
- [ ] I dati di esempio sono nel database che userò nella demo
- [ ] Ho provato tutta la presentazione con il cronometro: slide e demo stanno in 5 minuti
- [ ] Il piano B è pronto: video o screenshot
- [ ] Il link al repo (e all'app, se è online) è nell'ultima slide

Il giorno stesso:

- [ ] Ho avviato l'app, in locale o online, almeno 15 minuti prima del mio turno
- [ ] Ho fatto il login con l'utente della demo
- [ ] Notifiche spente, schede chiuse, zoom del browser impostato
- [ ] Ho provato la condivisione dello schermo su Discord
