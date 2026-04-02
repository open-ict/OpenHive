from datetime import datetime, timezone
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_device
from app.models import SensorReading
from app.schemas.reading import IngestRequest

router = APIRouter(prefix="/ingest", tags=["ingest"])

@router.post("")
def ingest(payload: IngestRequest, device=Depends(get_current_device), db: Session = Depends(get_db)):
    reading = SensorReading(
        tenant_id=device.tenant_id,
        hive_id=device.hive_id,
        device_id=device.id,
        temperature=payload.temperature,
        humidity=payload.humidity,
        weight=payload.weight,
        battery=payload.battery,
        recorded_at=datetime.now(timezone.utc),
    )
    device.last_seen_at = datetime.now(timezone.utc)
    db.add(reading)
    db.commit()
    return {"status": "ok", "device_id": device.id}
