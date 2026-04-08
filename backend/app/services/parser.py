import json
from pathlib import Path

from app.core.config import Settings
from app.services.llm_client import get_deepseek_client, request_llm_enrichment


def build_summary(raw_text: str, limit: int = 120) -> str:
    flattened = " ".join(line.strip() for line in raw_text.splitlines() if line.strip())
    if not flattened:
        return ""
    return flattened if len(flattened) <= limit else f"{flattened[: limit - 1].rstrip()}..."


def merge_llm_result(parsed: dict, llm_result: dict) -> dict:
    merged_projects = [
        project
        for project in llm_result.get("projects", parsed["projects"])
        if isinstance(project, str) and project.strip()
    ]
    merged_events = [
        event
        for event in llm_result.get("events", parsed["events"])
        if isinstance(event, dict) and isinstance(event.get("project"), str) and isinstance(event.get("detail"), str)
    ]
    merged_summary = llm_result.get("summary", parsed["summary"])
    if not isinstance(merged_summary, str) or not merged_summary.strip():
        merged_summary = parsed["summary"]

    return {
        "projects": merged_projects or parsed["projects"],
        "events": merged_events if llm_result.get("events") is not None else parsed["events"],
        "summary": merged_summary.strip(),
    }


def enrich_with_llm(parsed: dict, raw_text: str, settings: Settings | None = None) -> dict:
    client = get_deepseek_client(settings)
    if not client:
        return parsed

    try:
        llm_result = request_llm_enrichment(client, raw_text, parsed)
    except Exception:
        return parsed

    return merge_llm_result(parsed, llm_result)


def load_projects_config(projects_path: Path) -> list[dict[str, list[str] | str]]:
    try:
        payload = json.loads(projects_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise RuntimeError("projects.json 不存在。") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("projects.json 格式无效。") from exc

    if not isinstance(payload, dict):
        raise RuntimeError("projects.json 配置无效。")

    projects = payload.get("projects")
    if not isinstance(projects, list):
        raise RuntimeError("projects.json 配置无效。")

    validated_projects: list[dict[str, list[str] | str]] = []
    for project in projects:
        if not isinstance(project, dict):
            raise RuntimeError("projects.json 配置无效。")

        name = project.get("name")
        keywords = project.get("keywords")
        if not isinstance(name, str) or not name.strip():
            raise RuntimeError("projects.json 配置无效。")
        if not isinstance(keywords, list) or any(
            not isinstance(keyword, str) or not keyword.strip() for keyword in keywords
        ):
            raise RuntimeError("projects.json 配置无效。")

        validated_projects.append(
            {
                "name": name.strip(),
                "keywords": [keyword.strip() for keyword in keywords],
            }
        )

    return validated_projects


def parse_entry(raw_text: str, projects_path: Path, settings: Settings | None = None) -> dict:
    projects_config = load_projects_config(projects_path)
    lowered_text = raw_text.lower()
    projects: list[str] = []
    events: list[dict[str, str]] = []

    for project in projects_config:
        matched_keywords: list[str] = []
        for keyword in project["keywords"]:
            if keyword.lower() in lowered_text:
                matched_keywords.append(keyword)

        if matched_keywords:
            projects.append(project["name"])
            events.append(
                {
                    "project": project["name"],
                    "detail": f"检测到关键词：{', '.join(matched_keywords)}",
                }
            )

    parsed = {
        "projects": projects,
        "events": events,
        "summary": build_summary(raw_text),
    }
    return enrich_with_llm(parsed, raw_text, settings)
