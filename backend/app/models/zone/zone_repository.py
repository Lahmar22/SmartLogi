from sqlalchemy.orm import Session

from backend.app.models.zone.model_zone import Zone


def get_all(db: Session):
    return db.query(Zone).all()


def get_by_id(db: Session, zone_id: int):
    return db.query(Zone).filter(Zone.id == zone_id).first()


def create(db: Session, zone_data: dict):
    zone = Zone(**zone_data)
    db.add(zone)
    db.commit()
    db.refresh(zone)
    return zone


def update(db: Session, zone_id: int, zone_data: dict):
    zone = get_by_id(db, zone_id)
    if zone is None:
        return None

    for key, value in zone_data.items():
        if key != "id":
            setattr(zone, key, value)

    db.commit()
    db.refresh(zone)
    return zone


def delete(db: Session, zone_id: int) -> bool:
    zone = get_by_id(db, zone_id)
    if zone is None:
        return False

    db.delete(zone)
    db.commit()
    return True
