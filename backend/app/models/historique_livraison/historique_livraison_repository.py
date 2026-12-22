from sqlalchemy.orm import Session

from backend.app.models.historique_livraison.model_historique_livraison import HistoriqueLivraison


def get_all(db: Session):
    return db.query(HistoriqueLivraison).all()


def get_by_id(db: Session, historique_livraison_id: int):
    return (
        db.query(HistoriqueLivraison)
        .filter(HistoriqueLivraison.id == historique_livraison_id)
        .first()
    )


def get_by_colis_id(db: Session, colis_id: int):
    return (
        db.query(HistoriqueLivraison)
        .filter(HistoriqueLivraison.id_colis == colis_id)
        .order_by(HistoriqueLivraison.date_changement)
        .all()
    )


def create(db: Session, historique_livraison_data: dict):
    historique_livraison = HistoriqueLivraison(**historique_livraison_data)
    db.add(historique_livraison)
    db.commit()
    db.refresh(historique_livraison)
    return historique_livraison


def update(
    db: Session, historique_livraison_id: int, historique_livraison_data: dict
):
    historique_livraison = get_by_id(db, historique_livraison_id)
    if historique_livraison is None:
        return None

    for key, value in historique_livraison_data.items():
        if key != "id":
            setattr(historique_livraison, key, value)

    db.commit()
    db.refresh(historique_livraison)
    return historique_livraison


def delete(db: Session, historique_livraison_id: int) -> bool:
    historique_livraison = get_by_id(db, historique_livraison_id)
    if historique_livraison is None:
        return False

    db.delete(historique_livraison)
    db.commit()
    return True
