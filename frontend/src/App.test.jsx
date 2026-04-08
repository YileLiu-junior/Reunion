import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, expect, test, vi } from "vitest";

import App from "./App";

function createEntry(overrides = {}) {
  return {
    date: "2026-04-06",
    timestamp: 1743897600,
    raw_text: "做了什么\n今天完成了论文实验",
    sections: {
      did_what: "今天完成了论文实验",
      went_well: "状态稳定",
      went_poorly: "午后分心",
      tomorrow_plan: "继续实验"
    },
    projects: ["论文研究"],
    events: [{ project: "论文研究", detail: "检测到关键词：论文, 实验" }],
    summary: "今天完成了论文实验",
    ...overrides
  };
}

afterEach(() => {
  cleanup();
  window.fetch.mockReset();
});

test("submits a reflection and refreshes history", async () => {
  window.fetch = vi
    .fn()
    .mockResolvedValueOnce(
      new Response(
        JSON.stringify({ items: [], available_projects: [], filters: { date: null, project: null } }),
        { status: 200, headers: { "Content-Type": "application/json" } }
      )
    )
    .mockResolvedValueOnce(
      new Response(
        JSON.stringify({
          message: "记录已保存。",
          entry: createEntry({ projects: ["论文研究", "锻炼健身"] })
        }),
        { status: 201, headers: { "Content-Type": "application/json" } }
      )
    )
    .mockResolvedValueOnce(
      new Response(
        JSON.stringify({
          items: [createEntry({ projects: ["论文研究", "锻炼健身"] })],
          available_projects: ["论文研究", "锻炼健身"],
          filters: { date: null, project: null }
        }),
        { status: 200, headers: { "Content-Type": "application/json" } }
      )
    );

  render(<App />);

  const user = userEvent.setup();
  await user.clear(screen.getByLabelText("记录日期"));
  await user.type(screen.getByLabelText("记录日期"), "2026-04-03");
  await user.type(screen.getByLabelText("做了什么"), "今天完成了论文实验并锻炼");
  await user.type(screen.getByLabelText("满意的地方"), "推进稳定");
  await user.type(screen.getByLabelText("不满意的地方"), "午后分心");
  await user.type(screen.getByLabelText("明天的计划"), "继续实验");
  await user.click(screen.getByRole("button", { name: "保存今日回顾" }));

  await screen.findByText("记录已保存。");
  await screen.findByText("今天完成了论文实验");
  expect(window.fetch).toHaveBeenNthCalledWith(
    2,
    "/api/record",
    expect.objectContaining({ method: "POST" })
  );
  expect(JSON.parse(window.fetch.mock.calls[1][1].body)).toMatchObject({
    entry_date: "2026-04-03"
  });
});

test("filters history by project and date", async () => {
  window.fetch = vi
    .fn()
    .mockResolvedValueOnce(
      new Response(
        JSON.stringify({
          items: [
            createEntry(),
            createEntry({
              timestamp: 1743811200,
              date: "2026-04-05",
              summary: "今天去健身房",
              projects: ["锻炼健身"],
              sections: {
                did_what: "今天去健身房",
                went_well: "状态不错",
                went_poorly: "拉伸不足",
                tomorrow_plan: "继续锻炼"
              }
            })
          ],
          available_projects: ["论文研究", "锻炼健身"],
          filters: { date: null, project: null }
        }),
        { status: 200, headers: { "Content-Type": "application/json" } }
      )
    )
    .mockResolvedValueOnce(
      new Response(
        JSON.stringify({
          items: [
            createEntry({
              timestamp: 1743811200,
              date: "2026-04-05",
              summary: "今天去健身房",
              projects: ["锻炼健身"]
            })
          ],
          available_projects: ["论文研究", "锻炼健身"],
          filters: { date: null, project: "锻炼健身" }
        }),
        { status: 200, headers: { "Content-Type": "application/json" } }
      )
    )
    .mockResolvedValueOnce(
      new Response(
        JSON.stringify({
          items: [
            createEntry({
              timestamp: 1743811200,
              date: "2026-04-05",
              summary: "今天去健身房",
              projects: ["锻炼健身"]
            })
          ],
          available_projects: ["论文研究", "锻炼健身"],
          filters: { date: "2026-04-05", project: "锻炼健身" }
        }),
        { status: 200, headers: { "Content-Type": "application/json" } }
      )
    );

  render(<App />);

  const user = userEvent.setup();
  await screen.findByText("今天完成了论文实验");

  await user.selectOptions(screen.getByLabelText("项目筛选"), "锻炼健身");
  await screen.findByText("今天去健身房");
  await waitFor(() => {
    expect(window.fetch.mock.calls[1][0]).toBe("/api/entries?project=%E9%94%BB%E7%82%BC%E5%81%A5%E8%BA%AB");
  });

  await user.type(screen.getByLabelText("日期筛选"), "2026-04-05");
  await waitFor(() => {
    expect(window.fetch.mock.calls[2][0]).toBe(
      "/api/entries?date=2026-04-05&project=%E9%94%BB%E7%82%BC%E5%81%A5%E8%BA%AB"
    );
  });
});
