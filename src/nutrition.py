
import requests

url = "https://api.nal.usda.gov/fdc/v1/foods/search"

target_nutrients = {
    "Energy",
    "Protein",
    "Carbohydrate, by difference",
    "Total lipid (fat)"
}

print("Welcome to PlateAI!")

food_name = input("Enter a food: ")

while food_name.lower() != "exit":

    print("Searching USDA database...")

    params = {
        "api_key": "DEMO_KEY",
        "query": food_name,
        "pageSize": 5
    }

    response = requests.get(url, params=params, timeout=15)

    print(response.status_code)

    if response.status_code == 200:
        data = response.json()
        foods = data["foods"]

        for food in foods:
            print(food["description"])
            print(food["fdcId"])

            for nutrient in food["foodNutrients"]:
                if nutrient["nutrientName"] in target_nutrients:
                    print(f"{nutrient['nutrientName']}: {nutrient['value']} {nutrient['unitName']}")

            print()

    else:
        print("Request failed.")

    food_name = input("Enter another food or type exit: ")

print("Thank you for using PlateAI!")
