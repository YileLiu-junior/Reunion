import json

from openai import OpenAI

from app.core.config import Settings


DEEPSEEK_MODEL = "deepseek-chat"

SYSTEM_PROMPT = """
你是一个日记解析助手。你会根据用户提供的日记原文和已有的规则解析结果，返回更完整但简洁的 JSON。

只返回一个 JSON 对象，不要输出 Markdown，不要解释。
JSON 必须包含以下字段：
- projects: string[]
- events: {project: string, detail: string}[]
- summary: string

要求：
- projects 使用简洁的中文项目名
- events 最多返回 3 条
- summary 控制在 50 字以内
- 如果规则结果已经合理，可以沿用或少量补充
""".strip()


def get_deepseek_client(settings: Settings | None) -> OpenAI | None:
    if not settings or not settings.deepseek_api_key:
        return None

    return OpenAI(
        api_key=settings.deepseek_api_key,
        base_url=settings.deepseek_base_url or "https://api.deepseek.com",
    )


def _strip_code_fence(content: str) -> str:
    cleaned = content.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if len(lines) >= 3:
            cleaned = "\n".join(lines[1:-1]).strip()
    return cleaned


def request_llm_enrichment(client: OpenAI, raw_text: str, parsed: dict) -> dict:
    response = client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "raw_text": raw_text,
                        "rule_parse": parsed,
                    },
                    ensure_ascii=False,
                ),
            },
        ],
    )

    content = response.choices[0].message.content or ""
    if not content.strip():
        raise RuntimeError("DeepSeek 返回了空内容。")

    return json.loads(_strip_code_fence(content))
