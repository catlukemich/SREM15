import pygame

from utils.vec2 import vec2
from utils.vec3 import vec3
from .iso_sprite import IsoSprite
from .iso_scene import IsoScene
from .viewport import Viewport


class CompoundIsoSprite(IsoScene):


    def __init__(self, name = "CompoundIsoSprite"):
        ''' Construct compound iso sprite with given name and default location at (0,0,0) in isometric world. '''
        super().__init__()
        self.name = name
        self.location = vec3()
        self.pickable = True



    def addSprite(self, sprite : IsoSprite):
        super().addSprite(sprite)
        location = sprite.getLocation()
        location = location + self.location
        sprite.setLocation(location)


    def setLocation(self, location : vec3):
        delta_vector = location - self.location

        for sprite in self.sprites:
            sprite_location = sprite.getLocation()
            new_sprite_location = sprite_location + delta_vector
            sprite.setLocation(new_sprite_location)

        self.location = location


    def getLocation(self):
        return self.location


    def tint(self, color : tuple[int,int,int]):
        for sprite in self.sprites:
            sprite.tint(color)

    def outline(self, outline = 1, color = (0,0,0)):
        for sprite in self.sprites:
            sprite.outline(outline, color)

    def pick(self, viewport: Viewport, mouse_position : tuple[int, int]):
        ''' Pick by projecting a sprite and reading non-transparent pixels '''
        if self.pickable:
            for sprite in self.getSprites():
                if sprite.pick(viewport ,mouse_position):
                    return self


    def draw(self, viewport : Viewport, surface : pygame.Surface):
        ''' 
        Compound iso sprite is not drawable itself - it holds the 
        array of subsprites, which are read in viewport and drawn by themselves 
        '''
        pass


    def copy(self):
        cp = CompoundIsoSprite(self.name)
        for sprite in self.sprites:
            spr_cp = sprite.copy()
            cp.addSprite(spr_cp)
        return cp

    