import json
from importlib import reload

from fastapi.testclient import TestClient

import app.core.config as config_module
import app.main as main_module


def build_client(monkeypatch, tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "projects.json").write_text(
        json.dumps(
            {
                "version": "1.0",
                "projects": [
                    {
                        "id": "research",
                        "name": "论文研究",
                        "keywords": ["论文", "实验", "baseline"],
                        "color": "#4F46E5",
                    },
                    {
                        "id": "fitness",
                        "name": "锻炼健身",
                        "keywords": ["锻炼", "健身"],
                        "color": "#10B981",
                    },
                ],
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (data_dir / "diary.jsonl").write_text("", encoding="utf-8")

    monkeypatch.setenv("REUNION_DATA_DIR", str(data_dir))
    config_module.get_settings.cache_clear()
    reload(main_module)
    return TestClient(main_module.app), data_dir


def test_post_record_appends_entry_with_sections_and_tags(monkeypatch, tmp_path):
    client, data_dir = build_client(monkeypatch, tmp_path)
    entry_date = "2026-04-03"

    response = client.post(
        "/api/record",
        json={
            "entry_date": entry_date,
            "did_what": "今天完成了论文 baseline 实验",
            "went_well": "实验结果比预期稳定",
            "went_poorly": "下午有点分心",
            "tomorrow_plan": "继续补实验并锻炼半小时",
        },
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["entry"]["date"] == entry_date
    assert payload["entry"]["projects"] == ["论文研究", "锻炼健身"]
    assert payload["entry"]["sections"]["tomorrow_plan"] == "继续补实验并锻炼半小时"

    lines = (data_dir / "diary.jsonl").read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 1
    stored = json.loads(lines[0])
    assert stored["date"] == entry_date
    assert stored["projects"] == ["论文研究", "锻炼健身"]
    assert "做了什么" in stored["raw_text"]


def test_get_entries_supports_project_and_date_filters(monkeypatch, tmp_path):
    client, _data_dir = build_client(monkeypatch, tmp_path)

    first = client.post(
        "/api/record",
        json={
            "did_what": "今天写论文并做实验",
            "went_well": "推进很顺",
            "went_poorly": "午睡太久",
            "tomorrow_plan": "继续论文",
        },
    )
    assert first.status_code == 201

    second = client.post(
        "/api/record",
        json={
            "did_what": "今天去健身房锻炼",
            "went_well": "状态不错",
            "went_poorly": "拉伸不足",
            "tomorrow_plan": "继续锻炼",
        },
    )
    assert second.status_code == 201

    target_date = first.json()["entry"]["date"]

    project_response = client.get("/api/entries", params={"project": "锻炼健身"})
    assert project_response.status_code == 200
    project_items = project_response.json()["items"]
    assert len(project_items) == 1
    assert project_items[0]["projects"] == ["锻炼健身"]

    date_response = client.get("/api/entries", params={"date": target_date})
    assert date_response.status_code == 200
    date_items = date_response.json()["items"]
    assert len(date_items) == 2
    assert date_items[0]["timestamp"] >= date_items[1]["timestamp"]


def test_get_entries_returns_readable_error_for_invalid_diary_record(monkeypatch, tmp_path):
    client, data_dir = build_client(monkeypatch, tmp_path)
    (data_dir / "diary.jsonl").write_text('{"date": "2026-04-07"}\n', encoding="utf-8")

    response = client.get("/api/entries")

    assert response.status_code == 500
    assert response.json()["detail"] == "diary.jsonl 存在无效记录。"


def test_post_record_returns_readable_error_for_invalid_projects_config(monkeypatch, tmp_path):
    client, data_dir = build_client(monkeypatch, tmp_path)
    (data_dir / "projects.json").write_text(
        json.dumps(
            {
                "version": "1.0",
                "projects": [
                    {
                        "id": "research",
                        "keywords": ["paper"],
                        "color": "#4F46E5",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    response = client.post(
        "/api/record",
        json={
            "did_what": "paper work",
            "went_well": "",
            "went_poorly": "",
            "tomorrow_plan": "",
        },
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "projects.json 配置无效。"
