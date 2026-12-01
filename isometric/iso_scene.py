

import pygame


class IsoScene():

    def __init__(self):
        from .iso_sprite import IsoSprite
        from .compound_iso_sprite import CompoundIsoSprite
        self.sprites : list[IsoSprite | CompoundIsoSprite] = []

    
    def addSprite(self, sprite):
        self.sprites.append(sprite)

    def removeSprite(self, sprite):
        if sprite in self.sprites:
            self.sprites.remove(sprite)

    def getSprites(self):
        return self.sprites

    def update(self, delta_millis):
        for sprite in self.sprites:
            sprite.update(delta_millis)