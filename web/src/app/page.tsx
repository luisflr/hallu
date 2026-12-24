import Link from "next/link";

const categories = ["Abogados", "Contadores", "Vidrierías", "Catering"];

export default function HomePage() {
  return (
    <main className="mx-auto flex w-full max-w-5xl flex-1 flex-col gap-10 px-4 py-12">
      <section className="flex flex-col gap-4">
        <h1 className="text-3xl font-bold sm:text-4xl">Encuentra a quién contratar en Arequipa</h1>
        <p className="max-w-2xl text-lg text-slate-600">
          Empresas y profesionales con RUC verificado, con reseñas solo de clientes que de verdad los
          contrataron.
        </p>
      </section>
      <section aria-labelledby="categorias" className="flex flex-col gap-3">
        <h2 id="categorias" className="text-lg font-semibold">
          Categorías
        </h2>
        <ul className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          {categories.map((category) => (
            <li
              key={category}
              className="rounded-xl border border-slate-200 bg-white px-4 py-5 text-center font-medium"
            >
              {category}
            </li>
          ))}
        </ul>
        <p className="text-sm text-slate-500">La búsqueda llega con el spec 003.</p>
      </section>
      <p>
        ¿Tienes un negocio?{" "}
        <Link href="/registro" className="font-semibold text-emerald-700 underline">
          Crea tu cuenta
        </Link>
      </p>
    </main>
  );
}
