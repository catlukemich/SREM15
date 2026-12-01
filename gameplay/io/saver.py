import json



savegame_filename = "savegame.json"

class GameSaverLoader():

    def __init__(self):
        from game import Game
        self.game : Game = game


    def save(self):
        data = {}

        game = self.game
        grid = self.game.grid

        # Save the grid:
        for cell_key in grid.cells:
            
        




    def load(self):
        pass