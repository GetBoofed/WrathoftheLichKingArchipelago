from __future__ import annotations

from typing import TYPE_CHECKING
from BaseClasses import CollectionState

from worlds.generic.Rules import add_rule, set_rule

from .locations import dungeon_to_achievement_table
from .items import items_to_create as dungeon_unlocks

if TYPE_CHECKING:
    from .world import WorldofWarcraftWorld

def set_all_rules(world: WorldofWarcraftWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: WorldofWarcraftWorld) -> None:
    is_ut = getattr(world.multiworld, "generation_is_fake", False)
    if is_ut:
        return
    
    player = world.player
    required = world.options.required_dungeons.value

    add_rule(world.get_entrance("Progression to Late"),
             lambda state, required=required:
                state.has("Dungeon Completion", player, required-3))
    add_rule(world.get_entrance("Late to Final"),
             lambda state, required=required:
                state.has("Dungeon Completion", player, required-1))

def set_all_location_rules(world: WorldofWarcraftWorld) -> None:
    def _unlock_for_dungeon(dungeon_name: str) -> str:
        return dungeon_name.replace("Heroic ", "") + " Unlock"

    player = world.player
    hard_mode = world.options.hard_mode

    for dungeon_name, achievements in dungeon_to_achievement_table.items():
        unlock = _unlock_for_dungeon(dungeon_name)
        set_rule(world.get_location(dungeon_name), lambda state, u=unlock: state.has(u, player))
        set_rule(world.get_location(dungeon_name + " Completion"), lambda state, u=unlock: state.has(u, player))
        if hard_mode:
            for achievement in achievements:
                set_rule(world.get_location(achievement), lambda state, u=unlock: state.has(u, player))

    dungeon_name = "Heroic Forge of Souls"
    fos_unlock = _unlock_for_dungeon(dungeon_name)
    set_rule(world.get_location(dungeon_name), lambda state: state.has(fos_unlock, player))
    set_rule(world.get_location(dungeon_name + " Completion"), lambda state: state.has(fos_unlock, player))

    dungeon_name = "Heroic Pit of Saron"
    pos_unlock = _unlock_for_dungeon(dungeon_name)
    set_rule(world.get_location(dungeon_name), lambda state: state.has_all((fos_unlock, pos_unlock), player))
    set_rule(world.get_location(dungeon_name + " Completion"), lambda state: state.has_all((fos_unlock, pos_unlock), player))

    if hard_mode:
        for loc_name in ("Soul Power", "Three Faced"):
            set_rule(world.get_location(loc_name), lambda state: state.has(fos_unlock, player))
        for loc_name in ("Doesn't Go to Eleven", "Don't Look Up"):
            set_rule(world.get_location(loc_name), lambda state: state.has_all((fos_unlock, pos_unlock), player))

    hor_unlock = "Halls of Reflection Unlock"
    final_loc = ("We're Not Retreating; We're Advancing in a Different Direction." if hard_mode else "Heroic Halls of Reflection")

    set_rule(world.get_location(final_loc), lambda state: state.has_all((hor_unlock, fos_unlock, pos_unlock), player))
    set_rule(world.get_location("Heroic Halls of Reflection Completion"), lambda state: state.has_all((hor_unlock,fos_unlock, pos_unlock), player))

def set_completion_condition(world: WorldofWarcraftWorld) -> None:
    is_ut = getattr(world.multiworld, "generation_is_fake", False)

    if is_ut:
        world.multiworld.completion_condition[world.player] = lambda state:(
            state.has_all(["Forge of Souls Unlock", "Pit of Saron Unlock", "Halls of Reflection Unlock"], world.player) and
            state.has_from_list(dungeon_unlocks, world.player, world.options.required_dungeons.value))
    else:
        world.multiworld.completion_condition[world.player] = lambda state:(
            state.has("Victory Over the Lich King", world.player) and
            state.has("Dungeon Completion", world.player, world.options.required_dungeons.value))
