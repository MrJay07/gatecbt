import type { Metadata } from "next";
import { Suspense } from "react";
import History from "@/components/history/History";

export const metadata: Metadata = { title: "Your results — GATE MN Practice CBT" };

export default function HistoryPage() {
  return (
    <Suspense fallback={<main className="p-10">Loading your results…</main>}>
      <History />
    </Suspense>
  );
}
