from performance import Performance

class DesiredPerformance(Performance):
    def __init__(self, subjects, grades):
        super().__init__(subjects, grades)

    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)