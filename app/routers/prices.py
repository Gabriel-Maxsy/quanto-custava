from fastapi import APIRouter
from app.services.products import searching_year_value 

router = APIRouter()

@router.get("/api/v1/price")
def get_price(product: str, year: int):
    return {
        "Produto": product,
        "ano": year,
        "Valor na época": searching_year_value(year, product)
    }