from sqlalchemy.orm import Session

from backend.app.models.destinataire import destinataire_repository


def get_all_destinataires(db: Session):
    return destinataire_repository.get_all(db)


def get_destinataire_by_id(db: Session, destinataire_id: int):
    return destinataire_repository.get_by_id(db, destinataire_id)


def create_destinataire(db: Session, destinataire_data: dict):
    return destinataire_repository.create(db, destinataire_data)


def update_destinataire(db: Session, destinataire_id: int, destinataire_data: dict):
    return destinataire_repository.update(db, destinataire_id, destinataire_data)


def delete_destinataire(db: Session, destinataire_id: int) -> bool:
    return destinataire_repository.delete(db, destinataire_id)
