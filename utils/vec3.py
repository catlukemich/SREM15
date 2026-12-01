import math


class vec3():

    def __init__(self, x : float = 0, y : float = 0, z : float = 0):
        self.x = x
        self.y = y
        self.z = z

    def copy(self):
        return vec3(self.x, self.y, self.z)

    def __sub__(self, other):
        return vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __add__(self, other):
        return vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def distance(self,other):
        return math.sqrt((other.x - self.x) ** 2 + (other.y - self.y) ** 2 + (other.z - self.z) ** 2)

    def dot(self, other):
        ''' Calculate the dot product of two vector - this and other. '''
        return self.x * other.x + self.y * other.y + self.z * other.z