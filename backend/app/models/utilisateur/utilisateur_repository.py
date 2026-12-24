from sqlalchemy.orm import Session

from app.models.utilisateur.model_utilisateur import Utilisateur


def get_by_email(db: Session, email: str): 
    return (
        db.query(Utilisateur)
        .filter(Utilisateur.email == email)
        .first()
    )

def get_by_id(db: Session, utilisateur_id: int):
    return db.query(Utilisateur).filter(
        Utilisateur.id == utilisateur_id
    ).first()


def create(db: Session, utilisateur_data: dict):
    utilisateur = Utilisateur(**utilisateur_data)
    db.add(utilisateur)
    db.commit()
    db.refresh(utilisateur)
    return utilisateur
    