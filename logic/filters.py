import random

class SignalFilters:

    def __init__(self):
        self.sdc_enabled = False

    def apply(self, detected):

        if not self.sdc_enabled:
            return detected

        # фильтрация слабых целей
        return random.random() < .8
