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
    existing_user = utilisateur_repository.get_by_email(db, utilisateur_data.email)

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )

    hashed_password = hash_password(utilisateur_data.password)

    new_user = {
        "email": utilisateur_data.email,
        "password_hash": hashed_password,
        "role": utilisateur_data.role
    }

    utilisateur = utilisateur_repository.create(db, new_user)

    if utilisateur_data.role == "livreur":
        liveur = {
            "nom": utilisateur_data.nom,
            "prenom": utilisateur_data.prenom,
            "numero_telephone": utilisateur_data.numero_telephone,
            "vehicule": utilisateur_data.vehicule,
            "id_zone": utilisateur_data.id_zone,
            "utilisateur_id": utilisateur.id
        }
        liveur = livreur_repository.create(db, liveur)
        
    elif utilisateur_data.role == "client_expediteur":
        client_expediteur = {
            "nom": utilisateur_data.nom,
            "prenom": utilisateur_data.prenom,
            "numero_telephone": utilisateur_data.numero_telephone,
            "adresse": utilisateur_data.adresse,
            "utilisateur_id": utilisateur.id
        }
        client_expediteur = client_expediteur_repository.create(db, client_expediteur)
    else:
        raise "role not accept"


    

    

    

    
