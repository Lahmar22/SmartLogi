from fastapi import APIRouter

from backend.app.models.zone import (
    zone_router
)
from backend.app.models.livreur import livreurs_router
from backend.app.models.chat import chat_router
from backend.app.models.client_expediteur import client_expediteur_router
from backend.app.models.colis import colis_router
from backend.app.models.destinataire import destinataire_router
from backend.app.models.historique_livraison import historique_livraison_router

router = APIRouter()

router.include_router(
    client_expediteur_router.router,
    prefix="/clients-expediteurs",
    tags=["Clients expéditeurs"],
)
router.include_router(colis_router.router, prefix="/colis", tags=["Colis"])
router.include_router(
    destinataire_router.router, prefix="/destinataires", tags=["Destinataires"]
)
router.include_router(
    historique_livraison_router.router,
    prefix="/historiques-livraison",
    tags=["Historiques de livraison"],
)
router.include_router(livreurs_router.router, prefix="/livreurs", tags=["Livreurs"])
router.include_router(zone_router.router, prefix="/zones", tags=["Zones"])
router.include_router(chat_router.router, prefix="/chat", tags=["Chat"])