from isometric.iso_sprite import IsoSprite
from isometric.compound_iso_sprite import CompoundIsoSprite


class RealEstate(CompoundIsoSprite):
    ''' Real estate is a base class for real estates. '''

    def __init__(self, 
                 name : str ="CompoundIsoSprite", 
                 foundation_image_path : str = "assets/estate_1/foundation.png",
                 floors_images_paths = [],  # <-- Floor images (many types of floor) - at least one element must be present:
                 
                 floor_vertical_span : float = 1.1):
        
        super().__init__(name) # <-- Name passed up the inheritance hierarchy.

        self.foundation_image_path : str     = foundation_image_path
        self.floors_images_paths : list[str] = floors_images_paths
        self.floor_vertical_span : float     = floor_vertical_span
        
        self.num_floors : int = 0 # <-- Number of floors this building currently has.

        # Create foundation:
        self.foundation = IsoSprite(foundation_image_path, layer = 2)
        self.addSprite(self.foundation)


    def tint(self, color):
        self.foundation.tint(color)

    def addFloor(self, type_index = 0):
        # Create the floor based on the passed in type index and add it to own compounding sprites:
        floor_image_path = self.floors_images_paths[type_index]
        floor_sprite = IsoSprite(floor_image_path, layer = 2)
        self.addSprite(floor_sprite)

        # Align the new floor so that it appears correctly in relation to other floors and foundation:
        floor_location   = floor_sprite.getLocation()
        floor_location.z = self.num_floors * 1.1
        floor_sprite.setLocation(floor_location)
        self.num_floors += 1 # <-- Update the number of floors for this estate


    def copy(self):
        copy = RealEstate(
            self.name,
            self.foundation_image_path,
            self.floors_images_paths,
            self.floor_vertical_span,
        )
        return copy