import Link from "next/link";

export function SiteHeader() {
  return (
    <header className="border-b border-slate-200 bg-white">
      <nav className="mx-auto flex max-w-5xl items-center justify-between px-4 py-3">
        <Link href="/" className="text-xl font-bold text-emerald-700">
          Hallu
        </Link>
        <div className="flex gap-4 text-sm font-medium">
          <Link href="/ingresar" className="text-slate-700 hover:text-emerald-700">
            Ingresar
          </Link>
          <Link href="/registro" className="text-emerald-700 hover:text-emerald-800">
            Crear cuenta
          </Link>
        </div>
      </nav>
    </header>
  );
}
