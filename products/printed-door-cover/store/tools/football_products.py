"""(2026-12-26) The 13 football door covers: Hub image id -> design name -> handle. Shared by create_football.py,
translations_football.py, reorder. Trademark rule: no club/player names in names, handles, file names or alt text."""
FOOTBALL = [  # (hub_img, design name, status)
    (2412, "Blaugrana Legends", "ACTIVE"),
    (2413, "Royal White Dark Legends", "ACTIVE"),
    (2414, "Royal White Squad", "ACTIVE"),
    (3499, "Real Madrid Legends", "ACTIVE"),  # 2026-12-29 operator (source img 3498), real name = title
    (2417, "North London Retro", "ACTIVE"),
    (2418, "Never Walk Alone", "ACTIVE"),
    (2419, "Blue Trophies", "ACTIVE"),
    (2421, "Bavarian Red Collage", "ACTIVE"),
    (2422, "Bavarian Striker", "ACTIVE"),
    (2424, "Paris History", "ACTIVE"),
    (2427, "Gunners Pride", "ACTIVE"),
    (2453, "Number 10 Black & White", "ACTIVE"),
    (2455, "Number 10 Silver", "ACTIVE"),
    (2469, "Number 7 Legend", "DRAFT"),
]
import re
def handle(name): return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("&", " ")).strip("-") + "-door-cover"
def title(name): return name + " Door Cover"
# (2026-12-26, operator) Live products are titled with the real club / player name. handle() still uses the old design
# name so the URLs stay the same. display(name) = what the customer sees (title, Style value, SEO title).
CLUB = {"Blaugrana Legends": "Barcelona", "Royal White Squad": "Real Madrid", "North London Retro": "Arsenal",
        "Never Walk Alone": "Liverpool", "Blue Trophies": "Chelsea", "Bavarian Red Collage": "Bayern Munich",
        "Paris History": "PSG", "Number 10 Black & White": "Mbappé"}
def display(name): return CLUB.get(name, name)
