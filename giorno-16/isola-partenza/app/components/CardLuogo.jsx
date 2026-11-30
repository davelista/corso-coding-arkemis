"use client";

import { useState } from "react";
import Bottone from "./Bottone.jsx";

export default function CardLuogo({
  nome, descrizione, zona = "Isola che non c'è", indizio, esplorato = false,
}) {
  const [aperto, setAperto] = useState(false);

  let scritta = "Cerca qui";
  if (aperto) scritta = "Chiudi";
  if (esplorato) scritta = "Già esplorato";

  return (
    <article className="rounded-xl border border-slate-700 bg-slate-800 p-6">
      <p className="text-xs uppercase tracking-widest text-amber-300">{zona}</p>
      <h2 className="mt-2 text-xl font-bold">{nome}</h2>
      <p className="mt-1 text-slate-300">{descrizione}</p>
      {aperto && <p className="mt-4 italic text-amber-200">{indizio}</p>}
      <Bottone
        onClick={() => setAperto(!aperto)}
        disabled={esplorato}
        variante={esplorato ? "secondario" : "primario"}
      >
        {scritta}
      </Bottone>
    </article>
  );
}
