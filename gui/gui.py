import pygame
import pygame_gui

import constants
from gameplay.modes.placement_mode import PlacementMode
from gameplay.modes.remove_road_mode import RemoveRoadMode
from gameplay.modes.road_placement_mode import RoadPlacementMode
from gameplay.modes.selection_mode import SelectionMode
from gameplay.street_lights import StreetLights


class GUI():

    def __init__(self, game) -> None:
        from game import Game
        self.game : Game = game

        # Button for placing new estates:
        self.place_estate_1_button = pygame_gui.elements.UIButton(relative_rect=((20, 500, 120, 50)), text="Place estate 1")
        # Button for placing new estates:
        self.place_estate_2_button = pygame_gui.elements.UIButton(relative_rect=((140, 500, 120, 50)), text="Place estate 2")
        # Button for placing new estates:
        self.place_estate_3_button = pygame_gui.elements.UIButton(relative_rect=((260, 500, 120, 50)), text="Place estate 3")
        # Button for placing new estates:
        self.place_estate_4_button = pygame_gui.elements.UIButton(relative_rect=((380, 500, 120, 50)), text="Place estate 4")

        # Button for building floor for the currently selected building:
        self.build_floor_button = pygame_gui.elements.UIButton(relative_rect=((20, 550, 100,50)), text="Build floor")
        
        # Button that toggles (enables) the selection mode:
        self.selection_button = pygame_gui.elements.UIButton(relative_rect=(140, 550, 100, 50), text="Select")

        # Button that activate road placement mode:
        self.place_roads_button = pygame_gui.elements.UIButton(relative_rect=(250, 550, 100, 50), text="Place roads")

        # Button that toggles grid on and off:
        self.toggle_grid_button = pygame_gui.elements.UIButton(relative_rect=(360, 550, 100, 50), text="Toggle grid")

        if constants.DEBUG_ROADS:
            # Button that saves roads layout to json:
            self.save_roads_button = pygame_gui.elements.UIButton(relative_rect=(470, 550, 100, 20), text="Save roads")

            self.remove_road_button = pygame_gui.elements.UIButton(relative_rect=(1030, 580, 100, 20), text="Remove road")

            configs = [
                "ns", "we", "nswe", 
                "nsw", "nse", "swe", "nwe",
                "nw", "sw", "ne", "se"
            ]

            column = 0
            self.roads_buttons = []
            for config in configs:
                n_val = 1 if "n" in config else 0
                s_val = 1 if "s" in config else 0
                w_val = 1 if "w" in config else 0
                e_val = 1 if "e" in config else 0
                filename = f"{n_val}{s_val}{w_val}{e_val}.png"
                road_image = pygame.image.load(f"assets/roads/{filename}")
                road_button = pygame_gui.elements.UIButton(
                    relative_rect=(column * 50 + 580, 550, 50,25), text="",
                    object_id=f"#road_button_{config}"
                )
                
                road_button._image = road_image
                self.roads_buttons.append(road_button)
                column += 1

        self.street_lights_button = pygame_gui.elements.UIButton(relative_rect=(580, 580, 100,20), text="Street lights")

    def onloop(self, events : list[pygame.Event]):
        button_pressed_event = None
        for event in events:
            if event.type == pygame_gui.UI_BUTTON_PRESSED:
                button_pressed_event = event

        if button_pressed_event:
            if hasattr(event, "ui_element"):
                element = event.ui_element
            else:
                element = None

            # If place estate button is pressed:
            if element == self.place_estate_1_button:
                from gameplay.estates.real_estate_1 import RealEstate1

                placement_mode = PlacementMode(self.game)
                placement_mode.setPlaceable(RealEstate1(), 3)
                self.game.player.mode_manager.setMode(placement_mode)
            
            # If place estate button is pressed:
            if element == self.place_estate_2_button:
                from gameplay.estates.real_estate_2 import RealEstate2

                placement_mode = PlacementMode(self.game)
                placement_mode.setPlaceable(RealEstate2(), 3)
                self.game.player.mode_manager.setMode(placement_mode)

            # If place estate button is pressed:
            if element == self.place_estate_3_button:
                from gameplay.estates.real_estate_3 import RealEstate3

                placement_mode = PlacementMode(self.game)
                placement_mode.setPlaceable(RealEstate3(), 3)
                self.game.player.mode_manager.setMode(placement_mode)

            # If place estate button is pressed:
            if element == self.place_estate_4_button:
                from gameplay.estates.real_estate_4 import RealEstate4

                placement_mode = PlacementMode(self.game)
                placement_mode.setPlaceable(RealEstate4(), 3)
                self.game.player.mode_manager.setMode(placement_mode)

            
            
            # If add floor button is pressed:
            if element == self.build_floor_button:
                from gameplay.estates.real_estate import RealEstate
                if self.game.player.selection and isinstance(self.game.player.selection, RealEstate):
                    self.game.player.selection.addFloor()

            # If selection button is pressed:
            if element == self.selection_button:
                selection_mode = SelectionMode(self.game)
                self.game.player.mode_manager.setMode(selection_mode)        

            # If place roads button is pressed:
            if element == self.place_roads_button:
                roads_placement_mode = RoadPlacementMode(self.game)
                self.game.player.mode_manager.setMode(roads_placement_mode)

            # If toggle grid button is pressed:
            if element == self.toggle_grid_button:
                self.game.grid.toggle()

            # If save roads button is pressed:
            if element == self.save_roads_button:
                self.game.road_placer.roadsToJSon("assets/roads.json")

            if constants.DEBUG_ROADS:
                if element == self.remove_road_button:
                    self.game.player.mode_manager.setMode(RemoveRoadMode(self.game))

                if element in self.roads_buttons:
                    index = self.roads_buttons.index(element)
                    configs = [
                        "ns", "we", "nswe", 
                        "nsw", "nse", "swe", "nwe",
                        "nw", "sw", "ne", "se"
                    ]

                    road_placement_mode = RoadPlacementMode(self.game)
                    road_placement_mode.setRoadPreview(configs[index])
                    self.game.player.mode_manager.setMode(road_placement_mode)
                    return True

                if element == self.street_lights_button:
                    from gameplay.road import Road
                    pl = PlacementMode(self.game)
                    pl.setPlaceable(StreetLights(), 1)
                    pl.placementConditionFunc = lambda coords, size: self.game.grid.getObjectByClass(coords, Road) != None
                    self.game.player.mode_manager.setMode(pl)