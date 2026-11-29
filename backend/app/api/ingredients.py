
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ingredient_service import analyze_ingredients

router = APIRouter(
    prefix="/api/v1/ingredients",
    tags=["Ingredient Analysis"]
)


class IngredientRequest(BaseModel):
    food_name: str = Field(min_length=2, max_length=100)


@router.post("/analyze")
def ingredient_analysis(request: IngredientRequest):

    result = analyze_ingredients(request.food_name)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Ingredient information is not available for this food."
        )

    return {
        "success": True,
        "message": "Ingredient analysis completed.",
        "analysis": result
    }


@router.get("/foods")
def available_ingredient_foods():
    from app.services.ingredient_service import INGREDIENT_DATABASE

    return {
        "total_foods": len(INGREDIENT_DATABASE),
        "foods": list(INGREDIENT_DATABASE.keys())
    }
