import requests
from datetime import date

url = "https://api.hfs.purdue.edu/menus/v2/locations"


# returns the json response from the api
def get_menu(court):
    today_url = f"{url}/{court}/{date.today().isoformat()}"
    response = requests.get(today_url)
    # makes sure it causes an error when it happens
    response.raise_for_status()
    return response.json()


def find_food(menu):
    items = []
    # Loop through every meal (breakfast, lunch, and dinner)
    for meal in menu.get("Meals", []):
        for station in meal.get("Stations", []):
            for item in station.get("Items", []):
                # adds every food item to an items list with (meal, item name)
                items.append((meal.get("Name"), item.get("Name")))
    return items


def main():
    data = get_menu("Wiley")
    for meal, meal_name in find_food(data):
        print(f"[{meal}] {meal_name}")


if __name__ == "__main__":
    main()
