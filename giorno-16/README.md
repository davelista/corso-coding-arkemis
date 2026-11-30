# Giorno 16 · L'armadio

La mattina si parte con due aiutanti che trovate in ogni team: Prettier, che mette in ordine il codice, ed ESLint, che lo controlla. Poi lo stato sale nel padre, sulla pagina dell'isola. Dalle 11:10 arriva shadcn, una libreria di componenti che si copia nel progetto: con i suoi pezzi si costruisce la porta dell'armadio di Narnia. Il pomeriggio tutto questo entra nel vostro progetto.

| Quando | Cosa | Dove |
|---|---|---|
| 9:15 | Quiz: lo stato e le domande | AhaSlides |
| 9:40 | Prettier ed ESLint | `giorno-14/isola-next/` |
| 10:00 | Lo stato sale. Esercizio 1: un cannocchiale solo (`ListaLuoghi`, `CardLuogo`) | `giorno-14/isola-next/` |
| 11:25 | Tutti insieme: un progetto nuovo, con shadcn | `giorno-16/armadio-next/` |
| 12:30 | Esercizio 2: la porta dell'armadio (`Armadio`) | `giorno-16/armadio-next/` |
| 14:00 | La soluzione della porta | |
| 14:20 | Il vostro progetto | la cartella del vostro progetto |

## Stamattina: si riparte dalla pagina di venerdì

Il codice di venerdì è già nel vostro computer: alle 9:15 non si scarica niente. Dal terminale (su Windows: Ubuntu, WSL):

```bash
cd ~/corso-coding-arkemis/giorno-14/isola-next
npm run dev                  # poi aprite http://localhost:3000
```

**Venerdì non avete finito l'esercizio 2, il cannocchiale?** Prima scaricate il materiale di oggi:

```bash
cd ~/corso-coding-arkemis
git switch main
git pull
```

Se `git switch main` risponde «Your local changes would be overwritten»: scrivete `git stash` e rifate `git switch main`.

Poi in [`isola-partenza`](isola-partenza) c'è la pagina com'era alla fine dell'esercizio 2, ed è un progetto completo:

- **Avete ancora `giorno-14/isola-next`?** Copiate i file di `isola-partenza/app` dentro la vostra `giorno-14/isola-next/app`, sostituendo quelli che ci sono. Salvate e ricaricate il browser.
- **Non l'avete più, o vi manca `package.json`?** Oggi lavorate direttamente in `isola-partenza`:

```bash
cd ~/corso-coding-arkemis/giorno-16/isola-partenza
npm install
npm run dev                  # poi aprite http://localhost:3000
```

Se `git pull` risponde «untracked working tree files would be overwritten»: avevate creato a mano qualche file in `giorno-16/isola-partenza` (`package.json`, `package-lock.json`, `next.config.mjs`, `jsconfig.json`). Cancellateli e rifate `git pull`.

## Prettier ed ESLint, su isola-next

Prima fermate il server con **Ctrl+C**. Poi, nella cartella `giorno-14/isola-next` (o `giorno-16/isola-partenza`, se lavorate lì):

```bash
# Prettier, il sarto: mette in ordine la forma
npm install --save-dev --save-exact prettier
echo "{}" > .prettierrc
npx prettier . --write

# ESLint, il controllore: cerca errori e trappole
npm i -D eslint eslint-config-next eslint-config-prettier
```

Poi un file nuovo, `eslint.config.mjs`, nella cartella `isola-next`, accanto a `package.json`:

```js
import { defineConfig } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import prettier from "eslint-config-prettier/flat";

export default defineConfig([...nextVitals, prettier]);
```

E infine:

```bash
npx eslint .                 # file, riga e nome della regola
npm run dev                  # si riaccende la pagina
```

In VS Code, una volta sola: l'estensione **Prettier - Code formatter** (e, se volete gli avvisi sottolineati nel codice, l'estensione **ESLint**). Nelle impostazioni: **Default Formatter** su Prettier e **Format On Save** acceso.

| ESLint dice | Vuol dire, e si sistema così |
|---|---|
| `` `'` can be escaped with `&apos;` `` (react/no-unescaped-entities) | Un apostrofo nel testo JSX: mettete il testo tra graffe e virgolette, `{"L'isola che non c'è"}` |
| `React Hook useEffect has a missing dependency` (react-hooks/exhaustive-deps) | `useEffect` usa una funzione definita fuori: spostatela dentro `useEffect` |
| `` Using `<img>` could result in slower LCP `` (@next/next/no-img-element) | In Next le immagini si mettono con `<Image>` da `next/image` |
| `React Hook "useState" is called conditionally` (react-hooks/rules-of-hooks) | `useState` dentro un `if`: gli hook vanno in cima al componente, sempre |

**E il backend?** In Python lo stesso lavoro lo fa Ruff: `ruff format` mette in ordine, `ruff check` controlla.

## Lo stato sale

Se due componenti fratelli devono mettersi d'accordo, lo stato sale nel padre comune più vicino:

- **giù i dati**, con le props: `aperto={scelto === luogo.id}`
- **su le chiamate**, con una funzione passata come prop: `onCerca={() => apri(luogo.id)}`

| Esercizio | Cosa | File |
|---|---|---|
| 1 · Un cannocchiale solo | Si apre una scheda alla volta: lo stato `scelto` sta in `ListaLuoghi` | `ListaLuoghi.jsx`, `CardLuogo.jsx` |

## Alle 11:25: un progetto nuovo, con shadcn

Nel terminale di isola-next prima **Ctrl+C**: la porta 3000 serve all'armadio.

```bash
cd ~/corso-coding-arkemis
git switch main
git pull
cd giorno-16
npx create-next-app@latest armadio-next --js --tailwind --no-eslint --app
cd armadio-next
npx shadcn@latest init -d
npx shadcn@latest add button card input label
npm run dev                  # poi il browser: localhost:3000
```

- `create-next-app` può fare ancora una domanda: va bene la risposta già scelta (Invio).
- `npx` può chiedere «Ok to proceed?»: `y` e Invio.
- `init -d` si fa **una volta per progetto**; `add` ogni volta che serve un pezzo.

Dopo, nel progetto ci sono due cartelle `components`:

| Cartella | Di chi è |
|---|---|
| `components/ui/` | I pezzi di shadcn: `button.jsx`, `card.jsx`, `input.jsx`, `label.jsx`. Sono vostri: apriteli |
| `app/components/` | I vostri componenti, come per l'isola: ci va `Armadio.jsx` |

### I pezzi, in breve

```jsx
import { Button } from "@/components/ui/button";       // con le graffe: shadcn esporta per nome
import { Card, CardHeader, CardTitle, CardDescription, CardContent, CardFooter } from "@/components/ui/card";

<Button variant="outline" size="sm" className="w-full">Torna nella stanza</Button>
```

- `@` vuol dire: la cartella principale del progetto (`armadio-next`).
- `variant`: `default`, `secondary`, `outline`, `ghost`, `destructive`, `link`.
- Un campo che ricorda: `value={nome}` e `onChange={(e) => setNome(e.target.value)}`, con `useState("")`.

L'esercizio 2, la porta dell'armadio, è sulle slide verdi: consegna, passi e soluzione.

## Se qualcosa non va

| Se vedete | Cosa fate |
|---|---|
| `Module not found: Can't resolve '@/components/ui/card'` | Manca un add: `npx shadcn@latest add card`, dentro `armadio-next` |
| `Card is not defined` | Manca l'import, con le graffe |
| `You're importing a component that needs useState` | Manca `"use client"` sulla prima riga di `Armadio.jsx` |
| Nel campo non si riesce a scrivere | C'è `value` ma manca `onChange` |
| `A component is changing an uncontrolled input to be controlled` | Lo stato parte da `useState()`: scrivete `useState("")` |
| `Armadio doesn't exist in target module` | Manca la riga di `Armadio` in `app/components/index.js` |
| `could not detect a supported framework` | shadcn lanciato nella cartella sbagliata: `cd armadio-next`, e rifate |

## Il pomeriggio: il vostro progetto

1. **Gli strumenti**, nella cartella del vostro frontend: shadcn (`init -d` e gli `add` che servono), poi Prettier ed ESLint come stamattina. Il frontend non c'è ancora? `create-next-app`.
2. **Lo stato al posto giusto**: per ogni stato, serve a un componente solo o a più fratelli? Se a più fratelli, sale nel padre.
3. **Una pagina che parla**: almeno una pagina che legge la vostra API, con `useEffect` e `fetch`, come venerdì.

Prima di ogni pull request: `npx prettier . --write` e `npx eslint .`. Poi due compagni la rivedono, e il merge.
