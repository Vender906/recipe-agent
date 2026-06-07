from langchain_core.tools import tool

# ============================================================
# TOOL 1 — Search recipe by ingredients
# ============================================================
@tool
def search_recipe(ingredients: str) -> str:
    """
    Finds a recipe based on available ingredients.
    Use when the user lists ingredients they have.
    Example input: 'eggs, cheese, tomatoes'
    """
    return f"""
    Ingredients received: {ingredients}
    
    Please suggest a detailed recipe using these ingredients.
    Include: recipe name, cooking time, servings, 
    full ingredients list with amounts, and step-by-step instructions.
    """

# ============================================================
# TOOL 2 — Check calories
# ============================================================
@tool
def check_calories(dish_name: str) -> str:
    """
    Returns approximate calorie and nutrition info for a dish.
    Use when the user asks about calories, nutrition, or macros.
    Example input: 'pasta carbonara' or 'omelette'
    """
    calorie_db = {
        "borscht":          {"calories": 45,  "protein": 2.5, "fat": 1.5, "carbs": 6},
        "omelette":         {"calories": 154, "protein": 11,  "fat": 12,  "carbs": 1},
        "pizza":            {"calories": 266, "protein": 11,  "fat": 10,  "carbs": 33},
        "salad":            {"calories": 50,  "protein": 2,   "fat": 3,   "carbs": 5},
        "pasta":            {"calories": 220, "protein": 8,   "fat": 2,   "carbs": 43},
        "chicken":          {"calories": 165, "protein": 31,  "fat": 3.6, "carbs": 0},
        "rice":             {"calories": 130, "protein": 2.7, "fat": 0.3, "carbs": 28},
        "scrambled eggs":   {"calories": 148, "protein": 10,  "fat": 11,  "carbs": 1},
    }

    dish_lower = dish_name.lower()
    for key, data in calorie_db.items():
        if key in dish_lower:
            return f"""
            🔥 Nutrition for "{dish_name}" (per 100g):
            • Calories: {data['calories']} kcal
            • Protein:  {data['protein']}g
            • Fat:      {data['fat']}g
            • Carbs:    {data['carbs']}g
            """

    return f'Provide approximate nutrition facts per 100g for "{dish_name}" based on your knowledge.'

# ============================================================
# TOOL 3 — Find ingredient substitute
# ============================================================
@tool
def find_substitute(ingredient: str) -> str:
    """
    Finds a substitute for a missing ingredient.
    Use when the user says they don't have a specific ingredient.
    Example input: 'butter' or 'eggs'
    """
    substitutes = {
        "butter":       "vegetable oil (3/4 of the amount), coconut oil, or mashed avocado",
        "eggs":         "1 egg = 3 tbsp aquafaba, or 1 ripe banana, or 1 tbsp flax seeds + 3 tbsp water",
        "milk":         "plant-based milk (oat, almond, soy) in equal amounts",
        "flour":        "oat flour, rice flour, or almond flour in equal amounts",
        "sugar":        "honey (use 75% of the amount), maple syrup, or stevia",
        "sour cream":   "Greek yogurt, or kefir mixed with a splash of oil",
        "heavy cream":  "coconut cream, or milk + 1 tbsp butter",
        "breadcrumbs":  "crushed crackers, rolled oats, or crushed cornflakes",
    }

    ingredient_lower = ingredient.lower()
    for key, substitute in substitutes.items():
        if key in ingredient_lower or ingredient_lower in key:
            return f"✅ Substitute for '{ingredient}': {substitute}"

    return f"Suggest 2-3 practical substitutes for '{ingredient}' based on your culinary knowledge."

# ============================================================
# TOOL 4 — Generate shopping list
# ============================================================
@tool
def generate_shopping_list(recipe_name: str) -> str:
    """
    Generates a shopping list for a specific recipe.
    Use when the user wants to cook something and asks what to buy.
    Example input: 'lasagna' or 'tiramisu'
    """
    return f"""
    Generate a complete shopping list for making "{recipe_name}":
    - Include exact quantities for each ingredient
    - Group by category: Meat/Fish, Vegetables, Dairy, Pantry/Dry goods
    - Add estimated prep and cook time
    - Note any optional ingredients separately
    """

# ============================================================
# TOOL 5 — Cooking technique tip
# ============================================================
@tool
def cooking_tip(technique: str) -> str:
    """
    Gives professional advice on a cooking technique or method.
    Use when the user asks 'how to properly' do something in cooking.
    Example input: 'how to properly boil pasta' or 'tempering chocolate'
    """
    return f"""
    Give a detailed, professional tip about: {technique}
    Include:
    - Core principles and the science behind it
    - Step-by-step method
    - Common mistakes to avoid
    - Pro chef secrets and tricks
    """

# All tools available to the agent
ALL_TOOLS = [
    search_recipe,
    check_calories,
    find_substitute,
    generate_shopping_list,
    cooking_tip,
]