import random

from game import Game
from gameplay.car import Car
from gameplay.construction_site import ConstructionSite
from gameplay.modes.placement_mode import PlacementMode
from gameplay.tree import Tree
from isometric.iso_sprite import IsoSprite
from utils.interval_executor import IntervalExecutor
from utils.timeout_executor import TimeoutExecutor
from utils.vec3 import vec3

CITY_GROWTH_SPEED = 1


random_buildings = {
    "assets/buildings/Visivi.png": (2,200),
    "assets/buildings/high_rise_4.png": (2,200),
    "assets/buildings/city_center.png" : (2,1),
    "assets/buildings/high_rise_1.png": (2,200),
    "assets/buildings/high_rise_2.png": (2,200),
    "assets/buildings/high_rise_3.png": (2,200),
    "assets/buildings/nwl_2.png": (2,200),
    "assets/buildings/house_1.png": (2,200),
    "assets/buildings/house_1_s.png": (2,200),
    "assets/buildings/house_2.png": (2,200),
    "assets/buildings/house_3.png": (2,200),
    "assets/buildings/house_4.png": (2,200),
}


class World():

    def __init__(self, game):
        self.game : Game = game

        # Create background island terrain sprite:
        self.terrain = IsoSprite("assets/terrain.png") 
        self.terrain.pickable = False
        self.game.scene.addSprite(self.terrain)

        # Place trees:
        for _ in range(0,100):
            x = int(random.randint(-18,18))
            y = int(random.randint(-18,18))
            coords = (x,y)
            if not self.game.grid.cellHasObject(coords):
                tree = Tree()
                self.game.scene.addSprite(tree)
                tree.setLocation(vec3(x,y))
                self.game.grid.addObject(coords, tree)
    
        # Place buildings randomly
        built = {} #< Map from index to number of built.    
        for i in range(len(random_buildings)):
            built[i] = 0
        pl = PlacementMode(self.game)
        world_center = vec3()
        for x in range(-30,30):
            for y in range(-30,30):
                farness = vec3(x, y).distance(world_center) / 1.2 - 1
                farness_index = int(farness // 1.2)
                farness_index += random.randint(-4,2)
                if farness_index <= 10 and farness_index >= 0:
                    if random.random() < 0.1:
                        rnd_builidngs_paths = list(random_buildings.keys())
                        index = farness_index
                        rnd_building_path = rnd_builidngs_paths[index]
                        
                        data = random_buildings[rnd_building_path]
                        size = data[0]
                        limit = data[1]
                        if built[index] >= limit:
                            continue

                        # rnd_building_path = random.choice(rnd_builidngs_paths)
                        rnd_building = IsoSprite(rnd_building_path, "Building", layer=2)
                        pl.setPlaceable(rnd_building, size)
                        placed = pl.placePlaceable(rnd_building, x,y, size)
                        if placed: built[index] += 1

        # Spawn random cars (cars spawning):
        for _ in range(0,100):
            road = random.choice(self.game.road_placer.roads)
            c = Car.newRandomCar(self.game)
            c.placeOnRoad(road)

        # Run interval for city growth every now and then.
        IntervalExecutor.setInterval(self.growCity, 1000 / CITY_GROWTH_SPEED)


    def growCity(self, time_so_far):
        pl = PlacementMode(self.game)

        def placeConstructionSite(x, y, size):
            site = ConstructionSite()
            pl.setPlaceable(site, size)
            pl.placePlaceable(site, x, y, size)
            return site


        def placeBuilding(construction_site, building, x, y, size):
            pl.removePlaceable(construction_site, x, y, size)
            pl.setPlaceable(building, size)
            placed = pl.placePlaceable(building, x,y, size)
            return placed
            
        world_center = vec3()
        x = int(random.normalvariate(0, 10))
        y = int(random.normalvariate(0,10))
        # print(x,y)
        farness = vec3(x, y).distance(world_center) / 1.2 - 1
        farness_index = int(farness // 1.2)
        farness_index += random.randint(-4,2)
        if farness_index <= 10 and farness_index >= 0:
            rnd_builidngs_paths = list(random_buildings.keys())
            index = farness_index
            rnd_building_path = rnd_builidngs_paths[index]
            
            data = random_buildings[rnd_building_path]
            size = data[0]
            limit = data[1]

            # rnd_building_path = random.choice(rnd_builidngs_paths)
            rnd_building = IsoSprite(rnd_building_path, "Building", layer=2)
            if pl.canPlace((x,y), size):
                site = placeConstructionSite(x, y, size)
                TimeoutExecutor.run_timeout(1000, lambda: placeBuilding(site, rnd_building, x, y, size))
