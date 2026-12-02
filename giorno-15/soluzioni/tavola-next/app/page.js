import { Tavola } from "./components";

export default function Home() {
  return (
    <main className="min-h-screen bg-sky-50 p-8 text-slate-900">
      <div className="mx-auto max-w-5xl">
        <header className="text-center">
          <h1 className="text-4xl font-bold">Il tè dei matti</h1>
          <p className="mt-2">
            Alice aiuta il Cappellaio a invitare gli ospiti
          </p>
        </header>
        <Tavola />
      </div>
    </main>
  );
}
