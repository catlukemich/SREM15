import pygame
from utils.vec3 import vec3
from .mode_manager import ModeManager
from gameplay.modes.selection_mode import SelectionMode
from gameplay.modes.placement_mode import PlacementMode
from .estates.real_estate_1 import RealEstate1
from .estates.real_estate_2 import RealEstate2

class Player():

    def __init__(self, game) -> None:
        ''' Initialize player structure'''
        from game import Game
        self.game : Game = game
        self.gui = game.gui

        self.mode_manager = ModeManager()
        selection_mode = SelectionMode(self.game)
        placement_mode = PlacementMode(self.game)
        placement_mode.setPlaceable(RealEstate2(), 3)
        self.mode_manager.setMode(placement_mode)
        
        self.buildings = []

        # Building making
        # real_estate = RealEstate1()
        # self.game.scene.addSprite(real_estate)
        # real_estate.addFloor()
        # self.game.grid.addObjectInRect((-1,-1), 3, real_estate)

        # real_estate = RealEstate2()
        # self.game.scene.addSprite(real_estate)
        # real_estate.addFloor()
        # real_estate.setLocation(vec3(-4,0,0))

        self.selection = None



    def onloop(self, events : list[pygame.Event]):
        consumed = self.mode_manager.onloop(events)
        return consumed
        


    