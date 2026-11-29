
from functools import lru_cache
from PIL import Image
from transformers import pipeline

MODEL_NAME = "nateraw/food"


@lru_cache(maxsize=1)
def load_food_model():
    print("Loading NUTRISCAN food recognition model...")

    classifier = pipeline(
        task="image-classification",
        model=MODEL_NAME,
        device=-1
    )

    print("Food recognition model loaded successfully!")

    return classifier


def recognize_food(image: Image.Image):
    classifier = load_food_model()

    predictions = classifier(
        image,
        top_k=5
    )

    results = []

    for item in predictions:
        results.append({
            "food_name": item["label"].replace("_", " ").title(),
            "confidence": round(float(item["score"]) * 100, 2)
        })

    return results
