from pydantic import BaseModel


class ZoneCreate(BaseModel):
    nom: str
    code_postal: str


class ZoneResponse(ZoneCreate):
    id: int

    class Config:
        from_attributes = True


class ZoneUpdate(BaseModel):
    nom: str | None = None
    code_postal: str | None = None
