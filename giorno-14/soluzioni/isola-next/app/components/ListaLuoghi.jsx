import CardLuogo from "./CardLuogo.jsx";
import { luoghi } from "../dati.js";

function ListaLuoghi() {
  return (
    <section className="grid grid-cols-1 gap-6 md:grid-cols-3">
      {luoghi.map((luogo) => (
        <CardLuogo
          key={luogo.id}
          nome={luogo.nome}
          emoji={luogo.emoji}
          descrizione={luogo.descrizione}
          indizio={luogo.indizio}
          esplorato={luogo.esplorato}
        />
      ))}
    </section>
  );
}

export default ListaLuoghi;
