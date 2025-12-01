# 🍳 Smart Meal Planning Assistant

> An AI-powered agent that helps with recipe discovery, shopping list generation, and weekly meal planning.

## 📋 Problem Statement

**The Challenge:**
Meal planning is time-consuming and mentally exhausting. People spend hours:
- Deciding what to cook based on available ingredients
- Creating shopping lists for recipes
- Planning balanced weekly meals
- Avoiding repetitive meals

This leads to food waste, unhealthy eating habits, and wasted time.

## 💡 Solution

The **Smart Meal Planning Assistant** is an AI agent that automates the entire meal planning workflow through natural conversation. It uses a multi-agent architecture to handle three key tasks:

1. **Recipe Discovery** - Find recipes based on ingredients you have
2. **Shopping List Generation** - Create detailed ingredient lists
3. **Weekly Meal Planning** - Organize meals across days and meal types

## 🏗️ Architecture

### Multi-Agent System

```
┌─────────────────────────────────────────┐
│         Root Agent (Orchestrator)       │
│         "meal_assistant"                 │
└──────────────┬──────────────────────────┘
               │
       ┌───────┼───────┐
       │       │       │
       ▼       ▼       ▼
┌──────────┐ ┌──────────┐ ┌──────────┐
│ Recipe   │ │ Shopping │ │  Meal    │
│ Finder   │ │   List   │ │ Planner  │
│  Agent   │ │  Agent   │ │  Agent   │
└──────────┘ └──────────┘ └──────────┘
       │           │           │
       ▼           ▼           ▼
   [Tools]     [Tools]     [Tools]
```

### Components

**1. Root Agent (`meal_assistant`)**
- Powered by Gemini 2.5 Flash
- Orchestrates conversation flow
- Delegates tasks to specialized sub-agents
- Maintains conversation context

**2. Sub-Agents**
- `recipe_finder` - Specializes in finding recipes
- `shopping_list_generator` - Creates shopping lists
- `meal_planner` - Manages weekly meal planning

**3. Custom Tools**
- `search_recipes()` - Searches recipe database by ingredients and cuisine
- `generate_shopping_list()` - Generates ingredient lists with cost estimates
- `save_meal_plan()` - Saves meals to weekly schedule

**4. Session Management**
- Uses `InMemorySessionService` for state tracking
- Maintains conversation history
- Remembers user preferences across interactions

## ✨ Features Implemented

This project demonstrates **4 key concepts** from the AI Agents Intensive Course:

### ✅ 1. Multi-Agent System
- **Root agent** that orchestrates three specialized sub-agents
- **Parallel agents** working on different aspects of meal planning
- Demonstrates agent delegation and coordination

### ✅ 2. Custom Tools
- Three custom tool implementations:
  - `search_recipes()` - Recipe search functionality
  - `generate_shopping_list()` - Shopping list generation
  - `save_meal_plan()` - Meal plan persistence

### ✅ 3. Sessions & State Management
- `InMemorySessionService` for session handling
- Maintains conversation context
- Tracks user preferences and meal plans

### ✅ 4. Gemini Model Integration
- Powered by `gemini-2.5-flash` for fast, efficient responses
- Natural language understanding for meal planning queries
- Context-aware recommendations

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10 or higher
- Google API Key ([Get one here](https://aistudio.google.com/apikey))

### Installation

1. **Clone or download this repository**
```bash
cd path/to/my_agent
```

2. **Create and activate virtual environment**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

3. **Install Google ADK**
```bash
pip install google-adk
```

4. **Set up environment variables**

Create a `.env` file with:
```
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=your_api_key_here
```

### Running the Agent

```bash
adk run .
```

Or using Python directly:
```bash
python -m google.adk.cli.cli_tools_click run .
```

## 💬 Example Usage

### Example 1: Find Recipes
```
User: I have chicken and tomatoes, what can I make?
Agent: I found 3 delicious recipes:
  1. Garlic Chicken Pasta (Italian, 30 min, Easy)
  2. Chicken Tacos (Mexican, 25 min, Easy)
  3. Butter Chicken (Indian, 45 min, Medium)
  
  For a quick weeknight dinner, I'd recommend the Chicken Tacos!
```

### Example 2: Generate Shopping List
```
User: Give me a shopping list for Chicken Tacos
Agent: Here's your shopping list for Chicken Tacos (4 servings):
  - Chicken breast (400g)
  - Taco shells (12)
  - Lettuce
  - Tomatoes (3)
  - Cheese
  - Sour cream
  - Salsa
  
  Estimated cost: $21-$35
```

### Example 3: Plan Meals
```
User: Schedule Butter Chicken for Monday dinner
Agent: Perfect! I've saved your meal plan:
  📅 Monday Dinner: Butter Chicken
  
  Would you like me to generate a shopping list for this?
```

## 📊 Value Proposition

**Time Saved:** 2-3 hours per week on meal planning and grocery shopping

**Benefits:**
- ✅ Reduces food waste by planning around available ingredients
- ✅ Ensures dietary variety through smart meal planning
- ✅ Simplifies grocery shopping with automated lists
- ✅ Provides cost estimates for budget planning
- ✅ Saves mental energy through automation

## 🛠️ Technology Stack

- **Framework:** Google Agent Development Kit (ADK)
- **LLM:** Gemini 2.5 Flash
- **Language:** Python 3.13
- **Session Management:** InMemorySessionService
- **Architecture:** Multi-agent system with custom tools

## 📁 Project Structure

```
my_agent/
├── agent.py          # Main agent implementation
├── .env              # Environment configuration
├── __init__.py       # Package initialization
└── README.md         # This file
```

## 🎯 Competition Track

**Track:** Concierge Agents

This agent helps individuals automate daily meal planning tasks, fitting perfectly into the Concierge Agents category for personal productivity.

## 🔮 Future Enhancements

- Integration with real recipe APIs (Spoonacular, Edamam)
- Nutritional information and calorie tracking
- Dietary restriction filters (vegan, gluten-free, etc.)
- Integration with grocery delivery services
- Voice interface support
- Mobile app companion

## 👨‍💻 Author

Built for the **AI Agents Intensive - Capstone Project** (Nov 10-14, 2025)

## 📄 License

MIT License - feel free to use and modify for your own projects!

---

**Submission Date:** December 1, 2025  
**Competition:** [Kaggle Agents Intensive Capstone Project](https://www.kaggle.com/competitions/agents-intensive-capstone-project)
