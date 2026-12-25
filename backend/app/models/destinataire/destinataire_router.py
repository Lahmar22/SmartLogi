from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import require_roles
from app.database.connexion import get_db
from app.models.destinataire.destinataire_schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)
from app.models.destinataire import destinataire_service

router = APIRouter(
    dependencies=[Depends(require_roles("GESTIONNAIRE"))]
)


@router.get("/", response_model=list[DestinataireResponse])
def get_destinataires(db: Session = Depends(get_db)):
    return destinataire_service.get_all_destinataires(db)


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(destinataire_id: int, db: Session = Depends(get_db)):
    destinataire = destinataire_service.get_destinataire_by_id(db, destinataire_id)
    if destinataire is None:
        raise HTTPException(status_code=404, detail="Destinataire not found")
    return destinataire


@router.post("/", response_model=DestinataireResponse, status_code=201)
def create_destinataire(
    destinataire: DestinataireCreate, db: Session = Depends(get_db)
):
    return destinataire_service.create_destinataire(
        db, destinataire.model_dump()
    )


@router.put("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(
    destinataire_id: int,
    destinataire: DestinataireUpdate,
    db: Session = Depends(get_db),
):
    updated_destinataire = destinataire_service.update_destinataire(
        db,
        destinataire_id,
        destinataire.model_dump(exclude_unset=True, exclude_none=True),
    )
    if updated_destinataire is None:
        raise HTTPException(status_code=404, detail="Destinataire not found")
    return updated_destinataire


@router.delete("/{destinataire_id}")
def delete_destinataire(destinataire_id: int, db: Session = Depends(get_db)):
    deleted = destinataire_service.delete_destinataire(db, destinataire_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Destinataire not found")
    return {"message": "Destinataire deleted successfully"}
