from pydantic import BaseModel, Field


class ClientExpediteurCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    numero_telephone: str = Field(..., max_length=20)
    adresse: str


class ClientExpediteurResponse(ClientExpediteurCreate):
    id: int

    class Config:
        from_attributes = True


class ClientExpediteurUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    email: str | None = None
    numero_telephone: str | None = Field(None, max_length=20)
    adresse: str | None = None
