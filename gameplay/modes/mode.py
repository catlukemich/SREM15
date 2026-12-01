

import pygame


class Mode():

    def __init__(self, game) -> None:
        from game import Game
        self.game : Game = game 

        self.enabled = False
        

    def enable(self):
        self.enabled = True

    def disable(self):
        self.enabled = False

    def onloop(self, events : list[pygame.Event]):
        pass
