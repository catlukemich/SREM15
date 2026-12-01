import pygame

from .modes.mode import Mode


class ModeManager():

    def __init__(self) -> None:
        self.current_mode : Mode | None = None

    def setMode(self, mode : Mode):
        if self.current_mode:
            self.current_mode.disable()
        self.current_mode = mode
        if self.current_mode:
            self.current_mode.enable()

    def onloop(self, events : list[pygame.Event]):
        if self.current_mode:
            consumed = self.current_mode.onloop(events)
            return consumed
        else:
            return False