import socket
from unittest.mock import MagicMock, patch
import httpx
from fastapi.testclient import TestClient
from app.main import app
from app.probes import probe_http, probe_tcp

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_probe_tcp_open_local_socket():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.bind(("127.0.0.1", 0))
        srv.listen(1)
        port = srv.getsockname()[1]
        result = probe_tcp("127.0.0.1", port, timeout=1.0)

    assert result["reachable"] is True
    assert result["protocol"] == "tcp"
    assert result["latency_ms"] >= 0
    assert result["error"] is None


def test_probe_http_success_mocked():
    mock_response = MagicMock(status_code=200)
    mock_client = MagicMock()
    mock_client.__enter__.return_value.get.return_value = mock_response

    with patch("app.probes.httpx.Client", return_value=mock_client):
        result = probe_http("https://example.org")

    assert result["reachable"] is True
    assert result["status_code"] == 200
    assert result["error"] is None


def test_probe_http_failure_mocked():
    mock_client = MagicMock()
    mock_client.__enter__.return_value.get.side_effect = httpx.ConnectError("refused")

    with patch("app.probes.httpx.Client", return_value=mock_client):
        result = probe_http("https://example.org")

    assert result["reachable"] is False
    assert result["status_code"] is None
    assert "refused" in result["error"]
