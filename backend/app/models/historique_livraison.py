from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connexion import Base


class HistoriqueLivraison(Base):
    __tablename__ = "historiques_livraison"

    id = Column(Integer, primary_key=True, index=True)
    id_colis = Column(Integer, ForeignKey("colis.id"), nullable=False)
    statut = Column(String, nullable=False)
    date_changement = Column(DateTime, nullable=False, server_default=func.now())
    commentaire = Column(String, nullable=False)

    colis = relationship("Colis", back_populates="historique_livraisons")
