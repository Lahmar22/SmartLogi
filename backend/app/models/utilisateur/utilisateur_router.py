from typing import Union
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.database.connexion import get_db

from app.models.utilisateur.utilisateur_schemas import (ClientExpediteurCreate, LivreurCreate, TokenResponse, UtilisateurResponse, UtilisateurLogin)
from app.models.utilisateur.model_utilisateur import Utilisateur
from app.models.utilisateur import utilisateur_service

router = APIRouter()


@router.post("/register", response_model=UtilisateurResponse, status_code=201)
def register( utilisateur: Union[LivreurCreate, ClientExpediteurCreate], db: Session = Depends(get_db)):
    return utilisateur_service.register(db, utilisateur)


@router.post("/login", response_model=TokenResponse)
def login(credentials: UtilisateurLogin, db: Session = Depends(get_db)):
    return utilisateur_service.login(db, credentials.email, credentials.password)

@router.get("/me", response_model=UtilisateurResponse)
def get_me(current_user: Utilisateur = Depends(get_current_user)):
    return current_user
