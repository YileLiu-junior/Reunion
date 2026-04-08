function buildEntriesUrl(filters = {}) {
  const search = new URLSearchParams();

  if (filters.date) {
    search.set("date", filters.date);
  }

  if (filters.project) {
    search.set("project", filters.project);
  }

  const query = search.toString();
  return query ? `/api/entries?${query}` : "/api/entries";
}

async function requestJson(url, options) {
  const response = await fetch(url, {
    headers: {
      "Content-Type": "application/json",
      ...(options?.headers || {})
    },
    ...options
  });

  const payload = await response.json().catch(() => ({}));

  if (!response.ok) {
    throw new Error(payload.detail || payload.message || "请求失败。");
  }

  return payload;
}

export function fetchEntries(filters) {
  return requestJson(buildEntriesUrl(filters));
}

export function createRecord(body) {
  return requestJson("/api/record", {
    method: "POST",
    body: JSON.stringify(body)
  });
}
