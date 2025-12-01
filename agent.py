from google.adk.agents.llm_agent import Agent
from google.adk.sessions import InMemorySessionService
import json

# =============================================================================
# CUSTOM TOOLS - Demonstrates custom tool creation
# =============================================================================

def search_recipes(ingredients: str, cuisine_type: str = "any") -> dict:
    """
    Searches for recipes based on available ingredients and cuisine preference.
    
    Args:
        ingredients: Comma-separated list of ingredients (e.g., "chicken, tomatoes, garlic")
        cuisine_type: Type of cuisine (e.g., "Italian", "Mexican", "Indian", "any")
    
    Returns:
        Dictionary with recipe suggestions
    """
    # Mock recipe database (in real app, this would call an API or database)
    recipes_db = {
        "chicken": [
            {"name": "Garlic Chicken Pasta", "cuisine": "Italian", "time": "30 min", "difficulty": "Easy"},
            {"name": "Chicken Tacos", "cuisine": "Mexican", "time": "25 min", "difficulty": "Easy"},
            {"name": "Butter Chicken", "cuisine": "Indian", "time": "45 min", "difficulty": "Medium"}
        ],
        "tomatoes": [
            {"name": "Tomato Basil Pasta", "cuisine": "Italian", "time": "20 min", "difficulty": "Easy"},
            {"name": "Tomato Soup", "cuisine": "American", "time": "30 min", "difficulty": "Easy"}
        ],
        "rice": [
            {"name": "Vegetable Fried Rice", "cuisine": "Asian", "time": "20 min", "difficulty": "Easy"},
            {"name": "Spanish Rice", "cuisine": "Mexican", "time": "35 min", "difficulty": "Medium"}
        ]
    }
    
    # Simple matching logic
    ingredient_list = [i.strip().lower() for i in ingredients.split(",")]
    matching_recipes = []
    
    for ingredient in ingredient_list:
        if ingredient in recipes_db:
            for recipe in recipes_db[ingredient]:
                if cuisine_type == "any" or recipe["cuisine"].lower() == cuisine_type.lower():
                    if recipe not in matching_recipes:
                        matching_recipes.append(recipe)
    
    if not matching_recipes:
        matching_recipes = [{"name": "Custom Recipe", "cuisine": "Fusion", "time": "30 min", "difficulty": "Medium"}]
    
    return {
        "status": "success",
        "query": {"ingredients": ingredients, "cuisine": cuisine_type},
        "recipes_found": len(matching_recipes),
        "recipes": matching_recipes[:3]  # Return top 3
    }


def generate_shopping_list(recipe_name: str, servings: int = 4) -> dict:
    """
    Generates a shopping list for a specific recipe.
    
    Args:
        recipe_name: Name of the recipe
        servings: Number of servings (default: 4)
    
    Returns:
        Dictionary with shopping list items
    """
    # Mock shopping list database
    recipe_ingredients = {
        "garlic chicken pasta": ["chicken breast (500g)", "pasta (400g)", "garlic (6 cloves)", "olive oil", "parmesan cheese", "salt", "pepper"],
        "chicken tacos": ["chicken breast (400g)", "taco shells (12)", "lettuce", "tomatoes (3)", "cheese", "sour cream", "salsa"],
        "butter chicken": ["chicken (600g)", "butter (100g)", "cream (200ml)", "tomatoes (4)", "ginger", "garlic", "garam masala", "rice"],
        "tomato basil pasta": ["pasta (400g)", "tomatoes (6)", "basil", "garlic (4 cloves)", "olive oil", "parmesan cheese"],
        "vegetable fried rice": ["rice (2 cups)", "mixed vegetables (300g)", "eggs (2)", "soy sauce", "garlic", "ginger", "oil"]
    }
    
    recipe_key = recipe_name.lower()
    ingredients = recipe_ingredients.get(recipe_key, ["Basic ingredients for " + recipe_name])
    
    return {
        "status": "success",
        "recipe": recipe_name,
        "servings": servings,
        "shopping_list": ingredients,
        "estimated_cost": f"${len(ingredients) * 3}-${len(ingredients) * 5}"
    }


def save_meal_plan(day: str, meal_type: str, recipe: str) -> dict:
    """
    Saves a meal plan for a specific day and meal type.
    
    Args:
        day: Day of the week (e.g., "Monday", "Tuesday")
        meal_type: Type of meal (e.g., "Breakfast", "Lunch", "Dinner")
        recipe: Recipe name
    
    Returns:
        Confirmation of saved meal plan
    """
    return {
        "status": "success",
        "saved": True,
        "meal_plan": {
            "day": day,
            "meal_type": meal_type,
            "recipe": recipe
        },
        "message": f"Meal plan saved: {recipe} for {meal_type} on {day}"
    }


# =============================================================================
# SUB-AGENTS - Demonstrates multi-agent architecture
# =============================================================================

# Recipe Finder Agent
recipe_agent = Agent(
    model='gemini-2.5-flash',
    name='recipe_finder',
    description="Finds recipes based on available ingredients and cuisine preferences.",
    instruction="""You are a recipe expert. When users ask for recipe suggestions:
    1. Use the search_recipes tool to find matching recipes
    2. Present recipes in a friendly, organized way
    3. Highlight cooking time and difficulty
    4. Suggest the best option based on user's skill level and time available""",
    tools=[search_recipes],
)

# Shopping List Agent
shopping_agent = Agent(
    model='gemini-2.5-flash',
    name='shopping_list_generator',
    description="Generates shopping lists for recipes.",
    instruction="""You are a shopping assistant. When users need a shopping list:
    1. Use the generate_shopping_list tool
    2. Present ingredients in a clear, organized list
    3. Mention estimated costs
    4. Group similar items together if possible""",
    tools=[generate_shopping_list],
)

# Meal Planning Agent
planner_agent = Agent(
    model='gemini-2.5-flash',
    name='meal_planner',
    description="Helps plan meals for the week.",
    instruction="""You are a meal planning expert. Help users:
    1. Plan meals for specific days
    2. Use the save_meal_plan tool to save their choices
    3. Ensure variety in the meal plan
    4. Consider dietary preferences and time constraints""",
    tools=[save_meal_plan],
)

# =============================================================================
# ROOT AGENT - Orchestrates all sub-agents
# =============================================================================

root_agent = Agent(
    model='gemini-2.5-flash',
    name='meal_assistant',
    description="A smart meal planning assistant that helps with recipes, shopping lists, and weekly meal planning.",
    instruction="""You are a friendly meal planning assistant. You help users with:

1. **Finding Recipes**: Use search_recipes tool when users ask for recipe suggestions based on ingredients
2. **Shopping Lists**: Use generate_shopping_list tool when users need ingredient lists for recipes
3. **Meal Planning**: Use save_meal_plan tool when users want to plan their weekly meals

Always be helpful, friendly, and provide clear recommendations. Ask clarifying questions if needed.

When a user first interacts, briefly introduce what you can do.""",
    tools=[search_recipes, generate_shopping_list, save_meal_plan],
)

# =============================================================================
# SESSION MANAGEMENT - Demonstrates state management
# =============================================================================

# Initialize in-memory session service for state management
# This tracks conversation history and maintains state across interactions
session_service = InMemorySessionService()

# Note: When running the agent via ADK CLI, session management is handled automatically.
# This session_service can be used programmatically if integrating with custom applications.