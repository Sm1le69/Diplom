from logic.scenario import FlightScenario
from logic.assessment import OperatorAssessment

class TrainingSession:

    def __init__(self):
        self.level = 1
        self.assessment = OperatorAssessment()
        self.scenario = FlightScenario(self.level)

    def start(self, manager):
        manager.targets = self.scenario.generate_targets()

    def next_level(self):
        self.level += 1
        self.scenario = FlightScenario(self.level)
