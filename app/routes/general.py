from fastapi import APIRouter

router = APIRouter(tags=["General"])


@router.get("/")
def route_racine():
    return {"message": "Bienvenue sur l'API"}



@router.get("/sante/")
def route_sante():
    return {"statut": "ok"}
