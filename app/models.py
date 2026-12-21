"""Validated API request models."""
from pydantic import BaseModel, Field

class ValueRequest(BaseModel):
    value: str = Field(min_length=1, max_length=100_000)

class ReplicationRequest(BaseModel):
    value: str = Field(min_length=1, max_length=100_000)
    version: int = Field(ge=1)
    origin: str
