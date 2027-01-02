from src.nutrition import extract_nutrients
"""Verify that protein is extracted correctly."""

def test_extract_protein():
    """Verify that protein is extracted correctly."""

    food = {
        "foodNutrients": [
            {
                "nutrientName": "Protein",
                "value": 31,
                "unitName": "G"
            }
        ]
    }

    result = extract_nutrients(food)

    assert result["Protein"]["value"] == 31
    assert result["Protein"]["unit"] == "G"

def test_missing_value():
    """Verify that incomplete nutrients are skipped."""

    food = {
        "foodNutrients": [
            {
                "nutrientName": "Protein",
                "unitName": "G"
            }
        ]
    }

    result = extract_nutrients(food)

    assert result == {}

def test_empty_food():
    """Verify that empty food records are handled."""

    food = {}

    result = extract_nutrients(food)

    assert result == {}

def test_missing_unit():
    """Verify that nutrients without units are skipped."""
    food = {
        "foodNutrients": [
            {"nutrientName": "Protein", "value": 31}
        ]
    }

    assert extract_nutrients(food) == {}


def test_irrelevant_nutrient():
    """Verify that irrelevant nutrients are filtered out."""
    food = {
        "foodNutrients": [
            {
                "nutrientName": "Sodium, Na",
                "value": 75,
                "unitName": "MG"
            }
        ]
    }

    assert extract_nutrients(food) == {}


def test_zero_value():
    """Verify that zero is accepted as a valid value."""
    food = {
        "foodNutrients": [
            {
                "nutrientName": "Carbohydrate, by difference",
                "value": 0,
                "unitName": "G"
            }
        ]
    }

    result = extract_nutrients(food)

    assert result["Carbohydrate, by difference"]["value"] == 0
    assert result["Carbohydrate, by difference"]["unit"] == "G"