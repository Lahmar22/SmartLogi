from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database.connexion import Base


class Destinataire(Base):
    __tablename__ = "destinataires"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    email = Column(String, nullable=False)
    numero_telephone = Column(String, nullable=False)
    adresse = Column(String, nullable=False)

    colis = relationship("Colis", back_populates="destinataire")
