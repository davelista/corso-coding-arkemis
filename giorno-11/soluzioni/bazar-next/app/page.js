"use client";
import { useState } from "react";
import { tesoriIniziali } from "./dati.js";
import Insegna from "./components/Insegna.jsx";
import Lampada from "./components/Lampada.jsx";
import Tesoro from "./components/Tesoro.jsx";
import Piede from "./components/Piede.jsx";

function Home() {
  const [tesori, setTesori] = useState(tesoriIniziali);
  const [nascosti, setNascosti] = useState(false);
  const visibili = nascosti ? tesori.filter((t) => !t.maledetto) : tesori;

  return (
    <main className="min-h-screen bg-amber-100 p-8 text-indigo-950">
      <Insegna />
      <div className="mt-6 flex items-center gap-4">
        <Lampada />
        <button
          onClick={() => setNascosti(!nascosti)}
          className="rounded border-2 border-indigo-950 px-4 py-2"
        >
          {nascosti ? "Mostra tutti" : "Nascondi i maledetti"}
        </button>
        <p>{visibili.length} tesori in vetrina</p>
      </div>
      <section className="mt-6 flex flex-wrap gap-4">
        {visibili.map((t) => (
          <Tesoro key={t.id} nome={t.nome} valore={t.valore} maledetto={t.maledetto} />
        ))}
      </section>
      <Piede />
    </main>
  );
}

export default Home;
