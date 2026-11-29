# Purdue-Menu-Filter

Filters the purdue dining hall menus.

## The Problem

I'm solving the problem of having to scroll through all the Purdue menu items for each dining hall to find out if some item is there. It can become tedious to do this every day, especially if you want specific items and want some items that are vegetarian.

## How It Works

The program follows these steps:

1. Connects to the Purdue Dining API
2. Parses the JSON response
3. Organizes the food data by each dining hall
4. Allows users to pick a specific date
5. Allows users to have the option to search for specific foods
6. Allows users to show only vegetarian items
7. Allows users to show only vegan items
8. Allows users to add foods to their favorites
9. Prints the matching food items by each dining court

![System diagram](docs/diagram.png)

## Tech Stack

- **Language:** Python
- **Libraries:** `requests` for API requests and getting the menu data, `json` for sending data to a new json file, `datetime` to convert user input into a date that the API can use
- **External tools:** Purdue Dining API. https://api.hfs.purdue.edu/menus/v2
- **Storage:** A json file called favorites.json that stores the user's favorite foods

## Setup

1. clone repo and enter folder

```bash
git clone https://github.com/Saketh-Parimi/Purdue-Menu-Filter
cd Purdue-Menu-Filter
```

2. create and enter the virtual environment
   Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

3. install required packages

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

This program asks the user 6 questions and use those to give only the items the user wants

```bash
Date (YYYY-MM-DD, blank=today): 2026-11-30
Which meal (breakfast/lunch/dinner) (blank = all): breakfast
Foods you want (blank = everything):
Vegetarian only? (y/n): y
Vegan only? (y/n): n
Allergens to avoid. Separate foods with commas (blank = none): milk

===Earhart===
    [Breakfast] Seasoned Fried Potatoes
    [Breakfast] Hard Cooked Eggs
    [Breakfast] Kiwi
    [Breakfast] Pineapple Chunks
    [Breakfast] Dark Chocolate Sea Salt Seed'nola
    [Breakfast] Gluten Free Granola
    [Breakfast] Crunchy Peanut Butter
    [Breakfast] Creamy Peanut Butter
    [Breakfast] Grape Jelly
    [Breakfast] Strawberry Jelly
    [Breakfast] Plain Bagel
    [Breakfast] Blueberry Bagel
    [Breakfast] English Muffin
    [Breakfast] Oatmeal
    [Breakfast] Sliced Strawberries
    [Breakfast] Blueberries
    [Breakfast] Dried Apricots
    [Breakfast] Raisins
    [Breakfast] Cinnamon
    [Breakfast] Brown Sugar
    [Breakfast] Sugar Free Maple Pancake Syrup
    [Breakfast] Pancake Syrup
    [Breakfast] GF Blueberry Muffin
    [Breakfast] GF White Bread
    [Breakfast] Rice Chex Cereal
    [Breakfast] Udi's Plain GF Bagel
Have any favorites? (foods separated by commas): Blueberries, Dried Apricots
Saved: Blueberries, Dried Apricots

===Wiley===
    [Breakfast] Seasoned Fried Potatoes
    [Breakfast] Hard Cooked Eggs
    [Breakfast] Chamoy Sauce
    [Breakfast] Tropical Fruit Salad
    [Breakfast] Margarine Cup
    [Breakfast] GF White Bread
    [Breakfast] Udi's Plain GF Bagel
    [Breakfast] GF Blueberry Muffin
Have any favorites? (foods separated by commas): Seasoned Fierd Potatoes
Nothing saved. Type names exactly as printed above.

===Windsor===
No matches

===Hillenbrand===
No matches

===Ford===
    [Breakfast] Hard Cooked Eggs
    [Breakfast] Fried Potatoes
    [Breakfast] English Muffin
    [Breakfast] Fresh Blueberries
    [Breakfast] Mandarin Oranges
    [Breakfast] Oatmeal
    [Breakfast] GF White Bread
    [Breakfast] Udi's Plain GF Bagel
    [Breakfast] GF Double Chocolate Muffin
    [Breakfast] GF Blueberry Muffin
Have any favorites? (foods separated by commas): GF Blueberry Muffin
Saved: GF Blueberry Muffin
```

Info:

1. A "\*" means a food is favorited
2. "No matches" means that the court isn't serving that day or nothing matched your filters

## Demo

[Video walkthrough](https://drive.google.com/file/d/1DrrTqBEvvg0E3BYni_UdKxj_dMU8J_kz/view?usp=sharing)

## Roadmap

MVP Features

- [x] Connects to the API and parses the menu
- [x] Search for a specific food
- [x] Have a vegetarian filter
- [x] Print output for every dining hall

Future Features

- [x] Add vegan
- [x] Add option to add allergens
- [x] Allow users to select dates
- [x] Allow users to choose breakfast, lunch, and dinner
- [x] Save food items
- [ ] Ask users for dietary restrictions
- [ ] Use a database like postgres
- [ ] Build a mobile app or website

## Author

Saketh Parimi, https://github.com/Saketh-Parimi
