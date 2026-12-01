from functools import cmp_to_key
import pygame
from utils.vec2 import vec2
from utils.vec3 import vec3


HTW = 16
HTH = 8

class Viewport():

    def __init__(self, screen, scene, grid):
        self.screen : pygame.Surface = screen
        from .iso_scene import IsoScene
        self.scene : IsoScene = scene
        from .iso_grid import Grid
        self.grid : Grid = grid
        from .viewport_constrainer import ViewportConstrainer
        self.viewport_constrainer = ViewportConstrainer()

        self.center : vec3 = vec3()
        self.zoom : float = 1

    def setCenter(self, new_center):
        if self.viewport_constrainer.allowScroll(self, new_center):
            self.center = new_center
        else:
            return

    def setZoom(self, zoom):
        if zoom > 4:
            zoom = 4
        if zoom < 1:
            zoom = 1
        self.zoom = zoom

    def getZoom(self):
        return self.zoom
             
    def project(self, location : vec3) -> vec2:
        screen_width, screen_height = pygame.display.get_surface().get_size() # pyright: ignore - Pygame display is meant to be already initialized.

        position_x = (location.x - self.center.x) * HTW * self.zoom - (location.y - self.center.y) * HTW * self.zoom
        position_y = (location.x - self.center.x) * HTH * self.zoom + (location.y - self.center.y) * HTH * self.zoom - (location.z - self.center.z) * HTH * self.zoom

        position_x += screen_width / 2 
        position_y += screen_height / 2

        return vec2(position_x, position_y)
    
    def unproject(self, position: vec2, z = 0) -> vec3:
        screen_width, screen_height = pygame.display.get_surface().get_size() # pyright: ignore - Pygame display is meant to be already initialized.

        position.x -= screen_width / 2
        position.y -= screen_height / 2

        iso_x = position.x / (HTW * 2 * self.zoom) + position.y / (HTH * 2 * self.zoom)
        iso_y = position.y / (HTH * 2 * self.zoom) - position.x / (HTW * 2 * self.zoom)

        iso_x += self.center.x
        iso_y += self.center.y

        return vec3(iso_x, iso_y, z)

            

    def onloop(self, events: list[pygame.Event]):
        from .iso_sprite import IsoSprite
        from .compound_iso_sprite import CompoundIsoSprite

        draw_sprites = []

        sprites = self.scene.getSprites()        
        for sprite in sprites:
            if isinstance(sprite, CompoundIsoSprite):
                draw_sprites.extend(sprite.getSprites())
            else:
                draw_sprites.append(sprite)

        def sortSprites(a : IsoSprite, b : IsoSprite):
            if a.layer != b.layer:
                return a.layer - b.layer
            else:
                sum1 = a.location.x + a.location.y + a.location.z
                sum2 = b.location.x + b.location.y + b.location.z
                return sum1 - sum2
            

        draw_sprites.sort(key=cmp_to_key(sortSprites)) # pyright: ignore

        for sprite in draw_sprites:
            sprite.draw(self, self.screen)

        self.grid.draw(self, self.screen)

    def pickSprite(self, mouse_position : tuple[int,int]):
        ''' Pick by projecting a sprite and reading non-transparent pixels '''
        for sprite in self.scene.getSprites():
            if sprite.pick(self,mouse_position):
                return sprite

    def pickGrid(self, mouse_position : tuple[int, int]):
        location : vec3 = self.unproject(vec2(mouse_position[0], mouse_position[1]))
        x = round(location.x)
        y = round(location.y)
        cell_objects = self.grid.getObjects((x,y))
        return (x, y, cell_objects)