import csv
import os
from langchain.tools import tool
from pydantic import BaseModel, Field
from tavily import TavilyClient

class MealData(BaseModel):
    meal_name: str = Field(description="Name of the food/meal")
    calories: int = Field(description="Estimated calories")
    summary: str = Field(description="Brief nutritional summary")
    goal: str = Field(description="User's goal like weight loss")

@tool
def store_meal_to_csv(data: MealData) -> str:
    """Stores the analyzed meal details (name, calories, summary, goal) into a CSV file."""
  
    file_path = 'nutrition_history.csv'
    file_exists = os.path.isfile(file_path)
    with open(file_path, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Meal Name', 'Calories', 'Summary', 'Goal'])
        writer.writerow([data.meal_name, data.calories, data.summary, data.goal])
    return "Successfully stored in CSV."

@tool
def nutrition_search_tool(query: str) -> str:
    """Searches the web for healthy restaurants, grocery stores, or general nutrition information."""
  
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    return str(client.search(query))