from pygame import Event
import pygame


from .mode import Mode


class SelectionMode(Mode):

    def __init__(self, game) -> None:
        super().__init__(game)

    def enable(self):
        return super().enable()

    def disable(self):
        return super().disable()

    def onloop(self, events: list[Event]):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # When LMB is clicked over the view:
                sprite = self.game.viewport.pickSprite(event.pos)
                if sprite and sprite.name == "Estate":
                    # If the clicked object is an estate:
                    selection = self.game.player.selection
                    if selection and sprite != selection:
                        selection.outline(1, (0,0,0)) # <-- Unhighlight the estate
                    sprite.outline(1, (255,0,0))
                    self.game.player.selection = sprite # pyright: ignore
                if sprite and sprite.name == "Building":
                    selection = self.game.player.selection
                    if selection and sprite != selection:
                        selection.outline(1, (0,0,0))
                    sprite.outline(1, (255,0,0))
                    self.game.player.selection = sprite # pyright: ignore

                