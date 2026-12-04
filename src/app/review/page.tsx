import type { Metadata } from "next";
import { Suspense } from "react";
import ReviewTool from "@/components/review/ReviewTool";

export const metadata: Metadata = { title: "Expert review — GATE MN Practice CBT" };

export default function ReviewPage() {
  return (
    <Suspense fallback={<main className="p-10">Loading the review tool…</main>}>
      <ReviewTool />
    </Suspense>
  );
}
