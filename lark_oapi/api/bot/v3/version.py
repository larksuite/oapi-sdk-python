from .resource import *


class V3(object):
    def __init__(self, config: Config) -> None:
        self.bot_menu: BotMenu = BotMenu(config)
