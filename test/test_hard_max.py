from .bases import WorldofWarcraftTestBase


class TestHardMode(WorldofWarcraftTestBase):
    options = {
        "hard_mode": True,
        "required_dungeons": 16,
    }
