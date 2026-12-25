from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import require_roles
from app.database.connexion import get_db
from app.models.historique_livraison.historique_livraison_schemas import (
    HistoriqueLivraisonCreate,
    HistoriqueLivraisonResponse,
    HistoriqueLivraisonUpdate,
)
from app.models.historique_livraison import historique_livraison_service

router = APIRouter(
    dependencies=[Depends(require_roles("GESTIONNAIRE"))]
)


@router.get("/", response_model=list[HistoriqueLivraisonResponse])
def get_historiques_livraison(db: Session = Depends(get_db)):
    return historique_livraison_service.get_all_historiques_livraison(db)


@router.get("/colis/{colis_id}", response_model=list[HistoriqueLivraisonResponse])
def get_historique_livraison_by_colis(colis_id: int, db: Session = Depends(get_db)):
    return historique_livraison_service.get_historique_livraison_by_colis_id(
        db, colis_id
    )


@router.get(
    "/{historique_livraison_id}", response_model=HistoriqueLivraisonResponse
)
def get_historique_livraison(
    historique_livraison_id: int, db: Session = Depends(get_db)
):
    historique = historique_livraison_service.get_historique_livraison_by_id(
        db, historique_livraison_id
    )
    if historique is None:
        raise HTTPException(status_code=404, detail="Historique livraison not found")
    return historique


@router.post("/", response_model=HistoriqueLivraisonResponse, status_code=201)
def create_historique_livraison(
    historique: HistoriqueLivraisonCreate, db: Session = Depends(get_db)
):
    return historique_livraison_service.create_historique_livraison(
        db, historique.model_dump()
    )


@router.put(
    "/{historique_livraison_id}", response_model=HistoriqueLivraisonResponse
)
def update_historique_livraison(
    historique_livraison_id: int,
    historique: HistoriqueLivraisonUpdate,
    db: Session = Depends(get_db),
):
    updated_historique = historique_livraison_service.update_historique_livraison(
        db,
        historique_livraison_id,
        historique.model_dump(exclude_unset=True, exclude_none=True),
    )
    if updated_historique is None:
        raise HTTPException(status_code=404, detail="Historique livraison not found")
    return updated_historique


@router.delete("/{historique_livraison_id}")
def delete_historique_livraison(
    historique_livraison_id: int, db: Session = Depends(get_db)
):
    deleted = historique_livraison_service.delete_historique_livraison(
        db, historique_livraison_id
    )
    if not deleted:
        raise HTTPException(status_code=404, detail="Historique livraison not found")
    return {"message": "Historique livraison deleted successfully"}
