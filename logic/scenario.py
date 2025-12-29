import random
from logic.targets import Target

class FlightScenario:

    def __init__(self, level=1):
        self.level = level

    def generate_targets(self):

        cnt = 2 + self.level * 2

        targets = []

        for _ in range(cnt):
            t = Target()
            t.speed *= (1 + self.level * 0.2)
            targets.append(t)

        return targets
