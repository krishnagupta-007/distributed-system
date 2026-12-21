"""HTTP replication to configured peers."""
import asyncio
import httpx
from app.config import PEERS, REQUEST_TIMEOUT

async def replicate(key: str, value: str, version: int, origin: str) -> tuple[int, list[str]]:
    async def send(peer: str) -> tuple[str, bool]:
        try:
            async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
                response = await client.put(
                    f"{peer}/internal/replicate/{key}",
                    json={"value": value, "version": version, "origin": origin},
                )
                response.raise_for_status()
                return peer, True
        except httpx.HTTPError:
            return peer, False

    if not PEERS:
        return 1, []
    results = await asyncio.gather(*(send(peer) for peer in PEERS))
    successful = [peer for peer, ok in results if ok]
    return 1 + len(successful), successful
