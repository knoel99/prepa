export function BoutonNavigation({
  href,
  children,
}: {
  href: string;
  children: React.ReactNode;
}) {
  return (
    <form action={href} method="get">
      <button className="btn btn-entete" type="submit">
        {children}
      </button>
    </form>
  );
}
