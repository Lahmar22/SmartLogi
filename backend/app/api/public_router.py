from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connexion import get_db
from app.models.colis import colis_service
from app.models.colis.colis_schemas import ColisStatutPublicResponse


router = APIRouter()


@router.get(
    "/public/colis/{colis_id}/statut",
    response_model=ColisStatutPublicResponse,
)
def get_public_colis_statut(colis_id: int, db: Session = Depends(get_db)):
    statut = colis_service.get_public_colis_statut(db, colis_id)
    if statut is None:
        raise HTTPException(status_code=404, detail="Colis not found")
    return statut
