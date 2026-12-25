from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.dependencies import require_roles
from app.database.connexion import get_db
from app.models.utilisateur.model_utilisateur import Utilisateur
from app.models.colis import colis_service
from app.models.colis.colis_schemas import ColisCreate, ColisUpdate, ColisResponse

router = APIRouter()


@router.get("/", response_model=list[ColisResponse])
def get_colis(page: int = Query(1, ge=1),
               page_size: int = Query(10, ge=1, le=100), 
               db: Session = Depends(get_db),
               current_user: Utilisateur = Depends(require_roles(
                   "GESTIONNAIRE", "LIVREUR", "CLIENT_EXPEDITEUR"
               )),
    ):
    return colis_service.get_all_colis(page, page_size, db, current_user)


@router.get("/suivi/{numero_suivi}", response_model=ColisResponse)
def get_colis_by_numero_suivi(
    numero_suivi: str,
    db: Session = Depends(get_db),
    current_user: Utilisateur = Depends(require_roles(
        "GESTIONNAIRE", "LIVREUR", "CLIENT_EXPEDITEUR"
    )),
):
    colis = colis_service.get_colis_by_numero_suivi(
        db, numero_suivi, current_user
    )
    if colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return colis


@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis_by_id(
    colis_id: int,
    db: Session = Depends(get_db),
    current_user: Utilisateur = Depends(require_roles(
        "GESTIONNAIRE", "LIVREUR", "CLIENT_EXPEDITEUR"
    )),
):
    colis = colis_service.get_colis_by_id(db, colis_id, current_user)
    if colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return colis


@router.post("/", response_model=ColisResponse, status_code=201)
def create_colis(
    colis: ColisCreate,
    db: Session = Depends(get_db),
    current_user: Utilisateur = Depends(require_roles(
        "GESTIONNAIRE", "CLIENT_EXPEDITEUR"
    )),
):
    return colis_service.create_colis(db, colis.model_dump(), current_user)


@router.put("/{colis_id}", response_model=ColisResponse)
def update_colis(
    colis_id: int,
    colis: ColisUpdate,
    db: Session = Depends(get_db),
    current_user: Utilisateur = Depends(require_roles(
        "GESTIONNAIRE", "LIVREUR"
    )),
):
    updated_colis = colis_service.update_colis(
        db,
        colis_id,
        colis.model_dump(exclude_unset=True, exclude_none=True),
        current_user,
    )
    if updated_colis is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return updated_colis


@router.delete("/{colis_id}")
def delete_colis(
    colis_id: int,
    db: Session = Depends(get_db),
    current_user: Utilisateur = Depends(require_roles("GESTIONNAIRE")),
):
    deleted = colis_service.delete_colis(db, colis_id, current_user)
    if not deleted:
        raise HTTPException(status_code=404, detail="Colis not found")
    return {"message": "Colis deleted successfully"}