from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.colis.model_colis import Colis
from app.models.historique_livraison.model_historique_livraison import HistoriqueLivraison


def get_all(page: int, page_size: int, db: Session):
    offset = (page - 1) * page_size
    query = ( select(Colis).offset(offset).limit(page_size))
    return db.scalars(query).all()


def get_for_livreur(db: Session, livreur_id: int, page: int, page_size: int):
    offset = (page - 1) * page_size
    query = (
        select(Colis)
        .where(Colis.id_livreur == livreur_id)
        .offset(offset)
        .limit(page_size)
    )
    return db.scalars(query).all()


def get_for_client(db: Session, client_id: int, page: int, page_size: int):
    offset = (page - 1) * page_size
    query = (
        select(Colis)
        .where(Colis.id_client_expediteur == client_id)
        .offset(offset)
        .limit(page_size)
    )
    return db.scalars(query).all()


def get_by_id(db: Session, colis_id: int):
    return db.query(Colis).filter(Colis.id == colis_id).first()


def get_by_numero_suivi(db: Session, numero_suivi: str):
    return db.query(Colis).filter(Colis.numero_suivi == numero_suivi).first()


def get_last_status_update(db: Session, colis_id: int):
    return (
        db.query(HistoriqueLivraison.date_changement)
        .filter(HistoriqueLivraison.id_colis == colis_id)
        .order_by(
            HistoriqueLivraison.date_changement.desc(),
            HistoriqueLivraison.id.desc(),
        )
        .first()
    )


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

    old_status = colis.statut
    for key, value in colis_data.items():
        if key != "id":
            setattr(colis, key, value)

    if colis.statut != old_status:
        db.add(
            HistoriqueLivraison(
                id_colis=colis.id,
                statut=colis.statut,
                commentaire="Mise à jour du statut",
            )
        )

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
