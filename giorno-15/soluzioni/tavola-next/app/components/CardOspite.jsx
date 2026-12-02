export default function CardOspite({ nome, specie, dove, invitato, onInvita }) {
  const colore = invitato
    ? "bg-sky-100 text-sky-800"
    : "bg-slate-200 text-slate-600";

  return (
    <article className="rounded-xl bg-white p-6 shadow">
      <p className="text-xs uppercase text-pink-700">{specie}</p>
      <h2 className="mt-2 text-xl font-bold">{nome}</h2>
      <p className="mt-1 text-slate-600">{dove}</p>
      <p className={`mt-4 inline-block rounded-full px-3 py-1 ${colore}`}>
        {invitato ? "A tavola" : "Non invitato"}
      </p>
      {!invitato && (
        <button
          type="button"
          onClick={onInvita}
          className="mt-4 block rounded-lg bg-pink-400 px-4 py-2"
        >
          Invita
        </button>
      )}
    </article>
  );
}
