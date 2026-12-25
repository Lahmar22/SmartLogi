from pydantic import BaseModel, Field, EmailStr

class UtilisateurBase(BaseModel):
    email: EmailStr = Field()
    password: str
    role: str

class LivreurCreate(UtilisateurBase):
    nom: str
    prenom: str
    numero_telephone: str = Field(..., max_length=20)
    vehicule: str
    id_zone: int

class ClientExpediteurCreate(UtilisateurBase):
    nom: str
    prenom: str
    numero_telephone: str = Field(..., max_length=20)
    adresse: str

class UtilisateurResponse(BaseModel):
    id: int
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}

class UtilisateurLogin(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class UtilisateurUpdate(BaseModel):
    email: EmailStr | None = None
    password: str | None = None
    role: str | None = None