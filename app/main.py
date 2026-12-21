"""FastAPI entry point for one MiniKV node."""
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from app.config import NODE_ID, DATABASE_PATH, PEERS, WRITE_QUORUM
from app.models import ValueRequest, ReplicationRequest
from app.storage import Storage
from app.replication import replicate

storage: Storage


@asynccontextmanager
async def lifespan(app: FastAPI):
    global storage
    total_nodes = 1 + len(PEERS)
    if not 1 <= WRITE_QUORUM <= total_nodes:
        raise ValueError(f"WRITE_QUORUM must be between 1 and {total_nodes}")
    storage = Storage(DATABASE_PATH)
    yield


app = FastAPI(title="MiniKV", version="1.1.0", lifespan=lifespan)


def validate_key(key: str) -> None:
    if not key or len(key) > 256:
        raise HTTPException(status_code=400, detail="Key must be 1-256 characters")


@app.get("/health")
async def health() -> dict:
    try:
        storage.count()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Storage unavailable") from exc
    return {"status": "healthy", "node_id": NODE_ID}


@app.get("/cluster")
async def cluster() -> dict:
    return {"node_id": NODE_ID, "write_quorum": WRITE_QUORUM,
            "total_nodes": 1 + len(PEERS), "peers": PEERS,
            "stored_keys": storage.count()}


@app.put("/kv/{key}")
async def put_value(key: str, body: ValueRequest) -> dict:
    validate_key(key)
    version = storage.put(key, body.value)
    acknowledgements, replicated_to = await replicate(key, body.value, version, NODE_ID)
    if acknowledgements < WRITE_QUORUM:
        raise HTTPException(status_code=503, detail={
            "message": "Write quorum not reached", "required": WRITE_QUORUM,
            "acknowledgements": acknowledgements, "replicated_to": replicated_to,
            "warning": "The local write remains stored even though quorum failed."
        })
    return {"key": key, "value": body.value, "version": version,
            "node_id": NODE_ID, "acknowledgements": acknowledgements,
            "replicated_to": replicated_to}


@app.get("/kv/{key}")
async def get_value(key: str) -> dict:
    validate_key(key)
    record = storage.get(key)
    if record is None:
        raise HTTPException(status_code=404, detail="Key not found")
    return {**record, "node_id": NODE_ID}


@app.put("/internal/replicate/{key}")
async def receive_replication(key: str, body: ReplicationRequest) -> dict:
    validate_key(key)
    try:
        stored_version = storage.put(key, body.value, body.version)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    if stored_version != body.version:
        raise HTTPException(status_code=409, detail="Stale replica write rejected")
    return {"status": "replicated", "key": key, "version": stored_version}
