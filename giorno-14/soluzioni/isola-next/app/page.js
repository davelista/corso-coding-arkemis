import Intestazione from "./components/Intestazione.jsx";
import Pergamena from "./components/Pergamena.jsx";
import ListaLuoghi from "./components/ListaLuoghi.jsx";
import Finale from "./components/Finale.jsx";
import Piede from "./components/Piede.jsx";

function Home() {
  const ritrovata = true; // false finché la caccia non è finita

  return (
    <main className="min-h-screen bg-slate-900 p-8 text-slate-100">
      <div className="mx-auto max-w-5xl">
        <Intestazione />
        <Pergamena>
          <p>Stanotte l'ombra di Peter è scappata. Campanellino ha
            segnato sei luoghi sulla mappa: cerchiamola!</p>
        </Pergamena>
        <ListaLuoghi />
        {ritrovata && <Finale luogo="Londra" />}
        <Piede />
      </div>
    </main>
  );
}

export default Home;
