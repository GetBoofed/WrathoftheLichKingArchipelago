from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

if TYPE_CHECKING:
    from .world import WorldofWarcraftWorld

class WorldofWarcraftLocation(Location):
    game = "World of Warcraft WotLK"

dungeon_loc = [
    "Heroic Utgarde Keep",
    "Heroic The Nexus",
    "Heroic Azjol-Nerub",
    "Heroic Ahn'Kahet: The Old Kingdom",
    "Heroic Drak'Tharon Keep",
    "Heroic Violet Hold",
    "Heroic Gundrak",
    "Heroic Halls of Stone",
    "Heroic The Culling of Stratholme",
    "Heroic The Oculus",
    "Heroic Utgarde Pinnacle",
    "Heroic Halls of Lightning",
    "Heroic Trial of the Champion",
]

dungeon_to_achievement_table : dict[str, list[str]] = {
    "Heroic Utgarde Keep"               :["On The Rocks"],
    "Heroic The Nexus"                  :["Split Personality", "Chaos Theory", "Intense Cold"],
    "Heroic Azjol-Nerub"                :["Watch Him Die", "Hadronox Denied", "Gotta Go!"],
    "Heroic Ahn'Kahet: The Old Kingdom" :["Respect Your Elders", "Volazj's Quick Demise", "Volunteer Work"],
    "Heroic Drak'Tharon Keep"           :["Consumption Junction", "Oh Novos!", "Better Off Dred"],
    "Heroic Violet Hold"                :["A Void Dance", "Dehydration", "Defenseless", "Lockdown!"],
    "Heroic Gundrak"                    :["Snakes. Why'd It Have To Be Snakes?", "Less-rabi", "Share The Love", "What the Eck?"],
    "Heroic Halls of Stone"             :["Good Grief", "Brann Spankin' New", "Abuse the Ooze"],
    "Heroic The Culling of Stratholme"  :["Zombiefest!", "The Culling of Time"],
    "Heroic The Oculus"                 :["Amber Void", "Emerald Void", "Ruby Void", "Experienced Drake Rider", "Make It Count"],
    "Heroic Utgarde Pinnacle"           :["The Incredible Hulk", "Lodi Dodi We Loves the Skadi", "My Girl Loves to Skadi All the Time", "King's Bane"],
    "Heroic Halls of Lightning"         :["Lightning Struck", "Shatter Resistant", "Timely Death"],
    "Heroic Trial of the Champion"      :["Argent Confessor", "The Faceroller", "I've Had Worse"],
}

LOCATION_NAME_TO_ID : dict[str, int] = {
    "Heroic Utgarde Keep"                   :1,
    "Heroic The Nexus"                      :2,
    "Heroic Azjol-Nerub"                    :3,
    "Heroic Ahn'Kahet: The Old Kingdom"     :4,
    "Heroic Drak'Tharon Keep"               :5,
    "Heroic Violet Hold"                    :6,
    "Heroic Gundrak"                        :7,
    "Heroic Halls of Stone"                 :8,
    "Heroic The Culling of Stratholme"      :9,
    "Heroic The Oculus"                     :10,
    "Heroic Utgarde Pinnacle"               :11,
    "Heroic Halls of Lightning"             :12,
    "Heroic Forge of Souls"                 :13,
    "Heroic Trial of the Champion"          :14,
    "Heroic Pit of Saron"                   :15,

    "On The Rocks"                          :16,
    "Split Personality"                     :17,
    "Intense Cold"                          :18,
    "Chaos Theory"                          :19,
    "Watch Him Die"                         :20,
    "Hadronox Denied"                       :21,
    "Gotta Go!"                             :22,
    "Volazj's Quick Demise"                 :23,
    "Respect Your Elders"                   :24,
    "Volunteer Work"                        :25,
    "Consumption Junction"                  :26,
    "Better Off Dred"                       :27,
    "Oh Novos!"                             :28,
    "Defenseless"                           :29,
    "Lockdown!"                             :30,
    "Dehydration"                           :31,
    "A Void Dance"                          :32,
    "What the Eck?"                         :33,
    "Share The Love"                        :34,
    "Less-rabi"                             :35,
    "Snakes. Why'd It Have To Be Snakes?"   :36,
    "Good Grief"                            :37,
    "Abuse the Ooze"                        :38,
    "Brann Spankin' New"                    :39,
    "Timely Death"                          :40,
    "Lightning Struck"                      :41,
    "Shatter Resistant"                     :42,
    "The Culling of Time"                   :43,
    "Zombiefest!"                           :44,
    "The Incredible Hulk"                   :45,
    "Lodi Dodi We Loves the Skadi"          :46,
    "My Girl Loves to Skadi All the Time"   :47,
    "King's Bane"                           :48,
    "Experienced Drake Rider"               :49,
    "Make It Count"                         :50,
    "Ruby Void"                             :51,
    "Emerald Void"                          :52,
    "Amber Void"                            :53,
    "Argent Confessor"                      :54,
    "The Faceroller"                        :55,
    "I've Had Worse"                        :56,
    "Soul Power"                            :57,
    "Three Faced"                           :58,
    "Doesn't Go to Eleven"                  :59,
    "Don't Look Up"                         :60,

    "Heroic Utgarde Keep Completion"                :61,
    "Heroic The Nexus Completion"                   :62,
    "Heroic Azjol-Nerub Completion"                 :63,
    "Heroic Ahn'Kahet: The Old Kingdom Completion"  :64,
    "Heroic Drak'Tharon Keep Completion"            :65,
    "Heroic Violet Hold Completion"                 :66,
    "Heroic Gundrak Completion"                     :67,
    "Heroic Halls of Stone Completion"              :68,
    "Heroic The Culling of Stratholme Completion"   :69,
    "Heroic The Oculus Completion"                  :70,
    "Heroic Utgarde Pinnacle Completion"            :71,
    "Heroic Halls of Lightning Completion"          :72,
    "Heroic Forge of Souls Completion"              :73,
    "Heroic Trial of the Champion Completion"       :74,
    "Heroic Pit of Saron Completion"                :75,
    "Heroic Halls of Reflection Completion"         :76,

    "Heroic Halls of Reflection"                                        :100,
    "We're Not Retreating; We're Advancing in a Different Direction."   :101,
}

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_all_locations(world: WorldofWarcraftWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: WorldofWarcraftWorld) -> None:
    hard_mode = world.options.hard_mode
    start = world.get_region("Starting Dungeon")
    prog = world.get_region("Progression Dungeons")
    late = world.get_region("Late Dungeons")
    final = world.get_region("Final Dungeon")
    all_dungeons : list[str] = dungeon_loc.copy()

    #randomize first dungeon
    world.random.shuffle(all_dungeons)
    first_dungeon = all_dungeons.pop(0)
    world.starting_dungeon = first_dungeon
    start.add_locations(get_location_names_with_ids([first_dungeon, f"{first_dungeon} Completion"]), WorldofWarcraftLocation)
    if hard_mode:
        start.add_locations(get_location_names_with_ids(dungeon_to_achievement_table[first_dungeon]), WorldofWarcraftLocation)

    #randomize remaining dungeons
    all_dungeons_completion = [f"{dungeon} Completion" for dungeon in all_dungeons]
    prog.add_locations(get_location_names_with_ids(all_dungeons), WorldofWarcraftLocation)
    prog.add_locations(get_location_names_with_ids(all_dungeons_completion), WorldofWarcraftLocation)
    if hard_mode:
        for dungeon in all_dungeons:
            prog.add_locations(get_location_names_with_ids(dungeon_to_achievement_table[dungeon]), WorldofWarcraftLocation)

    # these are forced to always be late as base game WoW will only let you complete these in this order: Forge of Souls -> Pit of Saron -> Halls of Reflection.
    late_locs = ["Heroic Forge of Souls", "Heroic Pit of Saron", "Heroic Forge of Souls Completion", "Heroic Pit of Saron Completion"]
    if hard_mode:
        late_locs += ["Soul Power", "Three Faced", "Doesn't Go to Eleven", "Don't Look Up"]
    late.add_locations(get_location_names_with_ids(late_locs), WorldofWarcraftLocation)

    final_locs = ["Heroic Halls of Reflection Completion"]

    if hard_mode:
        final_locs.append("We're Not Retreating; We're Advancing in a Different Direction.")
    else:
        final_locs.append("Heroic Halls of Reflection")

    final.add_locations(get_location_names_with_ids(final_locs), WorldofWarcraftLocation)

def create_events(world: WorldofWarcraftWorld) -> None:
    pass
