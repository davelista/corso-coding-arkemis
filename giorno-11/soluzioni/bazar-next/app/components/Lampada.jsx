"use client";
import { useState } from "react";

function Lampada() {
  const [desideri, setDesideri] = useState(3);
  return (
    <button
      onClick={() => setDesideri(desideri - 1)}
      disabled={desideri === 0}
      className="rounded bg-indigo-950 px-4 py-2 text-white disabled:opacity-40"
    >
      Esprimi un desiderio ({desideri})
    </button>
  );
}

export default Lampada;
