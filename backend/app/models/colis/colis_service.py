from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.colis import colis_repository


def _role(user) -> str:
    return user.role.upper()


def _ensure_colis_access(colis, user) -> None:
    role = _role(user)
    if role == "GESTIONNAIRE":
        return
    if role == "LIVREUR" and user.livreur is not None:
        if colis.id_livreur == user.livreur.id:
            return
    if role == "CLIENT_EXPEDITEUR" and user.client_expediteur is not None:
        if colis.id_client_expediteur == user.client_expediteur.id:
            return
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="You do not have access to this parcel",
    )


def get_all_colis(page: int, page_size: int, db: Session, user):
    role = _role(user)
    if role == "GESTIONNAIRE":
        return colis_repository.get_all(page, page_size, db)
    if role == "LIVREUR" and user.livreur is not None:
        return colis_repository.get_for_livreur(
            db, user.livreur.id, page, page_size
        )
    if role == "CLIENT_EXPEDITEUR" and user.client_expediteur is not None:
        return colis_repository.get_for_client(
            db, user.client_expediteur.id, page, page_size
        )
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="You do not have access to parcels",
    )


def get_colis_by_id(db: Session, colis_id: int, user):
    colis = colis_repository.get_by_id(db, colis_id)
    if colis is not None:
        _ensure_colis_access(colis, user)
    return colis


def get_colis_by_numero_suivi(db: Session, numero_suivi: str, user):
    colis = colis_repository.get_by_numero_suivi(db, numero_suivi)
    if colis is not None:
        _ensure_colis_access(colis, user)
    return colis


def create_colis(db: Session, colis_data: dict, user):
    role = _role(user)
    if role == "CLIENT_EXPEDITEUR":
        if user.client_expediteur is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Client profile is required to create parcels",
            )
        if colis_data["id_client_expediteur"] != user.client_expediteur.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only create parcels for yourself",
            )
    elif role != "GESTIONNAIRE":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot create parcels",
        )
    return colis_repository.create(db, colis_data)


def update_colis(db: Session, colis_id: int, colis_data: dict, user):
    colis = colis_repository.get_by_id(db, colis_id)
    if colis is None:
        return None

    role = _role(user)
    _ensure_colis_access(colis, user)
    if role == "LIVREUR" and (
        not colis_data or set(colis_data) != {"statut"}
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Livreurs may only update the parcel status",
        )
    if role not in {"GESTIONNAIRE", "LIVREUR"}:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot update parcels",
        )
    return colis_repository.update(db, colis_id, colis_data)


def delete_colis(db: Session, colis_id: int, user) -> bool:
    if _role(user) != "GESTIONNAIRE":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only managers may delete parcels",
        )
    return colis_repository.delete(db, colis_id)


def get_public_colis_statut(db: Session, colis_id: int):
    colis = colis_repository.get_by_id(db, colis_id)
    if colis is None:
        return None
    last_update = colis_repository.get_last_status_update(db, colis_id)
    return {
        "statut": colis.statut,
        "derniere_mise_a_jour": (
            last_update[0] if last_update is not None else colis.date_creation
        ),
        "ville_destination": colis.ville_destination,
    }
