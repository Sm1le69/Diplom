import random
import math

class PropagationModel:

    def __init__(self):
        self.max_range = 260      # дальность обзора
        self.min_visible = 40    # мертвая зона

    def can_detect(self, r):

        if r < self.min_visible:
            return False

        if r > self.max_range:
            return False

        # затухание дальности
        loss = r / self.max_range
        chance = 1.0 - loss

        # вероятность обнаружения
        return random.random() < chance
