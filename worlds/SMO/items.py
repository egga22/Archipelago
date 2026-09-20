from BaseClasses import Item, ItemClassification
from typing import NamedTuple, Optional


class SMOItem(Item):
    """An item from Your Game."""
    game: str = "Super Mario Odyssey"


class ItemData(NamedTuple):
    code: Optional[int]
    classification: ItemClassification


# Choose a unique base ID. Pick a large number unlikely to collide.
# Check existing worlds to avoid overlaps.
BASE_ID = 0x534D4F00  # replace with a real hex or decimal number

item_table: dict[str, ItemData] = {
    "Cascade Kingdom Moon": ItemData(BASE_ID + 0, ItemClassification.progression_skip_balancing),
    "Sand Kingdom Moon": ItemData(BASE_ID + 1, ItemClassification.progression_skip_balancing),
    "Lake Kingdom Moon": ItemData(BASE_ID + 2, ItemClassification.progression_skip_balancing),
    "Wooded Kingdom Moon": ItemData(BASE_ID + 3, ItemClassification.progression_skip_balancing),
    "Cloud Kingdom Moon": ItemData(BASE_ID + 4, ItemClassification.progression_skip_balancing),
    "Lost Kingdom Moon": ItemData(BASE_ID + 5, ItemClassification.progression_skip_balancing),
    "Metro Kingdom Moon": ItemData(BASE_ID + 6, ItemClassification.progression_skip_balancing),
    "Snow Kingdom Moon": ItemData(BASE_ID + 7, ItemClassification.progression_skip_balancing),
    "Seaside Kingdom Moon": ItemData(BASE_ID + 8, ItemClassification.progression_skip_balancing),
    "Luncheon Kingdom Moon": ItemData(BASE_ID + 9, ItemClassification.progression_skip_balancing),
    "Ruined Kingdom Moon": ItemData(BASE_ID + 10, ItemClassification.progression_skip_balancing),
    "Bowser's Kingdom Moon": ItemData(BASE_ID + 11, ItemClassification.progression_skip_balancing),
    "Moon Kingdom Moon": ItemData(BASE_ID + 12, ItemClassification.progression_skip_balancing),
    #
    "Jump": ItemData(BASE_ID + 13, ItemClassification.progression),
    "Camera Control": ItemData(BASE_ID + 14, ItemClassification.progression),
    "Long Jump": ItemData(BASE_ID + 15, ItemClassification.progression),
    "Triple Jump": ItemData(BASE_ID + 16, ItemClassification.progression),
    "Backflip": ItemData(BASE_ID + 17, ItemClassification.progression),
    "Side Somersault": ItemData(BASE_ID + 18, ItemClassification.progression),
    "Wall Jump": ItemData(BASE_ID + 19, ItemClassification.progression),
    "Crouch": ItemData(BASE_ID + 20, ItemClassification.progression),
    "Roll": ItemData(BASE_ID + 21, ItemClassification.progression),
    "Dive": ItemData(BASE_ID + 22, ItemClassification.progression),
    "Ground Pound": ItemData(BASE_ID + 23, ItemClassification.progression),
    "Ground Pound Jump": ItemData(BASE_ID + 24, ItemClassification.progression),
    "Throw Cappy": ItemData(BASE_ID + 25, ItemClassification.progression),
    "Capture": ItemData(BASE_ID + 26, ItemClassification.progression),
    "Spin Throw": ItemData(BASE_ID + 27, ItemClassification.progression),
    "Hat Jump": ItemData(BASE_ID + 28, ItemClassification.progression),
    # Filler items
    "Heart": ItemData(BASE_ID + 29, ItemClassification.filler),
    "Life Up Heart": ItemData(BASE_ID + 30, ItemClassification.filler),
    "Coin": ItemData(BASE_ID + 31, ItemClassification.filler),

    # Trap items
    "Damage": ItemData(BASE_ID + 32, ItemClassification.trap),
    "Death": ItemData(BASE_ID + 33, ItemClassification.trap),
}

# Optional: group items for hint convenience
item_groups: dict[str, set[str]] = {
    "Moons": {
        "Cascade Kingdom Moon",
        "Sand Kingdom Moon",
        "Lake Kingdom Moon",
        "Wooded Kingdom Moon",
        "Cloud Kingdom Moon",
        "Lost Kingdom Moon",
        "Metro Kingdom Moon",
        "Snow Kingdom Moon",
        "Seaside Kingdom Moon",
        "Luncheon Kingdom Moon",
        "Ruined Kingdom Moon",
        "Bowser's Kingdom Moon",
        "Moon Kingdom Moon",
    },
    "Abilities": {
        "Jump",
        "Camera Control",
        "Long Jump",
        "Triple Jump",
        "Backflip",
        "Side Somersault",
        "Wall Jump",
        "Crouch",
        "Roll",
        "Dive",
        "Ground Pound",
        "Ground Pound Jump",
        "Throw Cappy",
        "Capture",
        "Spin Throw",
        "Hat Jump",
    },
    "Filler": {
        "Heart",
        "Life Up Heart",
        "Coin",
    },
    "Traps": {
        "Damage",
        "Death",
    },
}
