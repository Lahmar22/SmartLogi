from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import require_roles
from app.database.connexion import get_db
from app.models.client_expediteur.client_expediteur_schemas import (
    ClientExpediteurCreate,
    ClientExpediteurResponse,
    ClientExpediteurUpdate,
)
from app.models.client_expediteur import client_expediteur_service

router = APIRouter(
    dependencies=[Depends(require_roles("GESTIONNAIRE"))]
)


@router.get("/", response_model=list[ClientExpediteurResponse])
def get_clients_expediteurs(db: Session = Depends(get_db)):
    return client_expediteur_service.get_all_clients_expediteurs(db)


@router.get("/{client_expediteur_id}", response_model=ClientExpediteurResponse)
def get_client_expediteur(client_expediteur_id: int, db: Session = Depends(get_db)):
    client = client_expediteur_service.get_client_expediteur_by_id(
        db, client_expediteur_id
    )
    if client is None:
        raise HTTPException(status_code=404, detail="Client expediteur not found")
    return client


@router.post("/", response_model=ClientExpediteurResponse, status_code=201)
def create_client_expediteur(
    client: ClientExpediteurCreate, db: Session = Depends(get_db)
):
    return client_expediteur_service.create_client_expediteur(
        db, client.model_dump()
    )


@router.put("/{client_expediteur_id}", response_model=ClientExpediteurResponse)
def update_client_expediteur(
    client_expediteur_id: int,
    client: ClientExpediteurUpdate,
    db: Session = Depends(get_db),
):
    updated_client = client_expediteur_service.update_client_expediteur(
        db,
        client_expediteur_id,
        client.model_dump(exclude_unset=True, exclude_none=True),
    )
    if updated_client is None:
        raise HTTPException(status_code=404, detail="Client expediteur not found")
    return updated_client


@router.delete("/{client_expediteur_id}")
def delete_client_expediteur(
    client_expediteur_id: int, db: Session = Depends(get_db)
):
    deleted = client_expediteur_service.delete_client_expediteur(
        db, client_expediteur_id
    )
    if not deleted:
        raise HTTPException(status_code=404, detail="Client expediteur not found")
    return {"message": "Client expediteur deleted successfully"}
