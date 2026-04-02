from datetime import datetime
from pydantic import BaseModel

class HiveCreate(BaseModel):
    name: str
    location_name: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    notes: str | None = None

class HiveUpdate(BaseModel):
    name: str | None = None
    location_name: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    status: str | None = None
    notes: str | None = None

class HiveOut(BaseModel):
    id: int
    name: str
    location_name: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    status: str
    notes: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}
