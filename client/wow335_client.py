import asyncio
import sys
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
    from .data import ACHIEVEMENT_ID_TO_LOCATION_ID

    tags = {"AP"}
    command_processor = WoWWotLKCommandProcessor
    game = "World of Warcraft WotLK"
    items_handling = 0b111
    finished_game = False
    hard_mode = False
    required_dungeons = 8
    death_link_active = False
    goal_location_checked = False
    dungeon_completions = 0

    def send_message_to_console(self, message):
        self.command_processor.output(message)

    async def check_achievement_id(self, ach_id):
        ach_id = int(ach_id)
        await self.check_locations(self.ACHIEVEMENT_ID_TO_LOCATION_ID.get(ach_id))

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

    def refresh_gui(self):
        Clock.schedule_once(lambda dt: self.ui.disable_buttons())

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

    def on_package(self, cmd, args):
        super().on_package(cmd, args)

        if cmd == "ReceivedItems":
            items:list = args["items"]
            for _item in items:
                pass
                #TODO send items to WoW when connection to game is implemented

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
        if self.server_task:
            await self.server_task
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
