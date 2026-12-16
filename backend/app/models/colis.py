from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connexion import Base


class Colis(Base):
    __tablename__ = "colis"

    id = Column(Integer, primary_key=True, index=True)
    numero_suivi = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=False)
    poids = Column(Float, nullable=False)
    statut = Column(String, nullable=False)
    priorite = Column(String, nullable=False)
    ville_destination = Column(String, nullable=False)
    id_livreur = Column(Integer, ForeignKey("livreurs.id"), nullable=False)
    id_client_expediteur = Column(
        Integer, ForeignKey("clients_expediteurs.id"), nullable=False
    )
    id_destinataire = Column(
        Integer, ForeignKey("destinataires.id"), nullable=False
    )
    id_zone = Column(Integer, ForeignKey("zones.id"), nullable=False)
    chemin_prevu_livraison = Column(String, nullable=False)
    date_creation = Column(DateTime, nullable=False, server_default=func.now())

    livreur = relationship("Livreur", back_populates="colis")
    client_expediteur = relationship("ClientExpediteur", back_populates="colis")
    destinataire = relationship("Destinataire", back_populates="colis")
    zone = relationship("Zone", back_populates="colis")
    historique_livraisons = relationship(
        "HistoriqueLivraison",
        back_populates="colis",
        cascade="all, delete-orphan",
    )
