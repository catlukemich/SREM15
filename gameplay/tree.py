

from isometric.iso_sprite import IsoSprite


class Tree(IsoSprite):

    def __init__(self, name="Tree", layer=2):
        super().__init__("assets/trees/tree_1.png", name, layer)