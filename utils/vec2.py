class vec2():

    def __init__(self, x : float = 0, y : float = 0):
        self.x = x
        self.y = y

    def copy(self):
        return vec2(self.x, self.y)