from sqlalchemy.orm import Session
from backend.app.models.livreur import livreur_repository

def get_all_livreurs(db: Session):
    return livreur_repository.get_all(db)

def get_livreur_by_id(db: Session, livreur_id: int):
    return livreur_repository.get_by_id(db, livreur_id)

def create_livreur(db: Session, livreur_data: dict):
    return livreur_repository.create(db, livreur_data)


def update_livreur(db: Session, livreur_id: int, livreur_data: dict):
    return livreur_repository.update(db, livreur_id, livreur_data)


def delete_livreur(db: Session, livreur_id: int) -> bool:
    return livreur_repository.delete(db, livreur_id)
