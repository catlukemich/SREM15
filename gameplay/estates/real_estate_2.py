from isometric.compound_iso_sprite import CompoundIsoSprite
from isometric.iso_sprite import IsoSprite
from .real_estate import RealEstate

class RealEstate2(RealEstate):

    def __init__(self):
        super().__init__(
            name = "Estate", 
            foundation_image_path="assets/estate_2/foundation.png",
            floors_images_paths = ["assets/estate_2/floor_1.png"],
            floor_vertical_span=1.1
        )
        

  