# Distributed Systems

Learning notes and hands-on implementations for replication, consistency, consensus, partitioning, and failure handling.

## MiniKV — Replicated Key-Value Store

MiniKV is an educational prototype with three independent FastAPI nodes. Each node stores data in its own SQLite database and synchronously replicates writes to configured peers over HTTP.

**Not production-ready:** MiniKV does not implement consensus, leader election, automatic replica repair, authentication, TLS, or globally coordinated conflict resolution.

### Features

- Independent nodes with separate SQLite files.
- PUT and GET key/value API.
- Synchronous peer replication and configurable write quorum.
- Per-key integer versions.
- Idempotent replay of identical replica writes.
- Rejection of stale and same-version conflicting replica writes.
- Storage-backed health check.
- Docker Compose, pytest, and GitHub Actions CI.

### Run

Requires Docker Engine and Docker Compose.

```bash
docker compose up --build
```

| Node | URL |
|---|---|
| Node 1 | http://localhost:8001 |
| Node 2 | http://localhost:8002 |
| Node 3 | http://localhost:8003 |

```bash
curl http://localhost:8001/health
curl -X PUT http://localhost:8001/kv/greeting -H 'Content-Type: application/json' -d '{"value":"hello"}'
curl http://localhost:8002/kv/greeting
```

### Run tests without Docker

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

### API

- `GET /health` — verifies local SQLite storage.
- `GET /cluster` — node and quorum configuration.
- `PUT /kv/{key}` — stores and replicates a value.
- `GET /kv/{key}` — reads the contacted node's local replica.
- `PUT /internal/replicate/{key}` — receives peer replication.

A failed quorum returns HTTP 503 but does not roll back the local write.

### Known limitations

- Concurrent writes on different nodes can still conflict; versions are local counters, not globally unique timestamps.
- No read repair, anti-entropy, or automatic catch-up for offline nodes.
- No authentication on the internal replication endpoint. Keep the cluster on a trusted network.
- SQLite and synchronous storage calls keep the implementation intentionally simple.
