from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import WorldofWarcraftWorld

def create_and_connect_regions(world: WorldofWarcraftWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: WorldofWarcraftWorld) -> None:
    starting_dungeon = Region("Starting Dungeon", world.player, world.multiworld)
    progression_dungeons = Region("Progression Dungeons", world.player, world.multiworld)
    late_dungeons = Region("Late Dungeons", world.player, world.multiworld)
    final_dungeon = Region("Final Dungeon", world.player, world.multiworld)

    regions : list[Region] = [starting_dungeon, progression_dungeons, late_dungeons, final_dungeon]

    world.multiworld.regions += regions

def connect_regions(world: WorldofWarcraftWorld) -> None:
    start = world.get_region("Starting Dungeon")
    prog = world.get_region("Progression Dungeons")
    late = world.get_region("Late Dungeons")
    final = world.get_region("Final Dungeon")

    start.connect(prog, "Start to Progression")
    prog.connect(late, "Progression to Late")
    late.connect(final, "Late to Final")
