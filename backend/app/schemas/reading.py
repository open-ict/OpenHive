from datetime import datetime
from pydantic import BaseModel

class IngestRequest(BaseModel):
    temperature: float | None = None
    humidity: float | None = None
    weight: float | None = None
    battery: float | None = None

class ReadingOut(BaseModel):
    id: int
    tenant_id: int
    hive_id: int | None = None
    device_id: int
    temperature: float | None = None
    humidity: float | None = None
    weight: float | None = None
    battery: float | None = None
    recorded_at: datetime

    model_config = {"from_attributes": True}
