from fastapi import APIRouter

from app.api.endpoints import (
    client_expediteur,
    colis,
    destinataire,
    historique_livraison,
    livreurs,
    zone,
    chat
)

router = APIRouter()

router.include_router(
    client_expediteur.router,
    prefix="/clients-expediteurs",
    tags=["Clients expéditeurs"],
)
router.include_router(colis.router, prefix="/colis", tags=["Colis"])
router.include_router(
    destinataire.router, prefix="/destinataires", tags=["Destinataires"]
)
router.include_router(
    historique_livraison.router,
    prefix="/historiques-livraison",
    tags=["Historiques de livraison"],
)
router.include_router(livreurs.router, prefix="/livreurs", tags=["Livreurs"])
router.include_router(zone.router, prefix="/zones", tags=["Zones"])
router.include_router(chat.router, prefix="/chat", tags=["Chat"])