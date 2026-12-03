import type { Metadata } from "next";
import { Suspense } from "react";
import ResultBasic from "@/components/result/ResultBasic";

export const metadata: Metadata = { title: "Result — GATE MN Practice CBT" };

export default function ResultPage() {
  return (
    <Suspense fallback={<main className="p-10">Loading result…</main>}>
      <ResultBasic />
    </Suspense>
  );
}
