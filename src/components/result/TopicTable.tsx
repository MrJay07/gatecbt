import { type Analysis, accuracy, MIN_FOR_STRENGTH, scorePct, type Tally, type TopicRow } from "@/domain/analysis";
import { formatMarks, formatPct } from "@/domain/display";
import type { Syllabus } from "@/lib/bank";
import { Meter } from "./ui";

const th = "border-b border-gray-300 px-2 py-1 text-left font-semibold";
const td = "border-b border-gray-100 px-2 py-1 align-middle";
const num = `${td} text-right tabular-nums`;

/** Columns shared by the section, topic and year tables. */
export function TallyCells({ t }: { t: Tally }) {
  const acc = accuracy(t);
  const pct = scorePct(t);
  return (
    <>
      <td className={num}>{t.questions}</td>
      <td className={num}>{t.attempted}</td>
      <td className={num}>{t.correct}</td>
      <td className={num}>{t.wrong}</td>
      <td className={num}>
        {formatMarks(t.marks)} / {formatMarks(t.maxMarks)}
      </td>
      <td className={`${td} w-40`}>
        <div className="flex items-center gap-2">
          <Meter fraction={pct} label={`Score ${formatPct(pct)} of the marks available`} />
          <span className="w-10 shrink-0 text-right tabular-nums">{formatPct(pct)}</span>
        </div>
      </td>
      <td className={num}>{acc === null ? "—" : `${formatPct(acc)} (${t.correct}/${t.correct + t.wrong})`}</td>
    </>
  );
}

export function TallyHead({ first }: { first: string }) {
  return (
    <thead>
      <tr className="bg-gray-50">
        <th className={th}>{first}</th>
        <th className={`${th} text-right`}>Questions</th>
        <th className={`${th} text-right`}>Attempted</th>
        <th className={`${th} text-right`}>Correct</th>
        <th className={`${th} text-right`}>Wrong</th>
        <th className={`${th} text-right`}>Marks</th>
        <th className={th}>Score</th>
        <th className={`${th} text-right`}>Accuracy</th>
      </tr>
    </thead>
  );
}

function name(t: TopicRow) {
  return `${t.label} (${formatPct(scorePct(t))})`;
}

export function StrengthSummary({ a }: { a: Analysis }) {
  if (!a.strongest.length)
    return (
      <p className="text-gray-600">
        Strongest and weakest topics are named only when at least two topics have {MIN_FOR_STRENGTH} or more evaluated questions each; this test has too few per topic.
      </p>
    );
  return (
    <ul className="space-y-1">
      <li>
        <b>Strongest:</b> {a.strongest.map(name).join(", ")}
      </li>
      <li>
        <b>Weakest:</b> {a.weakest.map(name).join(", ")}
      </li>
    </ul>
  );
}

export function TopicTable({ a, syllabus }: { a: Analysis; syllabus: Syllabus | null }) {
  const sectionName = new Map(syllabus?.sections.map((s) => [s.id, `${s.id}. ${s.name}`]) ?? []);
  const groups: { title: string; rows: TopicRow[] }[] = [];
  for (const row of a.byTopic) {
    const title = row.kind === "area" ? (sectionName.get(row.sectionId ?? "") ?? `Section ${row.sectionId}`) : row.kind === "ga" ? "General Aptitude" : "Other";
    const g = groups.find((x) => x.title === title);
    if (g) g.rows.push(row);
    else groups.push({ title, rows: [row] });
  }
  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse text-[13px]">
        <TallyHead first="Topic" />
        <tbody>
          {groups.map((g) => (
            <GroupRows key={g.title} title={g.title} rows={g.rows} />
          ))}
        </tbody>
      </table>
    </div>
  );
}

function GroupRows({ title, rows }: { title: string; rows: TopicRow[] }) {
  const single = rows.length === 1 && rows[0].label === title;
  return (
    <>
      {single ? null : (
        <tr>
          <td colSpan={8} className="bg-gray-50 px-2 pb-1 pt-2 text-[12px] font-semibold text-gray-700">
            {title}
          </td>
        </tr>
      )}
      {rows.map((r) => (
        <tr key={r.key}>
          <td className={`${td} ${single ? "font-semibold" : "pl-5"}`}>
            {r.label}
            {(r.kind === "area" || r.kind === "ga") && !r.rankable ? <span className="ml-1 text-[12px] text-gray-500">(too few questions to rank)</span> : null}
          </td>
          <TallyCells t={r} />
        </tr>
      ))}
    </>
  );
}
