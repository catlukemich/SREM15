

from isometric.animated_sprite import AnimatedSprite
from utils.loader import loadFrames


class ConstructionSite(AnimatedSprite):


    def __init__(self, name="Construction Site", layer=2):
        super().__init__(loadFrames("assets/construction_site/construction_site", 20), name, layer)

    def copy(self):
        return ConstructionSite()