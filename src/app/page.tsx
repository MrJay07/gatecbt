import { Suspense } from "react";
import Home from "@/components/home/Home";

export default function Page() {
  return (
    <Suspense fallback={<main className="mx-auto max-w-4xl px-5 py-8">Loading…</main>}>
      <Home />
    </Suspense>
  );
}
