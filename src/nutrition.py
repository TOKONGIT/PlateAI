"""
PlateAI - Nutrition Engine

Retrieves and processes nutritional information from
the USDA FoodData Central API.

Author: K'Zaiah Hall
"""
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("USDA_API_KEY")

url = "https://api.nal.usda.gov/fdc/v1/foods/search" 

target_nutrients = {
    "Energy",
    "Protein",
    "Carbohydrate, by difference",
    "Total lipid (fat)"
}

def search_food(food_name):
    params = {
        "api_key": API_KEY,
        "query": food_name,
        "pageSize": 5
    }

    response = requests.get(url, params=params, timeout=15)
    print("Status code:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        return data["foods"]

    return None


def extract_nutrients(food):
    """
    Extract relevant nutritional values from a food record.

    Args:
        food (dict): An individual USDA food record.

    Returns:
        dict: Nutrient names and their corresponding values.
    """

    nutrients = {}

    for nutrient in food["foodNutrients"]:
        if nutrient["nutrientName"] in target_nutrients:
            name = nutrient["nutrientName"]
            value = nutrient["value"]

            nutrients[name] = value

    return nutrients