import random

class NoiseGenerator:

    def __init__(self, density=70):
        self.density = density
        self.points = []

    def generate(self, r):
        self.points.clear()
        for _ in range(self.density):
            x = random.uniform(-r, r)
            y = random.uniform(-r, r)
            self.points.append((x, y))
