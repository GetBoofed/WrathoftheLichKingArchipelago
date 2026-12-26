# World of Warcraft WotLK

An early stage AP world.

This is a heroic dungeon randomizer for WoW WotLK. You will start with a random dungeon unlocked. Each dungeon completion achievement, and optionally, hard mode achievements are check locations. New dungeon unlocks are items in the multiworld. Your goal objective is to complete a player specified number of dungeons and escape the Lich King in Halls of Reflection.

**The setup for this is game can be difficult and long, make sure you have knowledge on git cloning and building an app from source.**

## Options

### Hard Mode
Turning this option on will include all the "Hard Mode" achievements in the location pool. Some of these achievements require multiple trips to the same dungeon. Heroic weekly lockout can be avoided with the `.instance unbind all` GM command on AzerothCore servers.

### Required Dungeons
The number of dungeons completions required to win, even if you finish Halls of Reflection early. This must be atleast 4 because your starting dungeon and base game WoW requires you to complete Forge of Souls -> Pit of Saron -> Halls of Reflection in that order. The lockout is the quests, not the dungeons themselves, so make sure to pickup the starting quest "Inside the Frozen Citadel" in Dalaran first. Solo games without hard mode active will pretty much always roll all 16 dungeons in logic regardless of this setting.

### Deathlink

Deathlink is functional! Which ever character uses the `.archi start` command is the one who sends deaths when they die, anyone else in the party is safe (for now). Recieving deathlinks on the other hand, kills your entire group.


## Required Software

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases/latest)
- A World of Warcraft WotLK client
- [AzerothCore](https://www.azerothcore.org/)
- [Playerbots](https://www.azerothcore.org/catalogue.html#/details/646926161) (needs a [custom fork](https://github.com/mod-playerbots/azerothcore-wotlk/tree/Playerbot) of AzerothCore), [Autobalance](https://www.azerothcore.org/catalogue.html#/details/76854669), or 4 friends
- [Archipelago AzerothCore Module](https://github.com/GetBoofed/mod-archipelago) - This is tested to work with both normal and PlayerBot AzerothCore
- Optionally [Universal Tracker](https://github.com/FarisTheAncient/Archipelago/releases/latest) for tracker support in the AP client

## Installation

1. Follow the install and build instructions for AzerothCore and any modules you go with, including my [AP module](https://github.com/GetBoofed/mod-archipelago). Edit your config files as needed, see Important Notes below.
2. Grab the APWorld from [releases](https://github.com/GetBoofed/WrathoftheLichKingArchipelago/releases/latest), and install it with the "Install APWorld" option in the Archipelago Launcher.
3. Open the new World of Warcraft WotLK Client in the AP Launcher. If it doesn't show up after install, restart the AP Launcher.
4. Start your AzerothCore server. You should see both the server and the AP client report a successful connection.
5. Get on a level 80 character, either a fresh one or one that has had its achievements reset. Use the `.archi start` command in-game to start sending and recieving checks. 
6. If you have the Universal Tracker AP World installed, a tracker tab will automatically be added to the client.

## Important Notes

Azerothcore by default only allows you to enter 5 instances per hour, this can be changed in the worldserver.conf file. `AccountInstancesPerHour = 5` change this to about 50.

Instead of waiting a week for your heroic dungeon lockout to expire, you can use the GM command `.instance unbind all` in-game to clear them and get right back to those checks.

If you use Playerbots, they are very dependent on you to lead them. To remedy this, you can use the [Dungeon Clear](https://www.azerothcore.org/catalogue.html#/details/1252795216) module to make them much smarter and path on their own.

## AI Disclosure

No AI tools were used in the creation of this AP World. I used mostly the core AP Worlds and some custom ones for figuring out how to do things, so there may be some unintentionally copied AI code I guess.
