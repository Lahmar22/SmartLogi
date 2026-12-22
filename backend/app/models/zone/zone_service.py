from sqlalchemy.orm import Session

from backend.app.models.zone import zone_repository


def get_all_zones(db: Session):
    return zone_repository.get_all(db)


def get_zone_by_id(db: Session, zone_id: int):
    return zone_repository.get_by_id(db, zone_id)


def create_zone(db: Session, zone_data: dict):
    return zone_repository.create(db, zone_data)


def update_zone(db: Session, zone_id: int, zone_data: dict):
    return zone_repository.update(db, zone_id, zone_data)


def delete_zone(db: Session, zone_id: int) -> bool:
    return zone_repository.delete(db, zone_id)
