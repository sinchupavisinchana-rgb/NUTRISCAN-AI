
# Approximate nutritional values per 100 grams.
# Values vary according to ingredients, recipes and preparation.
# These are reference estimates, not laboratory measurements.

FOOD_DATABASE = {
    # Existing foods
    "sushi": {
        "calories": 150, "protein": 5, "carbohydrates": 30,
        "fat": 1.5, "fiber": 0.5
    },
    "spring rolls": {
        "calories": 200, "protein": 5, "carbohydrates": 25,
        "fat": 9, "fiber": 2
    },
    "dumplings": {
        "calories": 180, "protein": 8, "carbohydrates": 25,
        "fat": 5, "fiber": 1.5
    },
    "dosa": {
        "calories": 168, "protein": 4, "carbohydrates": 28,
        "fat": 4, "fiber": 1.5
    },
    "idli": {
        "calories": 130, "protein": 4, "carbohydrates": 26,
        "fat": 0.5, "fiber": 1
    },
    "vegetable biryani": {
        "calories": 160, "protein": 4, "carbohydrates": 27,
        "fat": 4, "fiber": 2
    },
    "chicken biryani": {
        "calories": 190, "protein": 9, "carbohydrates": 23,
        "fat": 7, "fiber": 1
    },
    "roti": {
        "calories": 297, "protein": 9, "carbohydrates": 55,
        "fat": 4, "fiber": 8
    },
    "sambar": {
        "calories": 70, "protein": 4, "carbohydrates": 10,
        "fat": 2, "fiber": 3
    },
    "poha": {
        "calories": 130, "protein": 3, "carbohydrates": 25,
        "fat": 3, "fiber": 2
    },
    "pizza": {
        "calories": 266, "protein": 11, "carbohydrates": 33,
        "fat": 10, "fiber": 2.3
    },

    # Indian foods
    "chapati": {
        "calories": 297, "protein": 9, "carbohydrates": 55,
        "fat": 4, "fiber": 8
    },
    "rice": {
        "calories": 130, "protein": 2.7, "carbohydrates": 28,
        "fat": 0.3, "fiber": 0.4
    },
    "white rice": {
        "calories": 130, "protein": 2.7, "carbohydrates": 28,
        "fat": 0.3, "fiber": 0.4
    },
    "upma": {
        "calories": 150, "protein": 4, "carbohydrates": 25,
        "fat": 4, "fiber": 2
    },
    "pongal": {
        "calories": 160, "protein": 5, "carbohydrates": 25,
        "fat": 5, "fiber": 2
    },
    "dal": {
        "calories": 116, "protein": 9, "carbohydrates": 20,
        "fat": 0.4, "fiber": 8
    },
    "paneer butter masala": {
        "calories": 240, "protein": 10, "carbohydrates": 12,
        "fat": 17, "fiber": 2
    },
    "chicken curry": {
        "calories": 180, "protein": 16, "carbohydrates": 5,
        "fat": 10, "fiber": 1
    },
    "grilled chicken": {
        "calories": 165, "protein": 31, "carbohydrates": 0,
        "fat": 3.6, "fiber": 0
    },
    "curd": {
        "calories": 61, "protein": 3.5, "carbohydrates": 4.7,
        "fat": 3.3, "fiber": 0
    },
    "khichdi": {
        "calories": 120, "protein": 4, "carbohydrates": 20,
        "fat": 3, "fiber": 2
    },
    "vada": {
        "calories": 290, "protein": 8, "carbohydrates": 32,
        "fat": 15, "fiber": 4
    },
    "paratha": {
        "calories": 300, "protein": 7, "carbohydrates": 42,
        "fat": 12, "fiber": 4
    },

    # Fruits
    "apple": {
        "calories": 52, "protein": 0.3, "carbohydrates": 14,
        "fat": 0.2, "fiber": 2.4
    },
    "banana": {
        "calories": 89, "protein": 1.1, "carbohydrates": 23,
        "fat": 0.3, "fiber": 2.6
    },
    "orange": {
        "calories": 47, "protein": 0.9, "carbohydrates": 12,
        "fat": 0.1, "fiber": 2.4
    },
    "mango": {
        "calories": 60, "protein": 0.8, "carbohydrates": 15,
        "fat": 0.4, "fiber": 1.6
    },
    "watermelon": {
        "calories": 30, "protein": 0.6, "carbohydrates": 7.6,
        "fat": 0.2, "fiber": 0.4
    },

    # Dairy and protein
    "milk": {
        "calories": 61, "protein": 3.2, "carbohydrates": 4.8,
        "fat": 3.3, "fiber": 0
    },
    "boiled egg": {
        "calories": 155, "protein": 13, "carbohydrates": 1.1,
        "fat": 11, "fiber": 0
    },
    "egg": {
        "calories": 155, "protein": 13, "carbohydrates": 1.1,
        "fat": 11, "fiber": 0
    },
    "paneer": {
        "calories": 265, "protein": 18, "carbohydrates": 3.5,
        "fat": 20, "fiber": 0
    },

    # International foods
    "burger": {
        "calories": 295, "protein": 17, "carbohydrates": 24,
        "fat": 14, "fiber": 1.5
    },
    "pasta": {
        "calories": 157, "protein": 5.8, "carbohydrates": 31,
        "fat": 0.9, "fiber": 1.8
    },
    "sandwich": {
        "calories": 250, "protein": 10, "carbohydrates": 30,
        "fat": 10, "fiber": 3
    },
    "french fries": {
        "calories": 312, "protein": 3.4, "carbohydrates": 41,
        "fat": 15, "fiber": 3.8
    }
}


def estimate_nutrition(food_name: str, portion_grams: float):
    normalized_name = food_name.strip().lower()

    if normalized_name not in FOOD_DATABASE:
        return None

    reference = FOOD_DATABASE[normalized_name]
    multiplier = portion_grams / 100

    return {
        "food_name": normalized_name.title(),
        "portion_grams": portion_grams,
        "calories_kcal": round(reference["calories"] * multiplier, 2),
        "protein_g": round(reference["protein"] * multiplier, 2),
        "carbohydrates_g": round(
            reference["carbohydrates"] * multiplier, 2
        ),
        "fat_g": round(reference["fat"] * multiplier, 2),
        "fiber_g": round(reference["fiber"] * multiplier, 2),
        "reference_basis": "Per 100 grams",
        "data_type": "Approximate reference estimate"
    }
