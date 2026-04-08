import { useEffect, useState } from "react";

import HistoryPanel from "./components/HistoryPanel";
import RecordForm from "./components/RecordForm";
import { createRecord, fetchEntries } from "./lib/api";

function getTodayLocalDateString() {
  const now = new Date();
  const localTime = new Date(now.getTime() - now.getTimezoneOffset() * 60000);
  return localTime.toISOString().slice(0, 10);
}

function createInitialForm() {
  return {
    entry_date: getTodayLocalDateString(),
    did_what: "",
    went_well: "",
    went_poorly: "",
    tomorrow_plan: ""
  };
}

export default function App() {
  const [formValues, setFormValues] = useState(createInitialForm);
  const [entries, setEntries] = useState([]);
  const [availableProjects, setAvailableProjects] = useState([]);
  const [filters, setFilters] = useState({ date: "", project: "" });
  const [isHistoryLoading, setIsHistoryLoading] = useState(true);
  const [historyError, setHistoryError] = useState("");
  const [isSaving, setIsSaving] = useState(false);
  const [saveMessage, setSaveMessage] = useState("");
  const [saveError, setSaveError] = useState("");

  useEffect(() => {
    let cancelled = false;

    async function loadEntries() {
      setIsHistoryLoading(true);
      setHistoryError("");

      try {
        const payload = await fetchEntries(filters);
        if (cancelled) {
          return;
        }
        setEntries(payload.items || []);
        setAvailableProjects(payload.available_projects || []);
      } catch (error) {
        if (!cancelled) {
          setHistoryError(error.message || "读取历史记录失败。");
        }
      } finally {
        if (!cancelled) {
          setIsHistoryLoading(false);
        }
      }
    }

    loadEntries();
    return () => {
      cancelled = true;
    };
  }, [filters]);

  function updateField(field, value) {
    setFormValues((current) => ({ ...current, [field]: value }));
  }

  function updateFilter(field, value) {
    setFilters((current) => ({ ...current, [field]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setIsSaving(true);
    setSaveMessage("");
    setSaveError("");

    try {
      await createRecord(formValues);
      setSaveMessage("记录已保存。");
      setFormValues(createInitialForm());

      const payload = await fetchEntries(filters);
      setEntries(payload.items || []);
      setAvailableProjects(payload.available_projects || []);
    } catch (error) {
      setSaveError(error.message || "保存失败。");
    } finally {
      setIsSaving(false);
    }
  }

  return (
    <div className="min-h-screen bg-[var(--background-base)] text-[var(--foreground)]">
      <div className="pointer-events-none fixed inset-0 overflow-hidden">
        <div className="absolute inset-x-0 top-0 h-72 bg-[radial-gradient(circle_at_top,rgba(94,106,210,0.24),transparent_58%)]" />
        <div className="absolute left-1/2 top-32 h-80 w-80 -translate-x-1/2 rounded-full bg-[rgba(255,255,255,0.04)] blur-3xl" />
      </div>

      <main className="relative mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8 lg:py-12">
        <header className="mb-8 max-w-3xl">
          <p className="text-xs uppercase tracking-[0.28em] text-[var(--foreground-muted)]">
            Reunion MVP
          </p>
          <h1 className="mt-3 text-4xl font-semibold tracking-tight text-[var(--foreground)] sm:text-5xl lg:text-6xl">
            安静地回顾一天，把零散经历整理成可回看的线索。
          </h1>
          <p className="mt-4 max-w-2xl text-sm leading-7 text-[var(--foreground-subtle)] sm:text-base">
            记录做过的事、好的部分、偏差和明天的计划。项目标签会自动解析，历史会按时间和项目沉淀下来。
          </p>
        </header>

        <div className="grid gap-6 xl:grid-cols-[1.02fr_0.98fr]">
          <RecordForm
            values={formValues}
            onChange={updateField}
            onSubmit={handleSubmit}
            isSaving={isSaving}
            successMessage={saveMessage}
            errorMessage={saveError}
          />
          <HistoryPanel
            entries={entries}
            availableProjects={availableProjects}
            filters={filters}
            onFilterChange={updateFilter}
            isLoading={isHistoryLoading}
            errorMessage={historyError}
          />
        </div>
      </main>
    </div>
  );
}
