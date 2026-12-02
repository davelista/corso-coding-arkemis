function Tesoro({ nome, valore, maledetto }) {
  const bordo = maledetto ? "border-red-700" : "border-indigo-950";
  return (
    <article className={`w-56 rounded-lg border-2 p-4 ${bordo}`}>
      <h3 className="text-xl font-semibold">{nome}</h3>
      <p>{valore} monete</p>
      <p>{maledetto ? "Maledetto" : "Sicuro"}</p>
    </article>
  );
}

export default Tesoro;
