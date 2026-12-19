from dataclasses import dataclass

from Options import DeathLink, OptionGroup, PerGameCommonOptions, Range, Toggle


class HardMode(Toggle):
    """
    Include hard mode achievements for all dungeons, such as timed boss kills and special tactics.
    Changes your win condition to "We're Not Retreating; We're Advancing in a Different Direction." in Heroic Halls of Reflection.
    """
    display_name = "Include Hard Mode"

class RequiredDungeons(Range):
    """
        Number of dungeon completions required to win, even if you finish Halls of Reflection early.
        This does not remove any dungeons from the location pool.
        Generating a solo game while not including hard mode will almost always require all 16 dungeons, regardless of this setting.
    """
    display_name = "Dungeon Amount"
    range_start = 4
    range_end = 16
    default = 8

@dataclass
class WoWOptions(PerGameCommonOptions):
    death_link: DeathLink
    hard_mode: HardMode
    required_dungeons: RequiredDungeons

option_groups = [
    OptionGroup(
        "Gameplay Options",
        [HardMode, RequiredDungeons],
    ),
]

option_presets = {
    "normal" : {
        "death_link": False,
        "hard_mode": False,
        "required_dungeons": 8,
    },
    "hard" : {
        "deathlink": False,
        "hard_mode": True,
        "required_dungeons": 8
    },
    "marathon" : {
        "Deathlink": False,
        "hard_mode": True,
        "required_dungeons": 16
    }
}
