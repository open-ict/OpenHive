from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models import Hive
from app.schemas.hive import HiveCreate, HiveUpdate, HiveOut

router = APIRouter(prefix="/hives", tags=["hives"])

@router.get("", response_model=list[HiveOut])
def list_hives(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Hive).filter(Hive.tenant_id == current_user["tenant_id"]).order_by(Hive.id.desc()).all()

@router.post("", response_model=HiveOut)
def create_hive(payload: HiveCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    hive = Hive(
        tenant_id=current_user["tenant_id"],
        name=payload.name,
        location_name=payload.location_name,
        latitude=payload.latitude,
        longitude=payload.longitude,
        notes=payload.notes,
    )
    db.add(hive)
    db.commit()
    db.refresh(hive)
    return hive

@router.get("/{hive_id}", response_model=HiveOut)
def get_hive(hive_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    hive = db.query(Hive).filter(Hive.id == hive_id, Hive.tenant_id == current_user["tenant_id"]).first()
    if not hive:
        raise HTTPException(status_code=404, detail="Hive not found")
    return hive

@router.put("/{hive_id}", response_model=HiveOut)
def update_hive(hive_id: int, payload: HiveUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    hive = db.query(Hive).filter(Hive.id == hive_id, Hive.tenant_id == current_user["tenant_id"]).first()
    if not hive:
        raise HTTPException(status_code=404, detail="Hive not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(hive, field, value)

    db.commit()
    db.refresh(hive)
    return hive

@router.delete("/{hive_id}")
def delete_hive(hive_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    hive = db.query(Hive).filter(Hive.id == hive_id, Hive.tenant_id == current_user["tenant_id"]).first()
    if not hive:
        raise HTTPException(status_code=404, detail="Hive not found")
    db.delete(hive)
    db.commit()
    return {"status": "deleted"}
