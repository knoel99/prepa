export default function Loading() {
  return (
    <div className="mx-auto max-w-5xl px-4 py-10">
      <div className="h-4 w-24 animate-pulse rounded bg-panel" />
      <div className="mt-4 h-10 w-64 animate-pulse rounded bg-panel" />
      <div className="mt-10 h-96 animate-pulse rounded-lg bg-panel" />
    </div>
  );
}
