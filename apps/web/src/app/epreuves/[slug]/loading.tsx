export default function Loading() {
  return (
    <div className="mx-auto max-w-5xl px-4 pb-16 pt-4">
      <div className="h-4 w-24 animate-pulse rounded-full bg-white/5" />
      <div className="mt-6 h-4 w-64 animate-pulse rounded-full bg-white/5" />
      <div className="mt-4 h-12 w-80 max-w-full animate-pulse rounded-2xl bg-white/5" />
      <div className="mt-10 h-28 animate-pulse rounded-3xl bg-white/5" />
      <div className="mt-8 h-96 animate-pulse rounded-3xl bg-white/10" />
    </div>
  );
}
