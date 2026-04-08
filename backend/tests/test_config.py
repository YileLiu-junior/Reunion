from pathlib import Path

import app.core.config as config_module


def test_get_settings_loads_deepseek_values_from_dotenv(monkeypatch, tmp_path):
    root_dir = tmp_path / "repo"
    data_dir = root_dir / "data"
    data_dir.mkdir(parents=True)
    (data_dir / "projects.json").write_text('{"version":"1.0","projects":[]}', encoding="utf-8")
    (data_dir / "diary.jsonl").write_text("", encoding="utf-8")
    (root_dir / ".env").write_text(
        "\n".join(
            [
                "DEEPSEEK_API_KEY=test-deepseek-key",
                "DEEPSEEK_BASE_URL=https://api.deepseek.com",
            ]
        ),
        encoding="utf-8",
    )

    monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)
    monkeypatch.delenv("DEEPSEEK_BASE_URL", raising=False)
    monkeypatch.setattr(config_module, "resolve_root_dir", lambda: root_dir)
    config_module.get_settings.cache_clear()

    settings = config_module.get_settings()

    assert settings.deepseek_api_key == "test-deepseek-key"
    assert settings.deepseek_base_url == "https://api.deepseek.com"
    assert settings.data_dir == Path(data_dir).resolve()
