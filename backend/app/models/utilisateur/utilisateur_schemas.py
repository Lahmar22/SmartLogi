from pydantic import BaseModel, Field, EmailStr

class UtilisateurCreate(BaseModel):
    email: EmailStr = Field()
    password: str
    role: str

class UtilisateurResponse(BaseModel):
    id: int
    email: str
    role: str

    class Config:
        from_attributes = True

class UtilisateurUpdate(BaseModel):
    email: EmailStr | None = None
    password: str | None = None
    role: str | None = None