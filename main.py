from student import Student
from desired_performance import DesiredPerformance
from student_data import StudentData
from database import Database

# Створення об'єктів
student = Student("Овчаренко Владислав", "КН-21", "2004-05-12", "Київ")
real_perf = DesiredPerformance(["Математика", "Програмування"], [80, 90])
desired_perf = DesiredPerformance(["Математика", "Програмування"], [95, 100])
data = StudentData(student, real_perf, desired_perf)

# Виведення інформації
data.show_info()

# Робота з БД
db = Database()
db.insert_student(student.get_pib(), student.get_group(),
                  real_perf.average_grade(), desired_perf.average_grade())

print("Дані з бази:")
for row in db.fetch_all():
    print(row)

db.close()
