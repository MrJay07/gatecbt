import type { Metadata } from "next";
import { Suspense } from "react";
import ExamApp from "@/components/cbt/ExamApp";

export const metadata: Metadata = { title: "Exam — GATE MN Practice CBT" };

export default function ExamPage() {
  return (
    <Suspense fallback={<main style={{ padding: 40, fontFamily: "Arial" }}>Loading the exam…</main>}>
      <ExamApp />
    </Suspense>
  );
}
