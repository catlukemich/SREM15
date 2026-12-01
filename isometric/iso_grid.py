import pygame

import constants
from utils.vec3 import vec3
from .viewport import Viewport

from .iso_sprite import IsoSprite




class Grid():
    ''' 
    Grid is responsible for registering objects in cells arranged in grid structure. 
    It allows adding, removing and retrieval of objects.
    It can also be drawn for eye display. 
    '''

    def __init__(self) -> None:
        ''' Create the grid with the cells substructure. '''
        self.cells : dict[tuple[int,int], list[object]] = {} # Cells is a map from tuple indicating cell coordinates to objects on that cell
        self.visible = False


    def toggle(self):
        ''' 
        Toggle visibility of the grid. 
        NOTE: The system should also call the draw method in order to draw the grid 
        '''
        self.visible = not self.visible


    def addObject(self, coords : tuple[int, int], object : object):
        ''' 
        Add object to the grid at certain cell's coordinate.
        '''
        if coords in self.cells:
            objects_at_cell = self.cells[coords]
        else:
            objects_at_cell = []
            self.cells[coords] = objects_at_cell
        objects_at_cell.append(object)


    def addObjectInRect(self, coords : tuple[int,int], size : int, obj : object):
        '''
        Add object to a rectangular area of cells.
        - coords - the top-left (nw) corner of the rectangle
        - size - the size span (the side) of the rectangle
        '''
        start_x, start_y = coords
        for x in range(start_x, start_x + size):
            for y in range(start_y, start_y + size):
                current_coord = (x, y)
                self.addObject(current_coord, obj)


    def removeObject(self, coords : tuple[int, int], object : object):
        ''' Remove object from the given cell if present at the coordinates '''
        if coords in self.cells:
            objects_at_cell = self.cells[coords]
            if object in objects_at_cell:
                objects_at_cell.remove(object)
            if len(objects_at_cell) == 0:
                del self.cells[coords]

    def clearbjectsInRect(self, coords, size):
        start_x, start_y = coords
        for x in range(start_x, start_x + size):
            for y in range(start_y, start_y + size):
                current_coord = (x, y)
                self.cells[current_coord] =  []


    def getObjects(self, coords : tuple[int, int]):
        ''' Get objects from the cell at the given coordinates. '''
        if coords in self.cells:
            return self.cells[coords]
        else:
            return []


    def getObjectByClass(self, coords, object_cls):
        ''' Return a single (first) object that is of the passed in class (object_cls)'''
        objects = self.getObjects(coords)
        for object in objects:
            if isinstance(object, object_cls):
                return object
        return None

    def getObjectsByClass(self, coords, object_cls):
            ''' Get all objects in a certain cell of passed in class (object_cls)'''
            result = []
            objects = self.getObjects(coords)
            for object in objects:
                if isinstance(object, object_cls):
                    result.append(object)
            return result

    def getObjectsInRect(self, coords : tuple[int, int], size: int):
        ''' Get objects that occupy a certain rect '''
        result = []
        start_x, start_y = coords
        for x in range(start_x, start_x + size):
            for y in range(start_y, start_y + size):
                current_coord = (x, y)
                objects_at_coord = self.getObjects(current_coord)
                result.extend(objects_at_coord)

        return result

    def cellHasObject(self, coords, object_cls = None):
        ''' Check if cell has an object (optionally of certain passed in type - object_cls)'''
        objects = self.getObjects(coords)
        for object in objects:
            if object_cls and isinstance(object, object_cls):
                return True
            else:
                return True
        return False


    def draw(self, viewport : Viewport, surface : pygame.Surface):
        ''' Draw the grid and occupied cells if in debug mode '''

        if not self.visible: return # <-- Return early if the grid is toggled off.

        for x in range(-20, 21, 1):
            start_y = -20
            end_y = 20
            start_position = viewport.project(vec3(x - 0.5, start_y - 0.5, 0))
            end_position   = viewport.project(vec3(x - 0.5, end_y   - 0.5, 0))
            pygame.draw.aaline(surface, (255,255,255), (start_position.x, start_position.y), (end_position.x, end_position.y))

        for y in range(-20, 21, 1):
            start_x = -20
            end_x = 20
            start_position = viewport.project(vec3(start_x - 0.5, y - 0.5, 0))
            end_position   = viewport.project(vec3(end_x - 0.5, y - 0.5, 0))
            pygame.draw.aaline(surface, (255,255,255), (start_position.x, start_position.y), (end_position.x, end_position.y))

        if constants.DEBUG_GRID_CONTENTS:
            for coords in self.cells:
                sprites_in_cell = self.cells[coords]
                if len(sprites_in_cell) > 0:
                    circle_pos = viewport.project(vec3(coords[0], coords[1], 0))
                    pygame.draw.circle(surface, (255,0,0), (circle_pos.x, circle_pos.y), 2)