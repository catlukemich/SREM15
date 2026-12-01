from .viewport import *
from utils.vec3 import vec3
from utils.vec2 import vec2


class ViewportConstrainer():

    def allowScroll(self, viewport : Viewport, new_center : vec3):
        # Position in screen pixels relative to world center position on screen as if it was (0,0):
        is_in_x_iso_range = new_center.x > - 20 and new_center.x < 20
        is_in_y_iso_range = new_center.y > -20 and new_center.y < 20
        return is_in_x_iso_range and is_in_y_iso_range



   




   