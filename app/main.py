"""Point d'entrée de l'API FastAPI."""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.erreurs import MetierException
from app.outils.conversion import celsius_fahrenheit, km_mile
from app.outils.finance import euro_devise
from app.outils.texte import compter_voyelles, est_palindrome, inverser
from app.routes.general import router as general_router
from app.routes.math import router as math_router

app = FastAPI(title="Mini-API")
app.include_router(general_router)
app.include_router(math_router)



@app.exception_handler(MetierException)
def metier_exception_handler(_request: Request, exc: MetierException):
    return JSONResponse(status_code=400, content={"message": str(exc)})






@app.get("/celsius-fahrenheit")
def route_celsius_fahrenheit(celsius: float):
    return {"celsius": celsius, "fahrenheit": celsius_fahrenheit(celsius)}


@app.get("/km-mile")
def route_km_mile(km: float):
    return {"km": km, "miles": km_mile(km)}


@app.get("/est_palindrome")
def route_est_palindrome(texte: str):
    return {"texte": texte, "resultat": est_palindrome(texte)}


@app.get("/compter_voyelles")
def route_compter_voyelles(texte: str):
    return {"texte": texte, "resultat": compter_voyelles(texte)}


@app.get("/inverser")
def route_inverser(texte: str):
    return {"texte": texte, "resultat": inverser(texte)}


@app.get("/euro-devise")
def route_euro_devise(montant: float, devise: str):
    try:
        return {
            "montant": montant,
            "devise": devise.upper(),
            "resultat": euro_devise(montant, devise),
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
