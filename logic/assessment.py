class OperatorAssessment:

    def __init__(self):
        self.locked_count = 0
        self.missed_targets = 0

    def target_locked(self):
        self.locked_count += 1

    def miss(self):
        self.missed_targets += 1

    def score(self):
        return max(0, self.locked_count*2 - self.missed_targets)
