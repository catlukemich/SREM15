import pygame

from gameplay.road import Road

from .mode import Mode


class RemoveRoadMode(Mode):

    def __init__(self, game):
        super().__init__(game)


    def enable(self):
        super().enable()


    def disable(self):
        super().disable()


    def onloop(self, events):
        super().onloop(events)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y, _ = self.game.viewport.pickGrid(event.pos)
                self.game.road_placer.removeRoad(x, y)
    