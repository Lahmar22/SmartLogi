from sqlalchemy.orm import Session

from backend.app.models.client_expediteur.model_client_expediteur import ClientExpediteur


def get_all(db: Session):
    return db.query(ClientExpediteur).all()


def get_by_id(db: Session, client_expediteur_id: int):
    return (
        db.query(ClientExpediteur)
        .filter(ClientExpediteur.id == client_expediteur_id)
        .first()
    )


def create(db: Session, client_expediteur_data: dict):
    client_expediteur = ClientExpediteur(**client_expediteur_data)
    db.add(client_expediteur)
    db.commit()
    db.refresh(client_expediteur)
    return client_expediteur


def update(db: Session, client_expediteur_id: int, client_expediteur_data: dict):
    client_expediteur = get_by_id(db, client_expediteur_id)
    if client_expediteur is None:
        return None

    for key, value in client_expediteur_data.items():
        if key != "id":
            setattr(client_expediteur, key, value)

    db.commit()
    db.refresh(client_expediteur)
    return client_expediteur


def delete(db: Session, client_expediteur_id: int) -> bool:
    client_expediteur = get_by_id(db, client_expediteur_id)
    if client_expediteur is None:
        return False

    db.delete(client_expediteur)
    db.commit()
    return True
