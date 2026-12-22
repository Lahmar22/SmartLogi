from sqlalchemy.orm import Session

from backend.app.models.client_expediteur import client_expediteur_repository


def get_all_clients_expediteurs(db: Session):
    return client_expediteur_repository.get_all(db)


def get_client_expediteur_by_id(db: Session, client_expediteur_id: int):
    return client_expediteur_repository.get_by_id(db, client_expediteur_id)


def create_client_expediteur(db: Session, client_expediteur_data: dict):
    return client_expediteur_repository.create(db, client_expediteur_data)


def update_client_expediteur(
    db: Session, client_expediteur_id: int, client_expediteur_data: dict
):
    return client_expediteur_repository.update(
        db, client_expediteur_id, client_expediteur_data
    )


def delete_client_expediteur(db: Session, client_expediteur_id: int) -> bool:
    return client_expediteur_repository.delete(db, client_expediteur_id)
