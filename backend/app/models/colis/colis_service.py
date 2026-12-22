from sqlalchemy.orm import Session

from backend.app.models.colis import colis_repository


def get_all_colis(page: int, page_size: int, db: Session):
    return colis_repository.get_all(page, page_size, db)


def get_colis_by_id(db: Session, colis_id: int):
    return colis_repository.get_by_id(db, colis_id)


def get_colis_by_numero_suivi(db: Session, numero_suivi: str):
    return colis_repository.get_by_numero_suivi(db, numero_suivi)


def create_colis(db: Session, colis_data: dict):
    return colis_repository.create(db, colis_data)


def update_colis(db: Session, colis_id: int, colis_data: dict):
    return colis_repository.update(db, colis_id, colis_data)


def delete_colis(db: Session, colis_id: int) -> bool:
    return colis_repository.delete(db, colis_id)
