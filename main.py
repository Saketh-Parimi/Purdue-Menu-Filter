import requests
import json
from datetime import date

url = "https://api.hfs.purdue.edu/menus/v2/locations"

courts = ["Earhart", "Wiley", "Windsor", "Hillenbrand", "Ford"]


def get_menu(court, day):
    today_url = f"{url}/{court}/{day}"
    # I put a timeout so it won't wait for so long if it hangs
    response = requests.get(today_url, timeout=15)
    response.raise_for_status()
    return response.json()

def has_allergen(item, avoid):
    for allergen in item.get("Allergens", []):
        # The only entry that matters for testing allergens is Value
        if not allergen.get("Value"):
            continue
        name = allergen.get("Name", "").lower()
        # No need for vegetarian and vegan since it's separate now
        if name in ("vegetarian", "vegan"):
            continue
        # One time i wrote egg and showed things that had eggs, so this will make sure the user can type "egg" and find those allergens
        if any(word in name for word in avoid):
            return True
    return False

# IsVegetarian is a builtin high level field, but vegan is only in Allergens
# So it needs a different way of finding vegan foods
def is_vegan(item):
    for allergen in item.get("Allergens", []):
        if allergen.get("Name") == "Vegan" and allergen.get("Value"):
            return True
    return False


def find_food(menu, keyword, is_vegetarian, vegan, avoid, meal_choice):
    items = []
    for meal in menu.get("Meals", []):
        meal_name = meal.get("Name", "?")
        if meal_choice and meal_choice != meal_name.lower():
            continue
        for station in meal.get("Stations", []):
            for item in station.get("Items", []):
                name = item.get("Name", "")
                if keyword and keyword.lower() not in name.lower():
                    continue
                if is_vegetarian and not item.get("IsVegetarian"):
                    continue
                if vegan and not is_vegan(item):
                    continue
                if avoid and has_allergen(item, avoid):
                    continue
                items.append((meal.get("Name", "?"), name))
    # this removes the duplicated but keeps the same order, unlike set
    return list(dict.fromkeys(items))


def ask_for_day():
    # I kept asking the user the date if they got it wrong instead of taking it as today because i don't want a typo to cause people to want to restart the program
    while True:
        user_date = input("Date (YYYY-MM-DD, blank=today): ").strip()
        if not user_date:
            return date.today().isoformat() # ends the loop
        try:
            return date.fromisoformat(user_date).isoformat() # ends the loop
        except ValueError:
            # If user enters date in a different format, print message, then keep going with the loop
            print("Date entered incorrectly. Example: 2026-01-30")


def main():
    day = ask_for_day()
    meal_time = input("Which meal (breakfast/lunch/dinner) (blank = all): ").strip().lower()
    keywords = input("Foods you want (blank = everything): ").strip()
    vegetarian = input("Vegetarian only? (y/n): ").strip().lower()
    vegan = input("Vegan only? (y/n): ").strip().lower()
    foods_to_avoid = input("Allergens to avoid. Separate foods with commas (blank = none): ")
    avoid = [a.strip().lower() for a in foods_to_avoid.split(",") if a.strip()]
    favorites = []
    try:
        with open("favorites.json") as f:
            favorites = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # A missing file just means it doesn't exist yet so we should make a new one and not cause an error
        favorites = []
    
    fav_names = {name.lower() for name in favorites}
    
    for court in courts:
        print(f"\n==={court}===")
        found = []
        try:
            data = get_menu(court, day)
        except requests.HTTPError as e:
            print(f"Error {e.response.status_code}: Can't open menu")
            continue
        # put timeout before request exception since Timeout is a type of Request exception
        except requests.Timeout as e:
            print(f"Timed out: {e}")
            continue
        except requests.RequestException as e:
            print(f"Can't access the api {e}")
            continue
        
        food_items = find_food(data, keywords, vegetarian == "y", vegan == "y", avoid, meal_time)
        # checks if the hall is open that day or the user's inputs don't match the foods at that hall
        if not food_items:
            print("No matches")
        for meal, name in food_items:
            star = "* " if name.lower() in fav_names else ""
            print(f"    [{meal}] {star}{name}") #Ex: [lunch] *pizza
            found.append(name)

        # Asked at the end of every hall and not before so the user can see some items and not be overwhelmed
        if found:
            fav_foods = input("Have any favorites? (foods separated by commas): ")
            fav_foods_list = [n.strip().lower() for n in fav_foods.split(",") if n.strip()]
            saved_foods = []
            for name in dict.fromkeys(found):
                if name.lower() in fav_foods_list and name not in favorites:
                    favorites.append(name)
                    saved_foods.append(name)

            if saved_foods:
                with open("favorites.json", "w") as f:
                    json.dump(favorites, f, indent=2)
                print(f"Saved: {', '.join(saved_foods)}")
            elif fav_foods_list:
                print("Nothing saved. Type names exactly as printed above.")
    



if __name__ == "__main__":
    main()
