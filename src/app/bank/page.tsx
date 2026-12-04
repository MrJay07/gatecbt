import type { Metadata } from "next";
import { Suspense } from "react";
import BankBrowser from "@/components/bank/BankBrowser";

export const metadata: Metadata = { title: "Question bank — GATE MN Practice CBT" };

export default function BankPage() {
  return (
    <Suspense fallback={<main className="p-10">Loading the question bank…</main>}>
      <BankBrowser />
    </Suspense>
  );
}
