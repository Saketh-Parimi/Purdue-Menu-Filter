import requests
from datetime import date

url = "https://api.hfs.purdue.edu/menus/v2/locations"


def get_menu(court):
    today_url = f"{url}/{court}/{date.today().isoformat()}"
    response = requests.get(today_url)
    response.raise_for_status()
    return response.json()


def main():
    data = get_menu("Earhart")
    print(data)


if __name__ == "__main__":
    main()
