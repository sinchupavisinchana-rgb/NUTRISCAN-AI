
INGREDIENT_DATABASE = {
    "dosa": {
        "ingredients": ["Rice", "Urad dal", "Water", "Salt", "Cooking oil"],
        "category": "South Indian food",
        "possible_allergens": []
    },
    "idli": {
        "ingredients": ["Rice", "Urad dal", "Water", "Salt"],
        "category": "South Indian food",
        "possible_allergens": []
    },
    "sushi": {
        "ingredients": ["Rice", "Seaweed", "Rice vinegar", "Fish or vegetables"],
        "category": "Japanese food",
        "possible_allergens": ["Fish"]
    },
    "vegetable biryani": {
        "ingredients": ["Rice", "Mixed vegetables", "Onion", "Spices", "Oil"],
        "category": "Indian food",
        "possible_allergens": []
    },
    "chicken biryani": {
        "ingredients": ["Rice", "Chicken", "Onion", "Yogurt", "Spices"],
        "category": "Indian food",
        "possible_allergens": ["Milk"]
    },
    "pizza": {
        "ingredients": ["Wheat flour", "Tomato sauce", "Cheese", "Vegetables"],
        "category": "International food",
        "possible_allergens": ["Wheat", "Milk"]
    },
    "burger": {
        "ingredients": ["Bread bun", "Patty", "Lettuce", "Tomato", "Sauce"],
        "category": "International food",
        "possible_allergens": ["Wheat", "Soy"]
    },
    "pasta": {
        "ingredients": ["Wheat pasta", "Tomato sauce", "Herbs", "Olive oil"],
        "category": "International food",
        "possible_allergens": ["Wheat"]
    },
    "chapati": {
        "ingredients": ["Whole wheat flour", "Water", "Salt"],
        "category": "Indian food",
        "possible_allergens": ["Wheat"]
    },
    "paneer": {
        "ingredients": ["Milk", "Lemon juice or food acid"],
        "category": "Dairy",
        "possible_allergens": ["Milk"]
    },
    "paneer butter masala": {
        "ingredients": ["Paneer", "Tomato", "Butter", "Cream", "Spices"],
        "category": "Indian food",
        "possible_allergens": ["Milk"]
    },
    "dal": {
        "ingredients": ["Lentils", "Onion", "Tomato", "Spices"],
        "category": "Indian food",
        "possible_allergens": []
    },
    "spring rolls": {
        "ingredients": ["Wheat wrapper", "Cabbage", "Carrot", "Seasonings"],
        "category": "Asian food",
        "possible_allergens": ["Wheat", "Soy"]
    },
    "dumplings": {
        "ingredients": ["Wheat wrapper", "Vegetables or meat", "Seasonings"],
        "category": "Asian food",
        "possible_allergens": ["Wheat", "Soy"]
    },
    "boiled egg": {
        "ingredients": ["Egg", "Water"],
        "category": "Protein food",
        "possible_allergens": ["Egg"]
    },
    "egg": {
        "ingredients": ["Egg"],
        "category": "Protein food",
        "possible_allergens": ["Egg"]
    },
    "milk": {
        "ingredients": ["Milk"],
        "category": "Dairy",
        "possible_allergens": ["Milk"]
    },
    "curd": {
        "ingredients": ["Milk", "Live cultures"],
        "category": "Dairy",
        "possible_allergens": ["Milk"]
    },
    "banana": {
        "ingredients": ["Banana"],
        "category": "Fruit",
        "possible_allergens": []
    },
    "apple": {
        "ingredients": ["Apple"],
        "category": "Fruit",
        "possible_allergens": []
    },
    "orange": {
        "ingredients": ["Orange"],
        "category": "Fruit",
        "possible_allergens": []
    }
}


def analyze_ingredients(food_name: str):
    normalized_name = food_name.strip().lower()

    food = INGREDIENT_DATABASE.get(normalized_name)

    if food is None:
        return None

    return {
        "food_name": normalized_name.title(),
        "ingredients": food["ingredients"],
        "category": food["category"],
        "possible_allergens": food["possible_allergens"],
        "verification_status": "Recipe-based suggestions, not image-verified",
        "allergy_notice": (
            "Do not use this result to determine whether food is safe "
            "for someone with an allergy. Verify the complete recipe, "
            "packaging and cross-contact information with the provider."
        )
    }
