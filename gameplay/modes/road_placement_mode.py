import pygame

from isometric.iso_sprite import IsoSprite
from utils.vec3 import vec3

from .mode import Mode


class RoadPlacementMode(Mode):

    def __init__(self, game):
        super().__init__(game)

        self.configs = [
            "ns", "we", "nswe", 
            "nsw", "nse", "swe", "nwe",
            "nw", "sw", "ne", "se"
        ]

        self.road_preview = IsoSprite("assets/roads/1100.png", "Road preview", layer=1)
        self.current_config_index = 0


    def setRoadPreview(self, config):
        if self.enabled:
            self.game.scene.removeSprite(self.road_preview)

        index = self.configs.index(config)
        self.current_config_index = index
        n_val = 1 if "n" in config else 0
        s_val = 1 if "s" in config else 0
        w_val = 1 if "w" in config else 0
        e_val = 1 if "e" in config else 0
        file_path = "assets/roads/" + f"{n_val}{s_val}{w_val}{e_val}.png"
        self.road_preview = IsoSprite(file_path, "Road preview", layer=1)

        if self.enabled:
            self.game.scene.addSprite(self.road_preview)

    def enable(self):
        super().enable()
        self.game.scene.addSprite(self.road_preview)

    def disable(self):
        super().disable()
        self.game.scene.removeSprite(self.road_preview)

    def onloop(self, events):
        super().onloop(events)

        mouse_scroll_direcion = 0

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 4:
                mouse_scroll_direcion = -1
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 5:
                mouse_scroll_direcion = +1
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y, sprites = self.game.viewport.pickGrid(event.pos)
                if len(sprites) > 0:
                    pass
                else:
                    self.game.road_placer.makeRoad(x, y, self.configs[self.current_config_index])
                    return True
            if event.type == pygame.MOUSEMOTION:
                x, y, sprites = self.game.viewport.pickGrid(event.pos)
                self.road_preview.setLocation(vec3(x, y))
                return True

        if mouse_scroll_direcion != 0:
            self.current_config_index += mouse_scroll_direcion
            if self.current_config_index < 0:
                self.current_config_index = len(self.configs) - 1
            if self.current_config_index == len(self.configs):
                self.current_config_index = 0

            road_config = self.configs[self.current_config_index]
            self.setRoadPreview(road_config)
            x, y, sprites = self.game.viewport.pickGrid(event.pos)
            self.road_preview.setLocation(vec3(x, y))

            return True

        return False

        