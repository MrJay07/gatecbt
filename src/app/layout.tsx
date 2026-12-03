import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "GATE Mining Engineering (MN) — Practice CBT (unofficial)",
  description: "Practice computer-based tests built from the official GATE MN question papers 2007–2026.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className="h-full">
      <body className="min-h-full flex flex-col">{children}</body>
    </html>
  );
}
