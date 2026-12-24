from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.database.connexion import Base


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, nullable=False)

    livreur = relationship("Livreur", back_populates="utilisateurs", uselist=False,cascade="all, delete-orphan")

    livreur = relationship("Livreur", back_populates="utilisateurs", uselist=False,cascade="all, delete-orphan")
