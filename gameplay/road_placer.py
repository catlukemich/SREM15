import json

from utils.vec3 import vec3



class RoadPlacer():

    def __init__(self, game) -> None:
        from game import Game
        self.game : Game = game
        
        self.roads : list[Road] = []

    def makeRoad(self, x, y, road_config = "nswe"):
        n_val = 1 if "n" in road_config else 0
        s_val = 1 if "s" in road_config else 0
        w_val = 1 if "w" in road_config else 0
        e_val = 1 if "e" in road_config else 0

        file_path = "assets/roads/" + f"{n_val}{s_val}{w_val}{e_val}.png"

        from gameplay.road import Road
        road = Road(file_path, road_config, "road" + road_config)
        # road.outline(0)
        road.layer = 1
        self.game.scene.addSprite(road)
        road.setLocation(vec3(x, y, 0))
        self.game.grid.addObject((x,y), road)
        self.roads.append(road)

    def removeRoad(self, x, y):
        objects = self.game.grid.getObjects((x, y))
        for object in objects:
            from gameplay.road import Road
            if isinstance(object, Road):
                self.game.grid.removeObject((x,y), object)
                self.game.scene.removeSprite(object)
                self.roads.remove(object)


    def roadsToJSon(self, json_path):
        roads_data = []
        for road in self.roads:
            roads_data.append(
                {
                    "coords": {
                        "x": road.getLocation().x,
                        "y": road.getLocation().y,
                    },
                    "config": road.config
                }
            )

        with open(json_path, "w") as fp:
            json.dump(roads_data, fp)


    def roadsFromJson(self, json_path):
        ''' Load the roads from json file '''
        with open(json_path) as fp:
            roads = json.load(fp)
            for road in roads:
                coords = (road["coords"]["x"], road["coords"]["y"])
                config = road["config"]
                self.makeRoad(coords[0], coords[1], config)

    def placeStreetLights(self):
        for road in self.roads:
            if road.config == "nswe":
                from gameplay.road import Road
                from gameplay.modes.placement_mode import PlacementMode
                from gameplay.street_lights import StreetLights

                lights = StreetLights()
                lights.setLocation(road.getLocation())
                self.game.scene.addSprite(lights)
                self.game.grid.addObject(road.locToCoords(), lights)