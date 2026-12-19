from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

from .options import option_groups, option_presets


class WorldofWarcraftWeb(WebWorld):
    game = "World of Warcraft WotLK"
    theme = "stone"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the World of Warcraft: WotLK randomizer connected to an Archipelago Multiworld",
        "English",
        "setup_en.md",
        "setup/en",
        ["GetBoofed"]
    )

    tutorials = [setup_en]
    option_groups = option_groups
    options_presets = option_presets
