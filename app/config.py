"""Environment-based node configuration."""
import os

def env_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, str(default)))
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer") from exc

NODE_ID = os.getenv("NODE_ID", "node1")
DATABASE_PATH = os.getenv("DATABASE_PATH", f"data/{NODE_ID}.db")
PEERS = [p.strip().rstrip("/") for p in os.getenv("PEERS", "").split(",") if p.strip()]
WRITE_QUORUM = env_int("WRITE_QUORUM", 1)
REQUEST_TIMEOUT = float(os.getenv("REQUEST_TIMEOUT", "2.0"))
