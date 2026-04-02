from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models import SensorReading
from app.schemas.reading import ReadingOut

router = APIRouter(prefix="/readings", tags=["readings"])

@router.get("", response_model=list[ReadingOut])
def list_readings(
    hive_id: int | None = Query(default=None),
    device_id: int | None = Query(default=None),
    limit: int = Query(default=100, le=500),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(SensorReading).filter(SensorReading.tenant_id == current_user["tenant_id"])

    if hive_id is not None:
        query = query.filter(SensorReading.hive_id == hive_id)

    if device_id is not None:
        query = query.filter(SensorReading.device_id == device_id)

    return query.order_by(SensorReading.recorded_at.desc()).limit(limit).all()
