from isometric.iso_sprite import IsoSprite


class Road(IsoSprite):

    def __init__(self, path, config = "nswe", name="IsoSprite"):
        super().__init__(path, name, layer=1)

        self.config = config

