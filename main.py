import requests
from datetime import date

url = "https://api.hfs.purdue.edu/menus/v2/locations"

courts = ["Earhart", "Wiley", "Windsor", "Hillenbrand", "Ford"]


# returns the json response from the api
def get_menu(court):
    today_url = f"{url}/{court}/{date.today().isoformat()}"
    response = requests.get(today_url)
    # makes sure it causes an error when it happens
    response.raise_for_status()
    return response.json()


def find_food(menu, keyword, is_vegetarian):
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
                items.append((meal.get("Name", "?"), name))
    return list(dict.fromkeys(items))


def main():
    keywords = input("Foods you want (blank = everything): ").strip()
    vegetarian = input("Vegetarian only? (y/n)").strip()
    for court in courts:
        print(f"\n==={court}===")
        data = get_menu(court)
        food_items = find_food(data, keywords, vegetarian == "y")
        if not food_items:
            print("No matches")
        for meal, name in food_items:
            print(f"    [{meal}] {name}")


if __name__ == "__main__":
    main()
