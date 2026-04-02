from datetime import datetime
from pydantic import BaseModel

class DeviceCreate(BaseModel):
    serial_number: str
    hive_id: int | None = None
    firmware_version: str | None = None

class DeviceUpdate(BaseModel):
    hive_id: int | None = None
    firmware_version: str | None = None
    status: str | None = None

class DeviceOut(BaseModel):
    id: int
    serial_number: str
    device_token: str
    hive_id: int | None = None
    firmware_version: str | None = None
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
