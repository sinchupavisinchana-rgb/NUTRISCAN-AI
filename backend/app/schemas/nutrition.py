
from pydantic import BaseModel, Field


class NutritionRequest(BaseModel):
    food_name: str = Field(min_length=2, max_length=100)
    portion_grams: float = Field(default=100, gt=0, le=2000)


class NutritionResponse(BaseModel):
    food_name: str
    portion_grams: float
    calories_kcal: float
    protein_g: float
    carbohydrates_g: float
    fat_g: float
    fiber_g: float
    reference_basis: str
    data_type: str
