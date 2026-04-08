import { useState } from "react";

function Section({ title, content }) {
  if (!content) {
    return null;
  }

  return (
    <div>
      <p className="text-xs uppercase tracking-[0.2em] text-[var(--foreground-muted)]">{title}</p>
      <p className="mt-2 whitespace-pre-wrap text-sm leading-6 text-[var(--foreground-subtle)]">
        {content}
      </p>
    </div>
  );
}

export default function EntryCard({ entry }) {
  const [expanded, setExpanded] = useState(false);

  return (
    <article className="rounded-2xl border border-white/6 bg-white/[0.04] p-4 shadow-[0_0_0_1px_rgba(255,255,255,0.06),0_8px_30px_rgba(0,0,0,0.35),0_0_40px_rgba(0,0,0,0.18)] transition duration-200 hover:-translate-y-0.5 hover:border-white/10 hover:shadow-[0_0_0_1px_rgba(255,255,255,0.10),0_12px_40px_rgba(0,0,0,0.45),0_0_60px_rgba(94,106,210,0.08)]">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="text-xs uppercase tracking-[0.22em] text-[var(--foreground-muted)]">
            {entry.date}
          </p>
          <h3 className="mt-2 text-lg font-medium text-[var(--foreground)]">{entry.summary}</h3>
        </div>
        <button
          type="button"
          className="rounded-full border border-white/8 bg-white/5 px-3 py-1 text-xs text-[var(--foreground-subtle)] transition hover:bg-white/8"
          onClick={() => setExpanded((value) => !value)}
        >
          {expanded ? "收起" : "展开"}
        </button>
      </div>

      <div className="mt-4 flex flex-wrap gap-2">
        {entry.projects.length ? (
          entry.projects.map((project) => (
            <span
              key={`${entry.timestamp}-${project}`}
              className="rounded-full border border-white/8 bg-white/6 px-3 py-1 text-xs text-[var(--foreground-subtle)]"
            >
              {project}
            </span>
          ))
        ) : (
          <span className="rounded-full border border-white/8 bg-white/4 px-3 py-1 text-xs text-[var(--foreground-muted)]">
            未匹配项目
          </span>
        )}
      </div>

      <div className="mt-4 text-sm leading-6 text-[var(--foreground-subtle)]">
        {expanded ? (
          <div className="space-y-4">
            <Section title="做了什么" content={entry.sections.did_what} />
            <Section title="满意的地方" content={entry.sections.went_well} />
            <Section title="不满意的地方" content={entry.sections.went_poorly} />
            <Section title="明天的计划" content={entry.sections.tomorrow_plan} />
          </div>
        ) : (
          <p className="line-clamp-3 whitespace-pre-wrap">{entry.raw_text}</p>
        )}
      </div>
    </article>
  );
}
