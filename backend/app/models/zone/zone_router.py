from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import require_roles
from app.database.connexion import get_db
from app.models.zone.zone_schemas import ZoneCreate, ZoneResponse, ZoneUpdate
from app.models.zone import zone_service

router = APIRouter(
    dependencies=[Depends(require_roles("GESTIONNAIRE"))]
)


@router.get("/", response_model=list[ZoneResponse])
def get_zones(db: Session = Depends(get_db)):
    return zone_service.get_all_zones(db)


@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, db: Session = Depends(get_db)):
    zone = zone_service.get_zone_by_id(db, zone_id)
    if zone is None:
        raise HTTPException(status_code=404, detail="Zone not found")
    return zone


@router.post("/", response_model=ZoneResponse, status_code=201)
def create_zone(zone: ZoneCreate, db: Session = Depends(get_db)):
    return zone_service.create_zone(db, zone.model_dump())


@router.put("/{zone_id}", response_model=ZoneResponse)
def update_zone(zone_id: int, zone: ZoneUpdate, db: Session = Depends(get_db)):
    updated_zone = zone_service.update_zone(
        db, zone_id, zone.model_dump(exclude_unset=True, exclude_none=True)
    )
    if updated_zone is None:
        raise HTTPException(status_code=404, detail="Zone not found")
    return updated_zone


@router.delete("/{zone_id}")
def delete_zone(zone_id: int, db: Session = Depends(get_db)):
    deleted = zone_service.delete_zone(db, zone_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Zone not found")
    return {"message": "Zone deleted successfully"}
