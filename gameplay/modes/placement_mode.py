import pygame

from gameplay.road import Road
from utils.vec3 import vec3
from utils.vec2 import vec2

from isometric.compound_iso_sprite import CompoundIsoSprite
from isometric.iso_sprite import IsoSprite

from .mode import Mode


class PlacementMode(Mode):

    def __init__(self, game):
        super().__init__(game)

        self.placeable : IsoSprite | CompoundIsoSprite = None
        self.placeable_size : int         = 1
        self.placementConditionFunc = self.canPlace

    def setPlaceable(self, placeable, placeable_size):
        self.placeable      = placeable
        self.placeable_size = placeable_size

    def enable(self):
        super().enable()
        self.game.scene.addSprite(self.placeable)


    def disable(self):
        super().disable()
        self.game.scene.removeSprite(self.placeable)

    def onloop(self, events):
        super().onloop(events)

        for event in events:
            if event.type == pygame.MOUSEMOTION:
                x, y, sprites = self.game.viewport.pickGrid(event.pos)
                if self.placementConditionFunc((x,y), self.placeable_size):
                    self.placeable.setLocation(vec3(x, y, 0))
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y, sprites = self.game.viewport.pickGrid(event.pos)
                self.placePlaceable(self.placeable, x, y, self.placeable_size)
                

    def removePlaceable(self, placeable, x, y, size):
        offset = 0
        if size >= 2:
            offset = -1

        rect_objects = self.game.grid.getObjectsInRect((x + offset,y + offset), size)
        objects_to_remove = []
        for object in rect_objects:
            self.game.grid.clearbjectsInRect((x + offset,y + offset), size)
            if not object in objects_to_remove:
                objects_to_remove.append(object)

        for object in objects_to_remove:
            self.game.scene.removeSprite(object)


    def placePlaceable(self, placeable, x, y , size, place_along_roads= True, allowed_overrides_classes = None):
        area_is_empty     = self.areaIsEmpty((x,y), size)
        has_adjacent_road = self.adjacentGridIsRoad((x,y), size)

        offset = 0
        if size >= 2:
            offset = -1

        if allowed_overrides_classes:
            do_override = True
            for allowed_override_cls in allowed_overrides_classes:
                rect_objects = self.game.grid.getObjectsInRect((x,y), size)
                for object in rect_objects:
                    if not isinstance(object, allowed_override_cls):
                        do_override = False
                        break

            if do_override:
                rect_objects = self.game.grid.getObjectsInRect((x,y), size)
                for object in rect_objects:
                    self.game.scene.removeSprite(object)

                self.game.grid.clearbjectsInRect((x,y), size)

        if area_is_empty and (has_adjacent_road and place_along_roads):
            copy = placeable.copy()
            copy.setLocation(vec3(x, y, 0))
            self.game.scene.addSprite(copy)
            self.game.grid.addObjectInRect((x + offset,y + offset), size, copy)
            return True
        return False


    def canPlace(self, coords, size):
        return self.areaIsEmpty(coords, size) and self.adjacentGridIsRoad(coords, size)


    def areaIsEmpty(self, coords, size):
        offset = 0
        if size >= 2:
            offset = -1
        objects = self.game.grid.getObjectsInRect((coords[0] + offset, coords[1] + offset), size)
        if len(objects) == 0:
            return True
        else:
            return False


    def adjacentGridIsRoad(self, coords, size):
        objects = self.game.grid.getObjectsInRect((coords[0] - 2, coords[1] - 2), size + 2)
        for object in objects:
            if isinstance(object, Road):
                return True

        return False