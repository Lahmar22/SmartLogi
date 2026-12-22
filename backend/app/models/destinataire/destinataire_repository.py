from sqlalchemy.orm import Session

from backend.app.models.destinataire.model_destinataire import Destinataire


def get_all(db: Session):
    return db.query(Destinataire).all()


def get_by_id(db: Session, destinataire_id: int):
    return db.query(Destinataire).filter(Destinataire.id == destinataire_id).first()


def create(db: Session, destinataire_data: dict):
    destinataire = Destinataire(**destinataire_data)
    db.add(destinataire)
    db.commit()
    db.refresh(destinataire)
    return destinataire


def update(db: Session, destinataire_id: int, destinataire_data: dict):
    destinataire = get_by_id(db, destinataire_id)
    if destinataire is None:
        return None

    for key, value in destinataire_data.items():
        if key != "id":
            setattr(destinataire, key, value)

    db.commit()
    db.refresh(destinataire)
    return destinataire


def delete(db: Session, destinataire_id: int) -> bool:
    destinataire = get_by_id(db, destinataire_id)
    if destinataire is None:
        return False

    db.delete(destinataire)
    db.commit()
    return True
