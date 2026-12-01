import pygame
import utils.loader

from utils.vec3 import vec3
from utils.vec2 import vec2
from .viewport import Viewport


class IsoSprite():


    def __init__(self, image_or_path, name = "IsoSprite", layer = 0):
        self.path = image_or_path
        self.name = name
        if image_or_path:
            if isinstance(image_or_path, str):
                self.image = utils.loader.loadImage(image_or_path)
            elif isinstance(image_or_path, pygame.Surface):
                self.image = image_or_path
            self.display_image = self.image.copy()
        self.location = vec3()
        self.pickable = True
        self.layer = layer

        self.tint_color = (255,255,255)
        self.outline_width = 1

        self.tint(self.tint_color)
        self.outline(self.outline_width)

    def setImage(self, image):
        self.image = image
        self.display_image = self.image.copy()
        self.tint(self.tint_color)
        self.outline(self.outline_width)

    def setLocation(self, location):
        self.location = vec3(location.x, location.y, location.z)    

    def getLocation(self):
        return self.location.copy()


    def move(self, x, y, z):
        self.location.x += x
        self.location.y += y
        self.location.z += z


    def locToCoords(self):
        return (round(self.location.x), round(self.location.y))

    def tint(self, color : tuple[int, int, int]):
        self.tint_color = color
        self.display_image = self.image.copy()
        self.display_image.fill(color, special_flags=pygame.BLEND_RGBA_MULT)

    def outline(self, outline = 1, color = (0,0,0)):
        self.outline_width = 0
        if outline == 1:
            mask = pygame.mask.from_surface(self.image)
            mask_outline = mask.outline()
            for pixel in mask_outline:
                self.display_image.set_at(pixel, color)
        else:
            self.display_image = self.image.copy()
            self.tint(self.tint_color)

    def pick(self, viewport: Viewport, mouse_position : tuple[int, int]):
        if self.pickable:
            image_width, image_height = self.image.get_size()
            image_width  *= viewport.zoom
            image_height *= viewport.zoom
            position = viewport.project(self.location)
            position.x -= image_width  / 2 
            position.y -= image_height  / 2 
        
            mouse_rel_x = (mouse_position[0] - position.x) / viewport.zoom
            mouse_rel_y = (mouse_position[1] - position.y) / viewport.zoom
            try:
                pixel = self.image.get_at((mouse_rel_x, mouse_rel_y))
                if pixel and pixel[3] > 0:
                    return True
            except:
                pass
        else:
            return False # Not self.pickable


    def update(self, delta_millis):
        pass


    def draw(self, viewport : Viewport, surface : pygame.Surface):
        image_width, image_height = self.image.get_size()
        image_width *= viewport.zoom
        image_height *= viewport.zoom
        position = viewport.project(self.location)
        position.x -= image_width  / 2
        position.y -= image_height / 2

        draw_image = pygame.transform.scale_by(self.display_image, viewport.zoom)
        surface.blit(draw_image, (position.x, position.y)) # TODO Set the coordinates of blit.

    def __str__(self) -> str:
        return f"Sprite: \"{self.path}\""

    def copy(self):
        sp = IsoSprite(self.path, self.name, self.layer)
        return sp