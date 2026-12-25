from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import require_roles

from app.models.livreur import livreur_service
from app.models.livreur.livreur_schemas import LivreurCreate, LivreurUpdate, LivreurResponse

from app.database.connexion import get_db


router = APIRouter(
    dependencies=[Depends(require_roles("GESTIONNAIRE"))]
)


@router.get("/", response_model=list[LivreurResponse])
def get_livreurs(db: Session = Depends(get_db)):
    return livreur_service.get_all_livreurs(db)


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(livreur_id: int, db: Session = Depends(get_db)):
    livreur = livreur_service.get_livreur_by_id(db, livreur_id)
    if not livreur:
        raise HTTPException(status_code=404, detail="Livreur not found")
    return livreur


@router.post("/", response_model=LivreurResponse, status_code=201)
def create_livreur(livreur: LivreurCreate, db: Session = Depends(get_db)):
    return livreur_service.create_livreur(db, livreur.model_dump())


@router.put("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(livreur_id: int, livreur: LivreurUpdate, db: Session = Depends(get_db)):
    updated_livreur = livreur_service.update_livreur(
        db, livreur_id, livreur.model_dump(exclude_unset=True, exclude_none=True)
    )
    if not updated_livreur:
        raise HTTPException(status_code=404, detail="Livreur not found")
    return updated_livreur


@router.delete("/{livreur_id}")
def delete_livreur(livreur_id: int, db: Session = Depends(get_db)):
    deleted = livreur_service.delete_livreur(db, livreur_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Livreur not found")
    return {"message": "Livreur deleted successfully"}