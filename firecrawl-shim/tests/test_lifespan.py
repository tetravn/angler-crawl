"""Khởi động/tắt phải chạy qua lifespan: starlette mới bỏ on_event, móc cũ bị bỏ qua mà không báo lỗi."""
from fastapi.testclient import TestClient

from app import main


def test_lifespan_goi_startup_va_shutdown(monkeypatch):
    calls = []

    async def startup():
        calls.append("startup")

    async def shutdown():
        calls.append("shutdown")

    monkeypatch.setattr(main, "_startup", startup)
    monkeypatch.setattr(main, "_shutdown", shutdown)
    with TestClient(main.app):
        assert calls == ["startup"]
    assert calls == ["startup", "shutdown"]
