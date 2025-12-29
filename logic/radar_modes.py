class RadarModes:
    def __init__(self):
        self.modes = {
            "ФАЗ": False,
            "СДЦ": False,
            "ПН": False,
            "СЕРВ": False,
        }
        self.selected_target = None

    def toggle(self, name):
        self.modes[name] = not self.modes[name]

    def is_enabled(self, name):
        return self.modes[name]
