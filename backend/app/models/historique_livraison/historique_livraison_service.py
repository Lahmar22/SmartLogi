from sqlalchemy.orm import Session

from backend.app.models.historique_livraison import historique_livraison_repository


def get_all_historiques_livraison(db: Session):
    return historique_livraison_repository.get_all(db)


def get_historique_livraison_by_id(db: Session, historique_livraison_id: int):
    return historique_livraison_repository.get_by_id(db, historique_livraison_id)


def get_historique_livraison_by_colis_id(db: Session, colis_id: int):
    return historique_livraison_repository.get_by_colis_id(db, colis_id)


def create_historique_livraison(db: Session, historique_livraison_data: dict):
    return historique_livraison_repository.create(db, historique_livraison_data)


def update_historique_livraison(
    db: Session, historique_livraison_id: int, historique_livraison_data: dict
):
    return historique_livraison_repository.update(
        db, historique_livraison_id, historique_livraison_data
    )


def delete_historique_livraison(
    db: Session, historique_livraison_id: int
) -> bool:
    return historique_livraison_repository.delete(db, historique_livraison_id)
