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


def is_vegan(item):
    for allergen in item.get("Allergens", []):
        if allergen.get("Name") == "Vegan" and allergen.get("Value"):
            return True
    return False


def find_food(menu, keyword, is_vegetarian, vegan):
    items = []
    # Loop through every meal (breakfast, lunch, and dinner)
    for meal in menu.get("Meals", []):
        for station in meal.get("Stations", []):
            for item in station.get("Items", []):
                name = item.get("Name", "")
                if keyword and keyword.lower() not in name.lower():
                    continue
                if is_vegetarian and not item.get("IsVegetarian"):
                    continue
                if vegan and not is_vegan(item):
                    continue
                items.append((meal.get("Name", "?"), name))
    return list(dict.fromkeys(items))


def ask_for_day():
    while True:
        user_date = input("Date (YYYY-MM-DD, blank=today): ").strip()
        if not user_date:
            return date.today().isoformat()
        try:
            return date.fromisoformat(user_date).isoformat()
        except ValueError:
            print("Date entered incorrectly. Example: 2026-01-30")


def main():
    day = ask_for_day()
    keywords = input("Foods you want (blank = everything): ").strip()
    vegetarian = input("Vegetarian only? (y/n)").strip().lower()
    vegan = input("Vegan only? (y/n)").strip().lower()

    for court in courts:
        print(f"\n==={court}===")
        try:
            data = get_menu(court, day)
        except requests.HTTPError as e:
            print(f"Error {e.response.status_code}: Can't open menu")
            continue
        except requests.RequestException as e:
            print(f"Can't access the api {e}")
            continue
        food_items = find_food(data, keywords, vegetarian == "y", vegan == "y")
        if not food_items:
            print("No matches")
        for meal, name in food_items:
            print(f"    [{meal}] {name}")


if __name__ == "__main__":
    main()
