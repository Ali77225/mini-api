"""Point d'entrée de l'API FastAPI."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.erreurs import MetierException
from app.routes.conversion import router as conversion_router
from app.routes.finance import router as finance_router
from app.routes.general import router as general_router
from app.routes.math import router as math_router
from app.routes.texte import router as texte_router

app = FastAPI(title="Mini-API")
app.include_router(general_router)
app.include_router(math_router)
app.include_router(texte_router)
app.include_router(conversion_router)
app.include_router(finance_router)


@app.exception_handler(MetierException)
def metier_exception_handler(_request: Request, exc: MetierException):
    return JSONResponse(status_code=400, content={"message": str(exc)})