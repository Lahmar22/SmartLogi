from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.utilisateur import utilisateur_repository
from app.models.client_expediteur import client_expediteur_repository
from app.models.livreur import livreur_repository

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

def register(db: Session, utilisateur_data: dict):
    role = utilisateur_data.role.upper()
    if role not in {"LIVREUR", "CLIENT_EXPEDITEUR"}:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported user role"
        )

    existing_user = utilisateur_repository.get_by_email(db, utilisateur_data.email)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )

    hashed_password = hash_password(utilisateur_data.password)

    new_user = {
        "email": utilisateur_data.email,
        "password": hashed_password,
        "role": role
    }

    utilisateur = utilisateur_repository.create(db, new_user)

    if role == "LIVREUR":
        liveur = {
            "nom": utilisateur_data.nom,
            "prenom": utilisateur_data.prenom,
            "numero_telephone": utilisateur_data.numero_telephone,
            "vehicule": utilisateur_data.vehicule,
            "id_zone": utilisateur_data.id_zone,
            "utilisateur_id": utilisateur.id
        }
        liveur = livreur_repository.create(db, liveur)
        
    elif role == "CLIENT_EXPEDITEUR":
        client_expediteur = {
            "nom": utilisateur_data.nom,
            "prenom": utilisateur_data.prenom,
            "numero_telephone": utilisateur_data.numero_telephone,
            "adresse": utilisateur_data.adresse,
            "utilisateur_id": utilisateur.id
        }
        client_expediteur = client_expediteur_repository.create(db, client_expediteur)

    return utilisateur


def login(db: Session, email: str, password: str):
    user = utilisateur_repository.get_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={
            "sub": str(user.id),
            "role": user.role
        }
    )
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

def get_me(db: Session, utilisateur_id: int):
    utilisateur = utilisateur_repository.get_by_id(db, utilisateur_id)

    if not utilisateur:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return utilisateur