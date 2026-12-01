import pygame


class Zoomer():

    def __init__(self, viewport) -> None:
        from .viewport import Viewport
        self.viewport : Viewport = viewport

    def onloop(self, events : list[pygame.Event]):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 4:
                zoom = self.viewport.getZoom()
                zoom *= 2
                self.viewport.setZoom(zoom)
            if event.type == pygame.MOUSEBUTTONUP and event.button == 5:
                zoom = self.viewport.getZoom()
                zoom /= 2
                self.viewport.setZoom(zoom)


        