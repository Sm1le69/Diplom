import random
import math
from logic.propagation import PropagationModel
from logic.filters import SignalFilters

class Target:

    def __init__(self):

        self.angle = random.uniform(0,360)
        self.radius = random.uniform(30, 250)

        self.speed = random.uniform(0.25,1)
        self.trail = []

    def update(self):

        self.angle += self.speed

        a = math.radians(self.angle)
        self.radius += math.sin(a) * 0.3

        self.radius = max(20, min(260, self.radius))

        x = self.radius * math.cos(a)
        y = self.radius * math.sin(a)

        self.trail.append((x,y))
        if len(self.trail) > 15:
            self.trail.pop(0)


class TargetManager:

    def __init__(self):
        self.targets = [Target() for _ in range(7)]
        self.physics = PropagationModel()
        self.filters = SignalFilters()

    def update(self):

        visible = []

        for t in self.targets:

            t.update()

            ok = self.physics.can_detect(t.radius)
            ok = self.filters.apply(ok)

            if ok:
                visible.append(t)

        return visible
