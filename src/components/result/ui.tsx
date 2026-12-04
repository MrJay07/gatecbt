/** Small presentational pieces shared by the results and history pages. */

/** Chart colours: one blue (reference data-viz palette, checked against the white page) and a lighter step of it for meter tracks. */
export const DATA_BLUE = "#2a78d6";
export const TRACK_BLUE = "#cde2fb";

export function StatTile({ label, value, note }: { label: string; value: string; note?: string }) {
  return (
    <div className="min-w-[8.5rem] flex-1 rounded border border-gray-200 px-3 py-2">
      <div className="text-[12px] text-gray-600">{label}</div>
      <div className="text-xl font-semibold text-gray-900">{value}</div>
      {note ? <div className="text-[12px] text-gray-500">{note}</div> : null}
    </div>
  );
}

/** A horizontal meter for a share between 0 and 1 (negative values draw an empty track; the figure beside it carries the sign). */
export function Meter({ fraction, label }: { fraction: number | null; label: string }) {
  const f = fraction === null ? 0 : Math.max(0, Math.min(1, fraction));
  return (
    <div className="h-2 w-full min-w-16 rounded-full" style={{ background: TRACK_BLUE }} role="img" aria-label={label} title={label}>
      {f > 0 ? <div className="h-2 rounded-full" style={{ width: `${f * 100}%`, background: DATA_BLUE }} /> : null}
    </div>
  );
}

export function Badge({ tone, children }: { tone: "official" | "practice" | "warn"; children: React.ReactNode }) {
  const cls =
    tone === "official" ? "border-[#147eb3] text-[#0f5f88]" : tone === "practice" ? "border-gray-400 text-gray-700" : "border-[#b45309] text-[#92400e]";
  return <span className={`inline-block rounded border px-2 py-0.5 text-[12px] font-semibold ${cls}`}>{children}</span>;
}

/** Offer a text file to the user as a download (built in the browser; nothing is uploaded). */
export function downloadText(filename: string, text: string, type = "application/json") {
  const url = URL.createObjectURL(new Blob([text], { type }));
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
