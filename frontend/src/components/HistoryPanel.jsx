import EntryCard from "./EntryCard";

export default function HistoryPanel({
  entries,
  availableProjects,
  filters,
  onFilterChange,
  isLoading,
  errorMessage
}) {
  return (
    <section className="panel-glow rounded-2xl border border-white/8 bg-[rgba(10,10,12,0.84)] p-5 sm:p-7">
      <div className="mb-6 flex flex-col gap-4">
        <div>
          <p className="text-xs uppercase tracking-[0.24em] text-[var(--foreground-muted)]">
            History
          </p>
          <h2 className="mt-2 text-2xl font-semibold text-[var(--foreground)] sm:text-3xl">
            回看过去几天，找到持续出现的项目和状态
          </h2>
        </div>

        <div className="grid gap-3 sm:grid-cols-2">
          <label className="block">
            <span className="mb-2 block text-sm font-medium text-[var(--foreground)]">日期筛选</span>
            <input
              type="date"
              value={filters.date}
              onChange={(event) => onFilterChange("date", event.target.value)}
              className="w-full rounded-lg border border-white/8 bg-[var(--background-elevated)] px-4 py-3 text-sm text-[var(--foreground)] outline-none transition duration-200 focus:border-[var(--accent)] focus:shadow-[0_0_0_1px_rgba(94,106,210,0.45),0_0_0_4px_rgba(94,106,210,0.12)]"
            />
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-[var(--foreground)]">项目筛选</span>
            <select
              value={filters.project}
              onChange={(event) => onFilterChange("project", event.target.value)}
              className="w-full rounded-lg border border-white/8 bg-[var(--background-elevated)] px-4 py-3 text-sm text-[var(--foreground)] outline-none transition duration-200 focus:border-[var(--accent)] focus:shadow-[0_0_0_1px_rgba(94,106,210,0.45),0_0_0_4px_rgba(94,106,210,0.12)]"
            >
              <option value="">全部项目</option>
              {availableProjects.map((project) => (
                <option key={project} value={project}>
                  {project}
                </option>
              ))}
            </select>
          </label>
        </div>
      </div>

      {isLoading ? (
        <div className="rounded-2xl border border-dashed border-white/10 bg-white/[0.03] px-4 py-8 text-sm text-[var(--foreground-subtle)]">
          正在读取历史记录...
        </div>
      ) : null}

      {!isLoading && errorMessage ? (
        <div className="rounded-2xl border border-rose-400/20 bg-rose-400/8 px-4 py-8 text-sm text-rose-200">
          {errorMessage}
        </div>
      ) : null}

      {!isLoading && !errorMessage && !entries.length ? (
        <div className="rounded-2xl border border-dashed border-white/10 bg-white/[0.03] px-4 py-8 text-sm text-[var(--foreground-subtle)]">
          还没有历史记录。先写下今天，再回来回看。
        </div>
      ) : null}

      {!isLoading && !errorMessage && entries.length ? (
        <div className="space-y-4">
          {entries.map((entry) => (
            <EntryCard key={`${entry.timestamp}-${entry.summary}`} entry={entry} />
          ))}
        </div>
      ) : null}
    </section>
  );
}
