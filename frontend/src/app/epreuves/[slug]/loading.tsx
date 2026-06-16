export default function Loading() {
  return (
    <div className="mx-auto max-w-3xl px-4 py-10">
      <div className="h-6 w-32 animate-pulse rounded bg-stone-100" />
      <div className="mt-2 h-10 w-64 animate-pulse rounded bg-stone-100" />
      <div className="mt-10 h-96 animate-pulse rounded-xl bg-stone-100" />
    </div>
  );
}