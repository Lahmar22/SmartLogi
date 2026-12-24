from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connexion import get_db

from app.models.utilisateur.utilisateur_schemas import (UtilisateurCreate, UtilisateurResponse, UtilisateurUpdate)
from app.models.utilisateur import utilisateur_service

router = APIRouter()

@router.post("/register", response_model=UtilisateurResponse, status_code=201)
def register(utilisateur: UtilisateurCreate, db: Session = Depends(get_db)):
    return utilisateur_service.register(db, utilisateur)

