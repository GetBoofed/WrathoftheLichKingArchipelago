from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item
from BaseClasses import ItemClassification as IC

if TYPE_CHECKING:
    from .world import WorldofWarcraftWorld

class WorldofWarcraftItem(Item):
    game = "World of Warcraft WotLK"

ITEM_NAME_TO_ID = {
    "Utgarde Keep Unlock"                   :1,
    "The Nexus Unlock"                      :2,
    "Azjol-Nerub Unlock"                    :3,
    "Ahn'Kahet: The Old Kingdom Unlock"     :4,
    "Drak'Tharon Keep Unlock"               :5,
    "Violet Hold Unlock"                    :6,
    "Gundrak Unlock"                        :7,
    "Halls of Stone Unlock"                 :8,
    "The Culling of Stratholme Unlock"      :9,
    "The Oculus Unlock"                     :10,
    "Utgarde Pinnacle Unlock"               :11,
    "Halls of Lightning Unlock"             :12,
    "Forge of Souls Unlock"                 :13,
    "Trial of the Champion Unlock"          :14,
    "Pit of Saron Unlock"                   :15,
    "Halls of Reflection Unlock"            :16,
    "Lich King's Lost Sock"                 :17,
    "Dungeon Completion"                    :18,
    "Victory Over the Lich King"            :19,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Utgarde Keep Unlock"                   :IC.progression,
    "The Nexus Unlock"                      :IC.progression,
    "Azjol-Nerub Unlock"                    :IC.progression,
    "Ahn'Kahet: The Old Kingdom Unlock"     :IC.progression,
    "Drak'Tharon Keep Unlock"               :IC.progression,
    "Violet Hold Unlock"                    :IC.progression,
    "Gundrak Unlock"                        :IC.progression,
    "Halls of Stone Unlock"                 :IC.progression,
    "The Culling of Stratholme Unlock"      :IC.progression,
    "The Oculus Unlock"                     :IC.progression,
    "Utgarde Pinnacle Unlock"               :IC.progression,
    "Halls of Lightning Unlock"             :IC.progression,
    "Forge of Souls Unlock"                 :IC.progression,
    "Trial of the Champion Unlock"          :IC.progression,
    "Pit of Saron Unlock"                   :IC.progression,
    "Halls of Reflection Unlock"            :IC.progression,
    "Lich King's Lost Sock"                 :IC.filler,
    "Dungeon Completion"                    :IC.progression_skip_balancing,
    "Victory Over the Lich King"            :IC.progression_skip_balancing,
}

items_to_create = [
    "Utgarde Keep Unlock",
    "The Nexus Unlock",
    "Azjol-Nerub Unlock",
    "Ahn'Kahet: The Old Kingdom Unlock",
    "Drak'Tharon Keep Unlock",
    "Violet Hold Unlock",
    "Gundrak Unlock",
    "Halls of Stone Unlock",
    "The Culling of Stratholme Unlock",
    "The Oculus Unlock",
    "Utgarde Pinnacle Unlock",
    "Halls of Lightning Unlock",
    "Forge of Souls Unlock",
    "Trial of the Champion Unlock",
    "Pit of Saron Unlock",
    "Halls of Reflection Unlock"
]

def get_random_filler_item_name(world: WorldofWarcraftWorld) -> str:
    return "Lich King's Lost Sock"

def create_item_with_correct_classification(world: WorldofWarcraftWorld, name: str) -> WorldofWarcraftItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]
    return WorldofWarcraftItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: WorldofWarcraftWorld) -> None:
    for location in world.get_locations():
        if location.name.endswith("Completion"):
            location.place_locked_item(world.create_item("Dungeon Completion"))

    location = "Heroic Halls of Reflection"
    if world.options.hard_mode:
        location = "We're Not Retreating; We're Advancing in a Different Direction."
    world.get_location(location).place_locked_item(world.create_item("Victory Over the Lich King"))

    itempool: list[Item] = []

    starting_unlock = world.starting_dungeon.replace("Heroic ", "") + " Unlock"
    world.multiworld.push_precollected(world.create_item(starting_unlock))

    for item in items_to_create:
        if item == starting_unlock:
            continue
        itempool += [world.create_item(item)]

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool
