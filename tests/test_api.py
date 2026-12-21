import importlib
from fastapi.testclient import TestClient

def make_client(tmp_path, monkeypatch):
    monkeypatch.setenv("NODE_ID", "test-node")
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "test.db"))
    monkeypatch.setenv("PEERS", "")
    monkeypatch.setenv("WRITE_QUORUM", "1")
    import app.config
    import app.main
    importlib.reload(app.config)
    importlib.reload(app.main)
    return TestClient(app.main.app)

def test_health_and_cluster(tmp_path, monkeypatch):
    with make_client(tmp_path, monkeypatch) as client:
        assert client.get("/health").json()["status"] == "healthy"
        assert client.get("/cluster").json()["total_nodes"] == 1

def test_put_get_and_missing_key(tmp_path, monkeypatch):
    with make_client(tmp_path, monkeypatch) as client:
        result = client.put("/kv/greeting", json={"value": "hello"})
        assert result.status_code == 200
        assert result.json()["version"] == 1
        assert client.get("/kv/greeting").json()["value"] == "hello"
        assert client.get("/kv/missing").status_code == 404

def test_update_increments_version(tmp_path, monkeypatch):
    with make_client(tmp_path, monkeypatch) as client:
        client.put("/kv/count", json={"value": "one"})
        result = client.put("/kv/count", json={"value": "two"})
        assert result.json()["version"] == 2
        assert client.get("/kv/count").json()["value"] == "two"

def test_empty_value_rejected(tmp_path, monkeypatch):
    with make_client(tmp_path, monkeypatch) as client:
        assert client.put("/kv/x", json={"value": ""}).status_code == 422
