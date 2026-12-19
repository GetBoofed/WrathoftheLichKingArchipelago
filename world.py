from collections.abc import Mapping
from typing import Any, Optional

from worlds.AutoWorld import World
from Options import Option

from . import items, locations, regions, rules, web_world
from . import options as wow_options


class WorldofWarcraftWorld(World):
    game = "World of Warcraft WotLK"
    web = web_world.WorldofWarcraftWeb()
    options_dataclass = wow_options.WoWOptions
    options : wow_options.WoWOptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Starting Dungeon"

    starting_dungeon: str = ""
    ut_can_gen_without_yaml = True

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.WorldofWarcraftItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return {
            "starting_dungeon": self.starting_dungeon,
            "options": self.options.as_dict("hard_mode", "required_dungeons", "death_link")
        }

#Universal Tracker support
    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        return slot_data

    def generate_early(self) -> None:
        re_gen_passthrough = getattr(self.multiworld, "re_gen_passthrough", {})
        if re_gen_passthrough and self.game in re_gen_passthrough:
            slot_data: dict[str, Any] = re_gen_passthrough[self.game]

            slot_options: dict[str, Any] = slot_data.get("options", {})
            for key, value in slot_options.items():
                opt: Optional[Option] = getattr(self.options, key, None)
                if opt is not None:
                    setattr(self.options, key, opt.from_any(value))
