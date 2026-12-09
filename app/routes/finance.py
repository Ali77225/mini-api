from fastapi import APIRouter, HTTPException

from app.outils.finance import euro_devise

router = APIRouter(tags=["Finance"])




@router.get("/euro-devise")
def route_euro_devise(montant: float, devise: str):
    try:
        return {
            "montant": montant,
            "devise": devise.upper(),
            "resultat": euro_devise(montant, devise),
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))