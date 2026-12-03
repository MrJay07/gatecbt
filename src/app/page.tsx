export default function Home() {
  return (
    <main className="mx-auto max-w-2xl px-6 py-16">
      <h1 className="text-2xl font-bold">GATE Mining Engineering (MN) — Practice CBT</h1>
      <p className="mt-2 text-sm text-gray-600">Unofficial practice tool. Phase 1 (foundation) is in place; the exam screens arrive in Phase 2.</p>
      <ul className="mt-6 list-disc space-y-1 pl-5 text-sm">
        <li>Scoring, rules, timer, navigation state machine and calculator engine are implemented and unit-tested.</li>
        <li>Year-specific rule sets for 2007–2026 are stored with their source quotes in <code>data/rules/</code>.</li>
        <li>Run <code>npm run validate</code> to see which years are complete.</li>
      </ul>
    </main>
  );
}
