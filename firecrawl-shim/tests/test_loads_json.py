import pytest

from app import clients


def test_bare_json_object():
    assert clients.loads_json('{"a": 1, "b": "x"}') == {"a": 1, "b": "x"}


def test_bare_json_list():
    assert clients.loads_json('[1, 2, 3]') == [1, 2, 3]


def test_fenced_json():
    out = "```json\n{\"queries\": [\"a\", \"b\"]}\n```"
    assert clients.loads_json(out) == {"queries": ["a", "b"]}


def test_fenced_no_lang():
    out = "```\n{\"x\": true}\n```"
    assert clients.loads_json(out) == {"x": True}


def test_prose_preamble_then_object():
    out = 'Here is the JSON you asked for:\n{"results": [{"index": 0}]}'
    assert clients.loads_json(out) == {"results": [{"index": 0}]}


def test_reasoning_then_object():
    out = "Let me think... the answer is {\"answered\": true, \"confidence\": 0.8} done."
    assert clients.loads_json(out) == {"answered": True, "confidence": 0.8}


def test_garbage_raises():
    with pytest.raises(ValueError):
        clients.loads_json("not json at all, no braces here")


def test_empty_raises():
    with pytest.raises(ValueError):
        clients.loads_json("")


def test_think_block_stripped():
    out = '<think>maybe {"wrong": 1} ...</think>\n{"queries": ["a"]}'
    assert clients.loads_json(out) == {"queries": ["a"]}


def test_none_raises_valueerror():
    with pytest.raises(ValueError):
        clients.loads_json(None)


def test_llm_json_retries_once_on_bad_json(monkeypatch):
    """#40: output hỏng lần đầu → hỏi lại một lần thay vì rơi ngay về fallback."""
    import asyncio
    outs = iter(["Sure! here are the results: results=[...]", '{"results": []}'])
    seen = []

    async def fake_chat(messages, **kw):
        seen.append(messages)
        return next(outs)
    monkeypatch.setattr(clients, "llm_chat", fake_chat)
    assert asyncio.run(clients.llm_json("s", "u")) == {"results": []}
    assert len(seen) == 2 and seen[1][-1]["role"] == "user"


def test_llm_json_gives_up_after_retry(monkeypatch):
    import asyncio

    async def fake_chat(messages, **kw):
        return "still not json"
    monkeypatch.setattr(clients, "llm_chat", fake_chat)
    with pytest.raises(ValueError):
        asyncio.run(clients.llm_json("s", "u"))
