from test.bases import WorldTestBase

from ..world import WorldofWarcraftWorld


class WorldofWarcraftTestBase(WorldTestBase):
    game = "World of Warcraft WotLK"
    world: WorldofWarcraftWorld
