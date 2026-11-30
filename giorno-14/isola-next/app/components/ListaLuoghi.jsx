"use client";

import { useState } from "react";
import { CardLuogo } from "./index";
import { luoghi } from "../dati";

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
    <>
      <p className="text-2xl text-slate-400 mb-4 text-center">
        Indizi letti: {letti}
      </p>
      <div className="grid grid-cols-1 gap-6 md:grid-cols-3 gap-4 border-solid-700 mb-5 ">
        {luoghi.map((luogo) => (
          <CardLuogo
            key={luogo.id}
            descrizione={luogo.descrizione}
            nome={luogo.nome}
            zona={luogo.zona}
            indizio={luogo.indizio}
            esplorato={luogo.esplorato}
            aperto={scelto === luogo.id}
            onClick={() => apri(luogo.id)}
          />
        ))}
      </div>
    </>
  );
}
