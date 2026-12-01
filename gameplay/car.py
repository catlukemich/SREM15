import random
import pygame

from gameplay.street_lights import StreetLights
from isometric.iso_sprite import IsoSprite
from utils import loader


from .cars_paths import cars_paths # <-- List with cars paths (paths to cars' images).


right_side_offsets = {
    "n" : (0.08,0),
    "s" : (-0.3,0),
    "w" : (0,-0.3),
    "e" : (0,+0.1)
}


CAR_SPEED = 0.5

class Car(IsoSprite):
    
    @staticmethod
    def newRandomCar(game):
        random_index = int(random.normalvariate(0, len(cars_paths)))
        if random_index < 0:
            random_index = 0
        if random_index >= len(cars_paths):
            random_index = 0
        random_car_path = cars_paths[random_index] # <-- Array of cars paths imported above ^^^
        return Car(game, random_car_path)
    

    def __init__(self, game, paths, name="Car", layer=2):
        random_car_paths = paths
        im_north_path = random_car_paths[0]
        im_south_path = random_car_paths[1]
        im_west_path  = random_car_paths[2]
        im_east_path  = random_car_paths[3]

        
        super().__init__(im_north_path, name, layer)
        from game import Game
        self.game : Game = game
        from .road import Road
        self.road : Road = None
        self.next_road : Road = None

        self.current_cell = None

        self.direction = "n"
        self.image_n = loader.loadImage(im_north_path)
        self.image_s = loader.loadImage(im_south_path)
        self.image_w = loader.loadImage(im_west_path)
        self.image_e = loader.loadImage(im_east_path)
        
        self.speed = CAR_SPEED

    

    def placeOnRoad(self, road):
        self.road = road
        self.game.scene.addSprite(self)
        self.location = self.road.getLocation().copy()
        self.current_cell = self.locToCoords()
        self.next_road = self.getNextRandomRoad()
        self.direction = self.directionFromRoads(self.road, self.next_road)
        self.addRightSideOffset(self.location)

    def getNextRandomRoad(self):
        initial_direction = self.direction

        possible_dirs = ["n", "s", "w", "e"]
        opposite = self.direction
        if self.direction == "n": opposite = "s"
        if self.direction == "s": opposite = "n"
        if self.direction == "w": opposite = "e"
        if self.direction == "e": opposite = "w"
        possible_dirs.remove(opposite)
        
        next_road = None
        tries = 0 
        while tries < 20 and next_road == None:
            self.direction = random.choice(possible_dirs)
            next_road = self.getRoadInDirection()
            tries += 1


        if not next_road: 
            self.direction = "n"
            next_road = self.getRoadInDirection()
        if not next_road:
            self.direction = "s"
            next_road = self.getRoadInDirection()
        if not next_road:
            self.direction = "w"
            next_road = self.getRoadInDirection()
        if not next_road:
            self.direction = "e"
            next_road = self.getRoadInDirection()

        self.direction = initial_direction
        
        if not next_road:
            return None
        else:
            return next_road

    def getRoadInDirection(self):
        curr_coords = self.locToCoords()
        next_coords = None
        if self.direction == "n":
            next_coords = (curr_coords[0], curr_coords[1] - 1)
        if self.direction == "s":
            next_coords = (curr_coords[0], curr_coords[1] + 1)
        if self.direction == "w":
            next_coords = (curr_coords[0] - 1, curr_coords[1])
        if self.direction == "e":
            next_coords = (curr_coords[0] + 1, curr_coords[1])
        from .road import Road
        return self.game.grid.getObjectByClass(next_coords, Road)

    
    def setDirection(self, dir):
        if dir == "n": self.setImage(self.image_n)
        if dir == "s": self.setImage(self.image_s)
        if dir == "w": self.setImage(self.image_w)
        if dir == "e": self.setImage(self.image_e)

    

    def directionFromRoads(self, current_road, next_road):
        current_coords = current_road.locToCoords()
        next_cords     = next_road.locToCoords()

        delta_iso_x, delta_iso_y = next_cords[0] - current_coords[0] , next_cords[1] - current_coords[1]
        if delta_iso_y < 0:
            direction = "n"
        if delta_iso_y > 0:
            direction = "s"
        if delta_iso_x < 0:
            direction = "w"
        if delta_iso_x > 0:
            direction = "e"
        return direction

    def update(self, delta_millis):
        self.moveInDirection(delta_millis)
        reached = self.nextRoadReached()
        cars_in_front = self.getCarsInFront()
        if len(cars_in_front) == 0:
            self.speed = CAR_SPEED
        for car_in_front in cars_in_front:
            if self.location.distance(car_in_front.location) < 2:
                self.speed = 0
        self.checkLightsAhead()
        if reached:
            self.road = self.next_road
            self.next_road = self.getNextRandomRoad()
            self.switchCell()
            new_direction = self.directionFromRoads(self.road, self.next_road)
            if new_direction != self.direction:
                self.direction = new_direction
                self.addRightSideOffset(self.location)
            self.setDirection(self.direction)

    def checkLightsAhead(self):
            lights = self.getLights(self.next_road)
            if lights:
                if lights.mode == 1 and (self.direction == "n" or self.direction == "s"):
                    lights.addWaitingCar(self)
                    self.speed = 0
                if lights.mode == 0 and (self.direction == "w" or self.direction == "e"):
                    lights.addWaitingCar(self)
                    self.speed = 0
            
    def getLights(self, road):
        if road:
            lights = self.game.grid.getObjectByClass(road.locToCoords(), StreetLights)
            return lights
        else:
            return None


    def nextRoadReached(self):
        reached = False
        if self.direction == "n" and self.location.y < self.next_road.location.y:
            reached = True
        if self.direction == "s" and self.location.y > self.next_road.location.y:
            reached = True
        if self.direction == "w" and self.location.x < self.next_road.location.x:
            reached = True
        if self.direction == "e" and self.location.x > self.next_road.location.x:
            reached = True
        return reached
        


    def moveInDirection(self, delta_millis):
        delta_iso_x = 0
        delta_iso_y = 0
        if self.direction == "n":
            delta_iso_y = -1
        if self.direction == "s":
            delta_iso_y = 1
        if self.direction == "w":
            delta_iso_x = -1
        if self.direction == "e":
            delta_iso_x = 1

        delta_iso_x *= 0.1 * self.speed * delta_millis / 50
        delta_iso_y *= 0.1 * self.speed * delta_millis / 50

        location = self.getLocation()
        location.x += delta_iso_x
        location.y += delta_iso_y
        self.setLocation(location)


    def addRightSideOffset(self, location):
        location.x += right_side_offsets[self.direction][0]
        location.y += right_side_offsets[self.direction][1]


    def switchCell(self):
        coords = self.locToCoords()
        if coords != self.current_cell:
            self.game.grid.removeObject(self.current_cell, self)
            self.game.grid.addObject(coords, self)
            self.current_cell = coords


    def onLightsSwitch(self, lights):
        lights.waiting_cars.remove(self)
        self.speed = 1


    def getCarsInFront(self):
        result = []
        curr_road_coords = self.current_cell
        next_road_coords  = None
        if self.direction == "n":
            next_road_coords = (curr_road_coords[0], curr_road_coords[1] - 1) 
        if self.direction == "s":
            next_road_coords = (curr_road_coords[0], curr_road_coords[1] + 1) 
        if self.direction == "w":
            next_road_coords = (curr_road_coords[0] - 1, curr_road_coords[1]) 
        if self.direction == "e":
            next_road_coords = (curr_road_coords[0] + 1, curr_road_coords[1]) 

        other_cars = []
        for road_coords in [curr_road_coords, next_road_coords]:
            other_cars = self.game.grid.getObjectsByClass(road_coords, Car)
            if self in other_cars:
                other_cars.remove(self)
            if len(other_cars) > 0:
                for other_car in other_cars:
                    if self.direction == other_car.direction:
                        if self.direction == "n" and other_car.location.y < self.location.y:
                            result.append(other_car)
                        if self.direction == "s" and other_car.location.y > self.location.y:
                            result.append(other_car)
                        if self.direction == "w" and other_car.location.x < self.location.x:
                            result.append(other_car)
                        if self.direction == "e" and other_car.location.x > self.location.x:
                            result.append(other_car)
        return result