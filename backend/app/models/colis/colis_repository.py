from sqlalchemy.orm import Session
from sqlalchemy import select

from backend.app.models.colis.model_colis import Colis


def get_all(page: int, page_size: int, db: Session):
    offset = (page - 1) * page_size
    query = ( select(Colis).offset(offset).limit(page_size))
    return db.scalars(query).all()


def get_by_id(db: Session, colis_id: int):
    return db.query(Colis).filter(Colis.id == colis_id).first()


def get_by_numero_suivi(db: Session, numero_suivi: str):
    return db.query(Colis).filter(Colis.numero_suivi == numero_suivi).first()


def create(db: Session, colis_data: dict):
    colis = Colis(**colis_data)
    db.add(colis)
    db.commit()
    db.refresh(colis)
    return colis


def update(db: Session, colis_id: int, colis_data: dict):
    colis = get_by_id(db, colis_id)
    if colis is None:
        return None

    for key, value in colis_data.items():
        if key != "id":
            setattr(colis, key, value)

    db.commit()
    db.refresh(colis)
    return colis


def delete(db: Session, colis_id: int) -> bool:
    colis = get_by_id(db, colis_id)
    if colis is None:
        return False

    db.delete(colis)
    db.commit()
    return True
