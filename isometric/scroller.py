import pygame
from utils.vec3 import vec3


class Scroller():

    def __init__(self, viewport) -> None:
        from .viewport import Viewport
        self.viewport : Viewport = viewport
        self.scrolling = False


    def onloop(self, events : list[pygame.Event]):
        from .viewport import HTW, HTH

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                self.scrolling = True
            if event.type == pygame.MOUSEBUTTONUP and event.button == 3:
                self.scrolling = False
            if event.type == pygame.MOUSEMOTION:
                if self.scrolling:
                    dx, dy = event.rel
                    iso_dx = -dy / HTH / 2 / self.viewport.zoom
                    iso_dy = -dy / HTH / 2 / self.viewport.zoom
                    iso_dx -= dx / HTW / 2 / self.viewport.zoom
                    iso_dy += dx / HTW / 2 / self.viewport.zoom
                    
                    
                    self.viewport.setCenter(vec3(
                        self.viewport.center.x + iso_dx, 
                        self.viewport.center.y + iso_dy, 
                        self.viewport.center.z
                    ))