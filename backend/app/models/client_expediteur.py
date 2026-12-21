from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database.connexion import Base


class ClientExpediteur(Base):
    __tablename__ = "clients_expediteurs"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    email = Column(String, nullable=False)
    numero_telephone = Column(String, nullable=False)
    adresse = Column(String, nullable=False)

    utilisateur_id = Column(Integer, ForeignKey("utilisateurs.id"), nullable=False)

    utilisateur = relationship("Utilisateur", back_populates="client_expediteur")
    colis = relationship("Colis", back_populates="client_expediteur")
