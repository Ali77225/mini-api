from fastapi import APIRouter

from app.outils.finance import euro_devise

router = APIRouter(tags=["Finance"])


@router.get("/euro-devise")
def route_euro_devise(montant: float, devise: str):
    return {
        "montant": montant,
        "devise": devise.upper(),
        "resultat": euro_devise(montant, devise),
    }