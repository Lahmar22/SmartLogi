from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database.connexion import Base


class Livreur(Base):
    __tablename__ = "livreurs"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    numero_telephone = Column(String, nullable=False)
    vehicule = Column(String, nullable=False)
    id_zone = Column(Integer, ForeignKey("zones.id"), nullable=False)
    utilisateur_id = Column(Integer, ForeignKey("utilisateurs.id"), nullable=False)
    
    utilisateur = relationship("Utilisateur", back_populates="livreurs")

    zone = relationship("Zone", back_populates="livreurs")
    colis = relationship("Colis", back_populates="livreur")
