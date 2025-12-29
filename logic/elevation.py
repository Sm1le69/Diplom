class ElevationController:

    def __init__(self):
        self.angle = 15.0    # угол места
        self.step = 0.8

    def up(self):
        self.angle = min(self.angle + self.step, 60)

    def down(self):
        self.angle = max(self.angle - self.step, 0)
