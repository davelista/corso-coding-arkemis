"use client";

import { useState } from "react";

export default function PolvereDiFata() {
  const [pizzichi, setPizzichi] = useState(0);

  return (
    <section className="my-8 rounded-xl bg-slate-800 p-6 text-center">
      <p className="text-lg">Polvere di fata: {pizzichi} pizzichi</p>
      <button
        type="button"
        onClick={() => setPizzichi(pizzichi + 1)}
        className="mt-4 rounded-lg bg-amber-300 px-4 py-2 text-slate-900"
      >
        Un pizzico in più
      </button>
      <button
        type="button"
        onClick={() => setPizzichi(0)}
        className="ml-4 mt-4 rounded-lg border border-slate-500 px-4 py-2"
      >
        Ricomincia
      </button>
      {pizzichi >= 3 && <p className="mt-4 text-2xl font-bold">Si vola!</p>}
    </section>
  );
}
