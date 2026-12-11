"""#12/#35/#38: engine trả kết quả lạc đề phải nằm tắt trong cấu hình SearXNG."""
from pathlib import Path

import yaml

SETTINGS = Path(__file__).resolve().parents[2] / "searxng" / "core-config" / "settings.yml"


def test_bing_brave_tat():
    engines = {e["name"]: e for e in yaml.safe_load(SETTINGS.read_text())["engines"]}
    assert engines["bing"]["disabled"] is True
    assert engines["brave"]["disabled"] is True
