import type { Metadata } from "next";
import { Suspense } from "react";
import ResultDashboard from "@/components/result/ResultDashboard";

export const metadata: Metadata = { title: "Result — GATE MN Practice CBT" };

export default function ResultPage() {
  return (
    <Suspense fallback={<main className="p-10">Loading result…</main>}>
      <ResultDashboard />
    </Suspense>
  );
}
