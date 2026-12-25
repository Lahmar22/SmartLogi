from datetime import datetime

from pydantic import BaseModel


class ColisCreate(BaseModel):
    numero_suivi: str
    description: str
    poids: float
    statut: str
    priorite: str
    ville_destination: str
    id_livreur: int
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    chemin_prevu_livraison: str


class ColisResponse(ColisCreate):
    id: int
    date_creation: datetime

    class Config:
        from_attributes = True


class ColisStatutPublicResponse(BaseModel):
    statut: str
    derniere_mise_a_jour: datetime
    ville_destination: str


class ColisUpdate(BaseModel):
    numero_suivi: str | None = None
    description: str | None = None
    poids: float | None = None
    statut: str | None = None
    priorite: str | None = None
    ville_destination: str | None = None
    id_livreur: int | None = None
    id_client_expediteur: int | None = None
    id_destinataire: int | None = None
    id_zone: int | None = None
    chemin_prevu_livraison: str | None = None