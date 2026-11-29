
from fastapi import APIRouter, HTTPException

from app.schemas.nutrition import NutritionRequest
from app.services.nutrition_service import estimate_nutrition

router = APIRouter(
    prefix="/api/v1/nutrition",
    tags=["Nutrition Analysis"]
)


@router.post("/estimate")
def nutrition_estimate(request: NutritionRequest):
    result = estimate_nutrition(
        request.food_name,
        request.portion_grams
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Food not found in the nutrition database."
        )

    return {
        "success": True,
        "nutrition": result,
        "notice": (
            "These are approximate reference values. "
            "Actual nutrition depends on ingredients and preparation."
        )
    }


@router.get("/foods")
def available_foods():
    from app.services.nutrition_service import FOOD_DATABASE

    return {
        "total_foods": len(FOOD_DATABASE),
        "foods": list(FOOD_DATABASE.keys())
    }
