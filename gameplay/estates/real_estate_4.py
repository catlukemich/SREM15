
from isometric.compound_iso_sprite import CompoundIsoSprite
from isometric.iso_sprite import IsoSprite
from .real_estate import RealEstate

class RealEstate4(RealEstate):

    def __init__(self):
        super().__init__(
            name = "Estate", 
            foundation_image_path="assets/estate_4/foundation.png",
            floors_images_paths = ["assets/estate_4/floor_1.png"],
            floor_vertical_span=1.1
        )
        

  