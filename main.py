import requests
from datetime import date

url = "https://api.hfs.purdue.edu/menus/v2/locations"

courts = ["Earhart", "Wiley", "Windsor", "Hillenbrand", "Ford"]


# returns the json response from the api
def get_menu(court, day):
    today_url = f"{url}/{court}/{day}"
    response = requests.get(today_url)
    # makes sure it causes an error when it happens
    response.raise_for_status()
    return response.json()

def has_allergen(item, avoid):
    for allergen in item.get("Allergens", []):
        if not allergen.get("Value"):
            continue
        name = allergen.get("Name", "").lower()
        if name in ("vegetarian", "vegan"):
            continue
        if any(word in name for word in avoid):
            return True
    return False


def is_vegan(item):
    for allergen in item.get("Allergens", []):
        if allergen.get("Name") == "Vegan" and allergen.get("Value"):
            return True
    return False


def find_food(menu, keyword, is_vegetarian, vegan, avoid, meal_choice):
    items = []
    # Loop through every meal (breakfast, lunch, and dinner)
    for meal in menu.get("Meals", []):
        meal_name = meal.get("Name", "?")
        # checks if parameter does not = the food's meal
        if meal_choice and meal_choice != meal_name.lower():
            continue
        for station in meal.get("Stations", []):
            for item in station.get("Items", []):
                name = item.get("Name", "")
                # checks if the keyword parameter is not in the name, then don't add to list. Otherwise, add it
                if keyword and keyword.lower() not in name.lower():
                    continue
                # checks if user is vegetarian and the item isn't vegetarian, then don't add to list. Otherwise, add it
                if is_vegetarian and not item.get("IsVegetarian"):
                    continue
                # checks if user is vegan and the item isn't vegan, then don't add to list. Otherwise, add it
                if vegan and not is_vegan(item):
                    continue
                # checks if the user has other allergens and the item has those allergens, then don't add it to the list. Otherwise, add it
                if avoid and has_allergen(item, avoid):
                    continue
                items.append((meal.get("Name", "?"), name))
    # (meal, food item)
    return list(dict.fromkeys(items))


def ask_for_day():
    while True:
        # keeps asking user until either user formats it correctly or returns blank
        user_date = input("Date (YYYY-MM-DD, blank=today): ").strip()
        if not user_date:
            return date.today().isoformat() # ends the loop
        try:
            return date.fromisoformat(user_date).isoformat() # ends the loop
        except ValueError:
            # If user enters date in a different format, print message, then keep going with the loop
            print("Date entered incorrectly. Example: 2026-01-30")


def main():
    # asks the user for everything
    day = ask_for_day()
    meal_time = input("Which meal (breakfast/lunch/dinner) (blank = all): ").strip().lower()
    keywords = input("Foods you want (blank = everything): ").strip()
    vegetarian = input("Vegetarian only? (y/n): ").strip().lower()
    vegan = input("Vegan only? (y/n): ").strip().lower()
    foods_to_avoid = input("Allergens to avoid. Separate foods with commas (blank = none): ")
    avoid = [a.strip().lower() for a in foods_to_avoid.split(",") if a.strip()]

    # loops through every court at purdue
    for court in courts:
        print(f"\n==={court}===")
        try:
            data = get_menu(court, day)
        # checks for any errors the requests library gave from the requests.status_code
        except requests.HTTPError as e:
            print(f"Error {e.response.status_code}: Can't open menu")
            continue
        except requests.RequestException as e:
            print(f"Can't access the api {e}")
            continue
        except requests.Timeout:
            print("Timed out")
            continue
        food_items = find_food(data, keywords, vegetarian == "y", vegan == "y", avoid, meal_time) # puts in all the user's inputs into this function
        # checks if the hall is open that day or the user's inputs don't match the foods at that hall
        if not food_items:
            print("No matches")
        for meal, name in food_items:
            print(f"    [{meal}] {name}") #Ex: [lunch] pizza


if __name__ == "__main__":
    main()
