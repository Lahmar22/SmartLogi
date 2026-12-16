from pydantic import BaseModel, Field


class LivreurCreate(BaseModel):
    nom: str
    prenom: str
    numero_telephone: str = Field(..., max_length=20)
    vehicule: str
    id_zone: int


class LivreurResponse(LivreurCreate):
    id: int

    class Config:
        from_attributes = True

class LivreurUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    numero_telephone: str | None = Field(None, max_length=20)
    vehicule: str | None = None
    id_zone: int | None = None