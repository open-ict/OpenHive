from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.core.security import generate_device_token
from app.models import Device, Hive
from app.schemas.device import DeviceCreate, DeviceUpdate, DeviceOut

router = APIRouter(prefix="/devices", tags=["devices"])

@router.get("", response_model=list[DeviceOut])
def list_devices(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Device).filter(Device.tenant_id == current_user["tenant_id"]).order_by(Device.id.desc()).all()

@router.post("", response_model=DeviceOut)
def create_device(payload: DeviceCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    if payload.hive_id is not None:
        hive = db.query(Hive).filter(Hive.id == payload.hive_id, Hive.tenant_id == current_user["tenant_id"]).first()
        if not hive:
            raise HTTPException(status_code=404, detail="Hive not found")

    existing = db.query(Device).filter(Device.serial_number == payload.serial_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="Serial number already exists")

    device = Device(
        tenant_id=current_user["tenant_id"],
        hive_id=payload.hive_id,
        serial_number=payload.serial_number,
        device_token=generate_device_token(),
        firmware_version=payload.firmware_version,
        status="active",
    )
    db.add(device)
    db.commit()
    db.refresh(device)
    return device

@router.get("/{device_id}", response_model=DeviceOut)
def get_device(device_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.id == device_id, Device.tenant_id == current_user["tenant_id"]).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device

@router.put("/{device_id}", response_model=DeviceOut)
def update_device(device_id: int, payload: DeviceUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.id == device_id, Device.tenant_id == current_user["tenant_id"]).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")

    if payload.hive_id is not None:
        hive = db.query(Hive).filter(Hive.id == payload.hive_id, Hive.tenant_id == current_user["tenant_id"]).first()
        if not hive:
            raise HTTPException(status_code=404, detail="Hive not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(device, field, value)

    db.commit()
    db.refresh(device)
    return device

@router.delete("/{device_id}")
def delete_device(device_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.id == device_id, Device.tenant_id == current_user["tenant_id"]).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    db.delete(device)
    db.commit()
    return {"status": "deleted"}
