from worlds.LauncherComponents import Component, Type, components, launch


def run_client(*args: str) -> None:

    from .client.launch import launch_wow335_client

    launch(launch_wow335_client, name="World of Warcraft WotLK Client", args=args)

components.append(
    Component(
        "World of Warcraft WotLK Client",
        func=run_client,
        game_name="World of Warcraft WotLK",
        component_type=Type.CLIENT,
        supports_uri=True,
    )
)
