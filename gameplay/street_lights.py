


from isometric.compound_iso_sprite import CompoundIsoSprite
from isometric.iso_sprite import IsoSprite
from utils.interval_executor import IntervalExecutor


class StreetLights(CompoundIsoSprite):

    def __init__(self, name="Street lights"):
        super().__init__(name)

        self.mode = 1 # <-- 0 or 1

        self.sprite_up = IsoSprite("assets/street_lights/up.png", layer=2)
        self.sprite_up.move(-0.5,-0.5, 0)
        self.sprite_up.outline(0)
        self.sprite_down = IsoSprite("assets/street_lights/down.png", layer=2)
        self.sprite_down.outline(0)

        self.addSprite(self.sprite_up)
        self.addSprite(self.sprite_down)

        self.waiting_cars = []

        self.executor = IntervalExecutor.setInterval(self.switchLights, 5000)


    def addWaitingCar(self, car):
        self.waiting_cars.append(car)

    def switchLights(self, time_so_far = 0):
        if self.mode == 0:
            self.mode = 1
        else:
            self.mode = 0
        for waiting_car in self.waiting_cars:
            waiting_car.onLightsSwitch(self)


    def copy(self):
        return StreetLights()