from pydantic import BaseModel, Field


class DestinataireCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    numero_telephone: str = Field(..., max_length=20)
    adresse: str


class DestinataireResponse(DestinataireCreate):
    id: int

    class Config:
        from_attributes = True


class DestinataireUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    email: str | None = None
    numero_telephone: str | None = Field(None, max_length=20)
    adresse: str | None = None
