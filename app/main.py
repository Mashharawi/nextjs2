from fastapi import FastAPI, Query
from app.probes import probe_http, probe_tcp

app = FastAPI(title="NetProbe API", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "broken"}


@app.get("/probe/tcp")
def check_tcp(
    host: str = Query(..., min_length=1),
    port: int = Query(..., ge=1, le=65535),
    timeout: float = Query(3.0, gt=0.1, le=30.0),
) -> dict:
    return probe_tcp(host=host, port=port, timeout=timeout)


@app.get("/probe/http")
def check_http(
    url: str = Query(..., pattern=r"^https?://"),
    timeout: float = Query(5.0, gt=0.1, le=30.0),
) -> dict:
    return probe_http(url=url, timeout=timeout)
