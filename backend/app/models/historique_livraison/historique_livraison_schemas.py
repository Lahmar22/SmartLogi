from datetime import datetime

from pydantic import BaseModel


class HistoriqueLivraisonCreate(BaseModel):
    id_colis: int
    statut: str
    commentaire: str


class HistoriqueLivraisonResponse(HistoriqueLivraisonCreate):
    id: int
    date_changement: datetime

    class Config:
        from_attributes = True


class HistoriqueLivraisonUpdate(BaseModel):
    id_colis: int | None = None
    statut: str | None = None
    commentaire: str | None = None
