from pathlib import Path

from app.core.config import Settings
from app.services.parser import parse_entry


def test_parse_entry_matches_projects_and_builds_summary(tmp_path):
    projects_path = tmp_path / "projects.json"
    projects_path.write_text(
        """
        {
          "version": "1.0",
          "projects": [
            {"id": "research", "name": "论文研究", "keywords": ["论文", "baseline"], "color": "#4F46E5"},
            {"id": "fitness", "name": "锻炼健身", "keywords": ["锻炼", "健身"], "color": "#10B981"}
          ]
        }
        """.strip(),
        encoding="utf-8",
    )

    text = "今天推进了论文 baseline，晚上去健身，整体挺扎实。"

    parsed = parse_entry(text, projects_path)

    assert parsed["projects"] == ["论文研究", "锻炼健身"]
    assert parsed["events"] == [
        {"project": "论文研究", "detail": "检测到关键词：论文, baseline"},
        {"project": "锻炼健身", "detail": "检测到关键词：健身"},
    ]
    assert "今天推进了论文 baseline" in parsed["summary"]


def test_parse_entry_returns_empty_tags_when_no_keywords_match(tmp_path):
    projects_path = tmp_path / "projects.json"
    projects_path.write_text(
        """
        {
          "version": "1.0",
          "projects": [
            {"id": "career", "name": "求职发展", "keywords": ["简历", "面试"], "color": "#EF4444"}
          ]
        }
        """.strip(),
        encoding="utf-8",
    )

    parsed = parse_entry("今天散步和休息，没做项目。", projects_path)

    assert parsed["projects"] == []
    assert parsed["events"] == []
    assert parsed["summary"] == "今天散步和休息，没做项目。"


def test_parse_entry_uses_deepseek_enrichment_when_key_present(tmp_path, monkeypatch):
    projects_path = tmp_path / "projects.json"
    projects_path.write_text(
        """
        {
          "version": "1.0",
          "projects": [
            {"id": "research", "name": "论文研究", "keywords": ["论文"], "color": "#4F46E5"}
          ]
        }
        """.strip(),
        encoding="utf-8",
    )
    settings = Settings(
        data_dir=tmp_path,
        diary_path=tmp_path / "diary.jsonl",
        projects_path=projects_path,
        deepseek_api_key="test-key",
        deepseek_base_url="https://api.deepseek.com",
    )

    monkeypatch.setattr("app.services.parser.get_deepseek_client", lambda _settings: object())
    monkeypatch.setattr(
        "app.services.parser.request_llm_enrichment",
        lambda _client, _raw_text, _parsed: {
            "projects": ["论文研究", "锻炼健身"],
            "events": [{"project": "锻炼健身", "detail": "LLM 提取：晚间力量训练"}],
            "summary": "今天完成论文并进行力量训练。",
        },
    )

    parsed = parse_entry("今天写论文，晚上做力量训练。", projects_path, settings)

    assert parsed["projects"] == ["论文研究", "锻炼健身"]
    assert parsed["events"] == [{"project": "锻炼健身", "detail": "LLM 提取：晚间力量训练"}]
    assert parsed["summary"] == "今天完成论文并进行力量训练。"


def test_parse_entry_falls_back_to_rule_parser_when_deepseek_fails(tmp_path, monkeypatch):
    projects_path = tmp_path / "projects.json"
    projects_path.write_text(
        """
        {
          "version": "1.0",
          "projects": [
            {"id": "research", "name": "论文研究", "keywords": ["论文"], "color": "#4F46E5"}
          ]
        }
        """.strip(),
        encoding="utf-8",
    )
    settings = Settings(
        data_dir=tmp_path,
        diary_path=tmp_path / "diary.jsonl",
        projects_path=projects_path,
        deepseek_api_key="test-key",
        deepseek_base_url="https://api.deepseek.com",
    )

    monkeypatch.setattr("app.services.parser.get_deepseek_client", lambda _settings: object())

    def raise_error(_client, _raw_text, _parsed):
        raise RuntimeError("network timeout")

    monkeypatch.setattr("app.services.parser.request_llm_enrichment", raise_error)

    parsed = parse_entry("今天推进论文实验。", projects_path, settings)

    assert parsed["projects"] == ["论文研究"]
    assert parsed["events"] == [{"project": "论文研究", "detail": "检测到关键词：论文"}]
    assert "今天推进论文实验" in parsed["summary"]
