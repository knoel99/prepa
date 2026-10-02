import Link from "next/link";

export function NavBar() {
  return (
    <header className="border-b border-neutral-200">
      <div className="mx-auto flex max-w-3xl items-baseline justify-between px-6 py-4">
        <Link href="/" className="text-lg tracking-tight">
          La Belle Copie
        </Link>
        <span className="text-sm text-neutral-500">Sous verre</span>
      </div>
    </header>
  );
}
