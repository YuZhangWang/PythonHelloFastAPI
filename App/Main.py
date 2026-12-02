# @author: YuZhangWang
# @date: 2026-11-10 05:10:59
# @link: https://yuzhang.wang/

from fastapi import FastAPI

app = FastAPI(
    title="Hello FastAPI",
    version="0.1.0",
)


@app.get("/", tags=["system"])
async def ReadRoot() -> dict[str, str]:
    return {"message": "Hello FastAPI"}


@app.get("/health", tags=["system"])
async def HealthCheck() -> dict[str, str]:
    return {"status": "ok"}
