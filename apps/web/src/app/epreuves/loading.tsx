export default function Loading() {
  return (
    <div className="mx-auto max-w-5xl px-4 py-12">
      <div className="h-4 w-20 animate-pulse rounded bg-panel" />
      <div className="mt-4 h-10 w-72 animate-pulse rounded bg-panel" />
      <div className="mt-10 grid gap-3 sm:grid-cols-2">
        {[1, 2, 3, 4].map((i) => (
          <div key={i} className="h-20 animate-pulse rounded-lg bg-panel" />
        ))}
      </div>
    </div>
  );
}
