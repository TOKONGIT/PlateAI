from nutrition import search_food, extract_nutrients

def main():
    """Run PlateAI's interactive food search interface."""

    print("Welcome to PlateAI!")

    food_name = input("Enter a food: ")

    while food_name.lower() != "exit":

        foods = search_food(food_name)

        if foods is not None:
            for food in foods:
                print(f"Food: {food['description']}")
                print(f"ID: {food['fdcId']}")

                nutrients = extract_nutrients(food)

                for name, value in nutrients.items():
                    print(f"{name}: {value}")

                print()

        else:
            print("Request failed.")

        food_name = input("Enter another food or type exit: ")

    print("Thank you for using PlateAI!")


if __name__ == "__main__":
    main()