import sqlite3

class Database:
    def __init__(self, db_name="students.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    # commit: створення таблиці, якщо її немає
    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pib TEXT,
                grp TEXT,
                avg_grade REAL,
                desired_avg REAL
            )
        """)
        self.conn.commit()

    # commit: метод додавання запису
    def insert_student(self, pib, grp, avg_grade, desired_avg):
        self.cursor.execute("""
            INSERT INTO students (pib, grp, avg_grade, desired_avg)
            VALUES (?, ?, ?, ?)
        """, (pib, grp, avg_grade, desired_avg))
        self.conn.commit()

    # commit: метод оновлення запису
    def update_student(self, student_id, avg_grade, desired_avg):
        self.cursor.execute("""
            UPDATE students SET avg_grade=?, desired_avg=? WHERE id=?
        """, (avg_grade, desired_avg, student_id))
        self.conn.commit()

    # commit: метод видалення запису
    def delete_student(self, student_id):
        self.cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        self.conn.commit()

    # commit: перегляд усіх записів
    def fetch_all(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()
