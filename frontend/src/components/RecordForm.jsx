const fields = [
  { key: "did_what", label: "做了什么", placeholder: "记录今天具体做过的事、推进和经历。" },
  { key: "went_well", label: "满意的地方", placeholder: "写下值得保留的状态、判断和结果。" },
  { key: "went_poorly", label: "不满意的地方", placeholder: "把阻力、遗憾和偏差写清楚。" },
  { key: "tomorrow_plan", label: "明天的计划", placeholder: "只写最关键的下一步，保持轻量。" }
];

export default function RecordForm({
  values,
  onChange,
  onSubmit,
  isSaving,
  successMessage,
  errorMessage
}) {
  return (
    <section className="panel-glow rounded-2xl border border-white/8 bg-[rgba(10,10,12,0.88)] p-5 sm:p-7">
      <div className="mb-6 flex items-start justify-between gap-4">
        <div>
          <p className="text-xs uppercase tracking-[0.24em] text-[var(--foreground-muted)]">
            Daily Record
          </p>
          <h2 className="mt-2 text-2xl font-semibold text-[var(--foreground)] sm:text-3xl">
            写下今天，留给明天一个清晰的收束
          </h2>
        </div>
        <div className="hidden rounded-full border border-white/10 bg-white/5 px-3 py-1 text-xs text-[var(--foreground-subtle)] sm:block">
          单机本地保存
        </div>
      </div>

      <form className="space-y-4" onSubmit={onSubmit}>
        <label className="block">
          <span className="mb-2 block text-sm font-medium text-[var(--foreground)]">
            记录日期
          </span>
          <input
            type="date"
            className="w-full rounded-lg border border-white/8 bg-[var(--background-elevated)] px-4 py-3 text-sm text-[var(--foreground)] outline-none transition duration-200 focus:border-[var(--accent)] focus:shadow-[0_0_0_1px_rgba(94,106,210,0.45),0_0_0_4px_rgba(94,106,210,0.12)]"
            name="entry_date"
            value={values.entry_date}
            onChange={(event) => onChange("entry_date", event.target.value)}
          />
        </label>

        {fields.map((field) => (
          <label className="block" key={field.key}>
            <span className="mb-2 block text-sm font-medium text-[var(--foreground)]">
              {field.label}
            </span>
            <textarea
              className="min-h-28 w-full rounded-lg border border-white/8 bg-[var(--background-elevated)] px-4 py-3 text-sm text-[var(--foreground)] outline-none transition duration-200 placeholder:text-[var(--foreground-muted)] focus:border-[var(--accent)] focus:shadow-[0_0_0_1px_rgba(94,106,210,0.45),0_0_0_4px_rgba(94,106,210,0.12)]"
              name={field.key}
              value={values[field.key]}
              placeholder={field.placeholder}
              onChange={(event) => onChange(field.key, event.target.value)}
            />
          </label>
        ))}

        <div className="flex flex-col gap-3 border-t border-white/6 pt-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="min-h-6 text-sm">
            {successMessage ? (
              <p className="text-emerald-300">{successMessage}</p>
            ) : null}
            {errorMessage ? <p className="text-rose-300">{errorMessage}</p> : null}
          </div>
          <button
            type="submit"
            disabled={isSaving}
            className="inline-flex items-center justify-center rounded-lg bg-[var(--accent)] px-5 py-3 text-sm font-medium text-white transition duration-200 hover:bg-[var(--accent-bright)] active:scale-[0.99] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {isSaving ? "保存中..." : "保存今日回顾"}
          </button>
        </div>
      </form>
    </section>
  );
}
