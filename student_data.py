from student import Student
from desired_performance import DesiredPerformance

class StudentData:
    def __init__(self, student, real_perf, desired_perf):
        self.student = student
        self.real_perf = real_perf
        self.desired_perf = desired_perf

    def show_info(self):
        print(f"Студент: {self.student.get_pib()}")
        print(f"Група: {self.student.get_group()}")
        print(f"Середній бал (реальний): {self.real_perf.average_grade():.2f}")
        print(f"Бажаний середній бал: {self.desired_perf.average_grade():.2f}")
