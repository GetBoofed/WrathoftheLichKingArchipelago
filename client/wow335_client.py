import asyncio
import random
import sys
import time
from argparse import Namespace

from kvui import GameManager #the client will not open if this isn't here, even if unused ¯\_(ツ)_/¯
from kivy.clock import Clock

from CommonClient import ClientCommandProcessor, gui_enabled, server_loop
from NetUtils import ClientStatus
from Utils import async_start

tracker_loaded = False
try:
    from worlds.tracker.TrackerClient import TrackerGameContext as SuperContext
    tracker_loaded = True
except ModuleNotFoundError:
    from CommonClient import CommonContext as SuperContext


class WoWWotLKCommandProcessor(ClientCommandProcessor):

    def _cmd_deathlink(self):
        """Toggles death link for this client"""
        self.ctx.death_link_active = not self.ctx.death_link_active
        async_start(self.ctx.update_death_link(self.ctx.death_link_active), "set_deathlink")
        self.output(f"Death link has been {"enabled" if self.ctx.death_link_active else "disabled"}")
        

class WoWWotLKContext(SuperContext):
    from .data import ACHIEVEMENT_ID_TO_LOCATION_ID, DEATHLINK_MESSAGES

    tags = {"AP"}
    command_processor = WoWWotLKCommandProcessor
    game = "World of Warcraft WotLK"
    items_handling = 0b111
    game_comm_task = None
    comm_server = None
    writer = None
    reader = None
    message_queue = asyncio.Queue()

    finished_game = False
    hard_mode = False
    required_dungeons = 8
    death_link_active = False
    goal_location_checked = False
    dungeon_completions = 0

    DEATHLINK_ID = 999
    VICTORY_ID = 1000

    def send_message_to_console(self, message):
        self.command_processor(self).output(message)

    async def check_achievement_id(self, ach_id):
        ach_id = int(ach_id)
        if ach_id == self.DEATHLINK_ID and self.death_link_active:
            text: str = random.choice(self.DEATHLINK_MESSAGES)
            await self.send_death(text.format(self.player_names[self.slot]))
            return
        if ach_id in self.ACHIEVEMENT_ID_TO_LOCATION_ID:
            await self.check_locations(self.ACHIEVEMENT_ID_TO_LOCATION_ID[ach_id])

    async def check_victory(self):
        if self.finished_game:
            return

        self.dungeon_completions = 0
        for item in self.items_received:
            if item.item==18:
                self.dungeon_completions += 1
            elif item.item==19:
                self.goal_location_checked = True

        if self.goal_location_checked and self.dungeon_completions >= self.required_dungeons:
            self.finished_game = True
            await self.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
            await self.message_queue.put(str(self.VICTORY_ID)+"\n")

    def refresh_gui(self):
        Clock.schedule_once(lambda dt: self.ui.disable_buttons())

    async def game_comm(self):
        self.comm_server = await asyncio.start_server(self.handle_comm_client, "0.0.0.0", 9876)

        async with self.comm_server:
            await self.comm_server.serve_forever()

    async def handle_comm_client(self, reader, writer):
        self.send_message_to_console("Azerothcore server has connected to this client.")
        self.writer = writer
        self.reader = reader
        message_task = asyncio.create_task(self.wait_for_message())
        queue_task = asyncio.create_task(self.wait_for_queue())
        try:
            done, pending = await asyncio.wait([message_task, queue_task], return_when=asyncio.FIRST_COMPLETED)
            for task in done:
                task.result()
        finally:
            message_task.cancel()
            queue_task.cancel()
            await asyncio.gather(message_task, queue_task)
            writer.close()
            await writer.wait_closed()

    async def wait_for_message(self):
        while True:
            message = await self.reader.readline()
            if not message:
                break
            await self.check_achievement_id(message.decode().strip())

    async def wait_for_queue(self):
        while True:
            message = await self.message_queue.get()
            self.writer.write(message.encode())
            await self.writer.drain()

    def handle_slot_data(self, cmd, args):
        slot_data = args["slot_data"]
        slot_options = slot_data["options"]

        if "death_link" in slot_options:
            self.death_link_active = True if slot_options["death_link"] == 1 else False
            async_start(self.update_death_link(self.death_link_active), "set_deathlink")

        if "hard_mode" in slot_options:
            self.hard_mode = True if slot_options["hard_mode"] == 1 else False

        if "required_dungeons" in slot_options:
            self.required_dungeons = slot_options["required_dungeons"]

    def on_deathlink(self, data):
        self.last_death_link = max(data["time"], self.last_death_link)
        text = data.get("cause", "")
        if text:
            self.send_message_to_console(text)
        else:
            self.send_message_to_console(f"This death brought to you by {data['source']}")

        self.message_queue.put_nowait(str(self.DEATHLINK_ID) + "\n")

    async def send_death(self, death_text: str = ""):
            if self.server and self.server.socket:
                self.send_message_to_console(death_text)
                self.last_death_link = time.time()
                await self.send_msgs([{
                    "cmd": "Bounce", "tags": ["DeathLink"],
                    "data": {
                        "time": self.last_death_link,
                        "source": self.player_names[self.slot],
                        "cause": death_text
                    }
                }])

    def on_package(self, cmd, args):
        super().on_package(cmd, args)

        if cmd == "ReceivedItems":
            items:list = args["items"]
            for item in items:
                if int(item.item) <= 16:
                    message = str(item.item) + "\n"
                    self.message_queue.put_nowait(message)

            async_start(self.check_victory())

        if cmd == "Connected":
            self.handle_slot_data(cmd, args)

        self.refresh_gui()

    def make_gui(self):
        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.button import Button
        from kivy.uix.gridlayout import GridLayout
        from kivy.uix.label import Label
        from kivy.uix.scrollview import ScrollView

        from .data import SECTIONS, location_id_to_achievement_id

        ui = super().make_gui()

        class WoWWotLKTextManager(ui):
            base_title = "World of Warcraft WotLK Text Client"

            def __init__(self, ctx):
                super().__init__(ctx)

                self.check_buttons = {}

            def build(self):
                root = super().build()

                scroll = ScrollView(do_scroll_x=False, do_scroll_y=True)

                #this is ugly and sucks but im stoopid so idk
                grid = GridLayout(cols=2, spacing=10, size_hint_y=None)
                grid.bind(minimum_height=grid.setter("height"))

                for section_name, locations in SECTIONS.items():
                    section = BoxLayout(
                        orientation="vertical",
                        size_hint_y=None
                    )
                    section.bind(minimum_height=section.setter("height"))

                    label = Label(text=section_name, height=30, size_hint_y=None)
                    section.add_widget(label)

                    for location in locations:
                        name = self.ctx.location_names.lookup_in_game(location)

                        button = Button(text=name, text_size=(300,None), halign="center", height=50, size_hint_y=None)
                        button.bind(on_release=lambda instance, loc=location: self.loc_id_to_ach_id(loc))

                        self.check_buttons[location] = button
                        section.add_widget(button)

                    grid.add_widget(section)

                scroll.add_widget(grid)

                self.add_client_tab("Checks", scroll)

                self.disable_buttons()

                return root

            def loc_id_to_ach_id(self, loc_id):
                ach_id = location_id_to_achievement_id.get(loc_id)

                async_start(self.ctx.check_achievement_id(ach_id), "check")

            def disable_buttons(self):
                checked = self.ctx.checked_locations

                for loc_id, button in self.check_buttons.items():
                    button.disabled = loc_id in checked

        return WoWWotLKTextManager

    async def shutdown(self):
        self.server_address = ""
        self.username = None
        self.password = None
        self.cancel_autoreconnect()
        if self.server and not self.server.socket.closed:
            await self.server.socket.close()
        if self.writer:
            self.writer.close()
        if self.reader:
            self.reader.close()
        if self.comm_server:
            self.comm_server.close()
            await self.comm_server.wait_closed()
        if self.server_task:
            await self.server_task
        if self.game_comm_task:
            await self.game_comm_task.cancel()
        while self.input_requests > 0:
            self.input_queue.put_nowait(None)
            self.input_requests -= 1
        self.keep_alive_task.cancel()
        if self.ui_task:
            await self.ui_task
        if self.input_task:
            self.input_task.cancel()

    async def server_auth(self, password_requested: bool = False) -> None:
        if password_requested and not self.password:
            await super().server_auth(password_requested)
        await self.get_username()
        await self.send_connect(game=self.game)


async def main(args: Namespace) -> None:
    ctx = WoWWotLKContext(args.connect, args.password)
    ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
    ctx.game_comm_task = asyncio.create_task(ctx.game_comm(), name="game comm")

    if tracker_loaded:
        ctx.run_generator()
    if gui_enabled:
        ctx.run_gui()

    ctx.run_cli()

    await ctx.exit_event.wait()
    await ctx.shutdown()


def launch(*args: str) -> None:
    from .launch import launch_wow335_client

    launch_wow335_client(*args)


if __name__ == "__main__":
    launch(*sys.argv[1:])
