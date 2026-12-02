"use client";

import { useState } from "react";
import CardLuogo from "./CardLuogo.jsx";
import { luoghi } from "../dati.js";

export default function ListaLuoghi() {
  const [scelto, setScelto] = useState(null);
  const [letti, setLetti] = useState(0);

  function apri(id) {
    if (scelto === id) {
      setScelto(null);
    } else {
      setScelto(id);
      setLetti(letti + 1);
    }
  }

  return (
    <div>
      <p className="mb-4 text-center text-slate-400">Indizi letti: {letti}</p>
      <section className="grid grid-cols-1 gap-6 md:grid-cols-3">
        {luoghi.map((luogo) => (
          <CardLuogo
            key={luogo.id}
            nome={luogo.nome}
            zona={luogo.zona}
            descrizione={luogo.descrizione}
            indizio={luogo.indizio}
            esplorato={luogo.esplorato}
            aperto={scelto === luogo.id}
            onCerca={() => apri(luogo.id)}
          />
        ))}
      </section>
    </div>
  );
}
