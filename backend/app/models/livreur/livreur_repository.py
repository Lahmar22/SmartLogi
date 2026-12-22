from sqlalchemy.orm import Session

from backend.app.models.livreur.model_livreur import Livreur


def get_all(db: Session):
    return db.query(Livreur).all()


def get_by_id(db: Session, livreur_id: int):
    return db.query(Livreur).filter(Livreur.id == livreur_id).first()


def create(db: Session, livreur_data: dict):
    livreur = Livreur(**livreur_data)
    db.add(livreur)
    db.commit()
    db.refresh(livreur)
    return livreur


def update(db: Session, livreur_id: int, livreur_data: dict):
    livreur = get_by_id(db, livreur_id)
    if livreur is None:
        return None

    for key, value in livreur_data.items():
        if key != "id":
            setattr(livreur, key, value)

    db.commit()
    db.refresh(livreur)
    return livreur


def delete(db: Session, livreur_id: int) -> bool:
    livreur = get_by_id(db, livreur_id)
    if livreur is None:
        return False

    db.delete(livreur)
    db.commit()
    return True
