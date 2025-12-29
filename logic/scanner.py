from math import radians, cos, sin

class AzimuthScanner:
    def __init__(self):
        self.angle = 0
        self.speed = 1.5

    def update(self):
        self.angle += self.speed
        if self.angle >= 360:
            self.angle = 0

    def vector(self):
        a = radians(self.angle - 90)
        return cos(a), sin(a)
