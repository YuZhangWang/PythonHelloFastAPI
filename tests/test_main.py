# @author: YuZhangWang
# @date: 2026-11-10 05:10:59
# @link: https://yuzhang.wang/

from fastapi.testclient import TestClient

from App.Main import app

Client = TestClient(app)


def test_read_root() -> None:
    Response = Client.get("/")

    assert Response.status_code == 200
    assert Response.json() == {"message": "Hello FastAPI"}


def test_health_check() -> None:
    Response = Client.get("/health")

    assert Response.status_code == 200
    assert Response.json() == {"status": "ok"}
