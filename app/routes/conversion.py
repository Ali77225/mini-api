from fastapi import APIRouter

from app.outils.conversion import celsius_fahrenheit, km_mile

router = APIRouter(tags=["Conversion"])


@router.get("/celsius-fahrenheit")
def route_celsius_fahrenheit(celsius: float):
    return {"celsius": celsius, "fahrenheit": celsius_fahrenheit(celsius)}


@router.get("/km-mile")
def route_km_mile(km: float):
    return {"km": km, "miles": km_mile(km)}