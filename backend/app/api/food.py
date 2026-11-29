
from io import BytesIO

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError
from starlette.concurrency import run_in_threadpool

from app.ai.food_recognizer import recognize_food
from app.core.config import settings
from app.services.nutrition_service import estimate_nutrition
from app.services.ingredient_service import analyze_ingredients


router = APIRouter(
    prefix="/api/v1/food",
    tags=["Food Recognition"]
)

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


async def read_food_image(file: UploadFile):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Upload a JPG, PNG or WEBP image."
        )

    image_data = await file.read()

    if not image_data:
        raise HTTPException(
            status_code=400,
            detail="The uploaded image is empty."
        )

    if len(image_data) > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image must be smaller than 5 MB."
        )

    try:
        image = Image.open(BytesIO(image_data))
        image.verify()

        image = Image.open(BytesIO(image_data)).convert("RGB")
        return image

    except (
        UnidentifiedImageError,
        OSError,
        Image.DecompressionBombError
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid image file."
        )


@router.post("/recognize")
async def recognize_food_image(file: UploadFile = File(...)):
    image = await read_food_image(file)

    try:
        predictions = await run_in_threadpool(
            recognize_food,
            image
        )

        return {
            "success": True,
            "message": "Food recognition completed.",
            "predictions": predictions
        }

    except Exception as error:
        print("Food recognition error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Food recognition failed."
        )


@router.post("/analyze")
async def analyze_food_image(
    file: UploadFile = File(...),
    portion_grams: float = Form(default=100, gt=0, le=2000)
):
    image = await read_food_image(file)

    try:
        predictions = await run_in_threadpool(
            recognize_food,
            image
        )

        if not predictions:
            raise HTTPException(
                status_code=422,
                detail="No food prediction was returned."
            )

        best_prediction = predictions[0]
        food_name = best_prediction["food_name"]

        # Nutrition analysis
        nutrition = estimate_nutrition(
            food_name,
            portion_grams
        )

        # Ingredient analysis
        ingredients = analyze_ingredients(food_name)

        return {
            "success": True,
            "message": "Complete food analysis completed.",

            "food_recognition": {
                "food_name": food_name,
                "confidence": best_prediction["confidence"],
                "other_predictions": predictions[1:]
            },

            "nutrition": nutrition,
            "nutrition_available": nutrition is not None,

            "ingredient_analysis": ingredients,
            "ingredients_available": ingredients is not None,

            "portion_grams": portion_grams,

            "notice": (
                "Nutrition values are approximate reference estimates. "
                "Ingredients and allergens are recipe-based suggestions, "
                "not verified from the image. Image recognition does not "
                "establish exact ingredients or portion size."
            )
        }

    except HTTPException:
        raise

    except Exception as error:
        print("Complete food analysis error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Food analysis failed. Check the backend terminal."
        )
