"use client";

import { useEffect, useState } from "react";
import CardOspite from "./CardOspite.jsx";

const API = "http://localhost:8000";

export default function Tavola() {
  const [ospiti, setOspiti] = useState([]);
  const [caricamento, setCaricamento] = useState(true);
  const [errore, setErrore] = useState(null);

  async function carica() {
    try {
      const risposta = await fetch(`${API}/ospiti`);
      if (risposta.ok) {
        const dati = await risposta.json();
        setOspiti(dati);
      } else {
        setErrore(`A mani vuote: errore ${risposta.status}`);
      }
    } catch {
      setErrore("Il Bianconiglio si è perso: l'API è accesa?");
    }
    setCaricamento(false);
  }

  async function invita(id) {
    const risposta = await fetch(`${API}/ospiti/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ invitato: true }),
    });
    const ospite = await risposta.json();
    alert(ospite.frase);
    carica();
  }

  useEffect(() => {
    carica();
  }, []);

  if (caricamento) {
    return <p className="mt-8 text-center">È tardi, è tardi!…</p>;
  }
  if (errore) {
    return <p className="mt-8 text-center text-red-700">{errore}</p>;
  }

  const aTavola = ospiti.filter((ospite) => ospite.invitato).length;

  return (
    <section className="mt-8">
      <p className="text-center font-bold">
        A tavola: {aTavola} su {ospiti.length}
      </p>
      <div className="mt-6 grid grid-cols-1 gap-6 md:grid-cols-3">
        {ospiti.map((ospite) => (
          <CardOspite
            key={ospite.id}
            nome={ospite.nome}
            specie={ospite.specie}
            dove={ospite.dove}
            invitato={ospite.invitato}
            onInvita={() => invita(ospite.id)}
          />
        ))}
      </div>
      {aTavola === ospiti.length && (
        <p className="mt-8 rounded-xl bg-pink-200 p-6 text-center">
          La tavola è apparecchiata: buon non-compleanno!
        </p>
      )}
    </section>
  );
}
