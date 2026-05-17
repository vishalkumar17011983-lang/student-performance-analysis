#message for program start
print("Program Started...\n")

#import require for the program
import matplotlib.pyplot as plt
import mysql.connector

#connection
try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Park15##",
        auth_plugin="mysql_native_password",
        use_pure=True
    )
    
    cursor = con.cursor()
    print("✅ Connected to MySQL\n")

except Exception as e:
    print("Connection Error:", e)
    exit()

#database setup
try:
    cursor.execute("CREATE DATABASE IF NOT EXISTS student_analysis_db")
    cursor.execute("USE student_analysis_db")

    #students table

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id VARCHAR(10) PRIMARY KEY,
        student_name VARCHAR(50),
        Class_name VARCHAR(10),
        section VARCHAR(5),
        gender VARCHAR(10),
        city VARCHAR(50),
        attendance INT
    )
    """)

    #subjects table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subjects (
        subject_id VARCHAR(10) PRIMARY KEY,
        subject_name VARCHAR(50)
    )
    """)

    #exam records table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS exam_records (
        record_id INT PRIMARY KEY,
        exam_date DATE,
        exam_type VARCHAR(20),

        student_id VARCHAR(10),
        subject_id VARCHAR(10),

        marks INT,

        FOREIGN KEY (student_id)
        REFERENCES students(student_id),

        FOREIGN KEY (subject_id)
        REFERENCES subjects(subject_id)
    )
    """)

    print("✅ Database & Tables Ready\n")

except Exception as e:
    print("Database Error:", e)

def insert_data():

    # Delete old data
    cursor.execute("DELETE FROM exam_records")
    cursor.execute("DELETE FROM students")
    cursor.execute("DELETE FROM subjects")

    # ---------------- STUDENTS ----------------

    cursor.executemany("""
    INSERT INTO students
    (student_id, student_name, class_name, section, gender, city, attendance)

    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, [

        ('S101','Aman','12','A','Male','Delhi',92),
        ('S102','Riya','12','A','Female','Mumbai',97),
        ('S103','Karan','12','B','Male','Jaipur',70),
        ('S104','Sneha','12','B','Female','Bangalore',95),
        ('S105','Rahul','12','C','Male','Pune',60),
        ('S106','Priya','12','C','Female','Delhi',88)

    ])

    # ---------------- SUBJECTS ----------------

    cursor.executemany("""
    INSERT INTO subjects
    (subject_id, subject_name)

    VALUES (%s, %s)
    """, [

        ('SUB1','Mathematics'),
        ('SUB2','Physics'),
        ('SUB3','Chemistry'),
        ('SUB4','English'),
        ('SUB5','Computer Science')

    ])

    # ---------------- EXAM RECORDS ----------------

    cursor.executemany("""
    INSERT INTO exam_records
    (record_id, exam_date, exam_type,
     student_id, subject_id, marks)

    VALUES (%s, %s, %s, %s, %s, %s)
    """, [

        (1,'2026-01-10','Midterm','S101','SUB1',85),
        (2,'2026-01-10','Midterm','S101','SUB2',78),
        (3,'2026-01-10','Midterm','S101','SUB3',81),
        (4,'2026-01-10','Midterm','S101','SUB4',74),
        (5,'2026-01-10','Midterm','S101','SUB5',90),

        (6,'2026-01-10','Midterm','S102','SUB1',95),
        (7,'2026-01-10','Midterm','S102','SUB2',89),
        (8,'2026-01-10','Midterm','S102','SUB3',91),
        (9,'2026-01-10','Midterm','S102','SUB4',94),
        (10,'2026-01-10','Midterm','S102','SUB5',98),

        (11,'2026-01-10','Midterm','S103','SUB1',56),
        (12,'2026-01-10','Midterm','S103','SUB2',61),
        (13,'2026-01-10','Midterm','S103','SUB3',58),
        (14,'2026-01-10','Midterm','S103','SUB4',64),
        (15,'2026-01-10','Midterm','S103','SUB5',30),

        (16,'2026-01-10','Midterm','S104','SUB1',88),
        (17,'2026-01-10','Midterm','S104','SUB2',91),
        (18,'2026-01-10','Midterm','S104','SUB3',87),
        (19,'2026-01-10','Midterm','S104','SUB4',90),
        (20,'2026-01-10','Midterm','S104','SUB5',93)

    ])

    con.commit()

    print("✅ Data Inserted Successfully\n")


insert_data()

def student_average():

    cursor.execute("""
    SELECT student_name,
           AVG(marks) AS average_marks
                    
    FROM exam_records
                   
    JOIN students
    USING(student_id)
    
    GROUP BY student_name
    
    ORDER BY average_marks DESC
    """)
    
    data = cursor.fetchall()

    print("📊 STUDENT AVERAGE MARKS\n")

    for row in data:
        print(row[0], ":", round(row[1], 2))

    return data

def subject_average():

    cursor.execute("""
    SELECT subject_name,
           AVG(marks) AS average_marks
    
    FROM exam_records
                
    JOIN subjects
    USING(subject_id)
                      
    GROUP BY subject_name
                   
    ORDER BY average_marks DESC
    """)   

    data = cursor.fetchall()

    print("\n📚 SUBJECT AVERAGE\n")

    for row in data:
        print(row[0], ":", round(row[1], 2))

    return data

def topper_student():

    cursor.execute("""
    SELECT student_name,
           AVG(marks) AS average_marks

    FROM exam_records

    JOIN students
    USING(student_id)

    GROUP BY student_name

    ORDER BY average_marks DESC

    LIMIT 1
    """)

    data = cursor.fetchone()

    print("\n🏆 TOPPER STUDENT\n")

    print(data[0], "→", round(data[1], 2))

    return data
         
def low_attendance():

    cursor.execute("""
    SELECT student_name,
           attendance

    FROM students

    WHERE attendance < 75
    """)

    data = cursor.fetchall()

    print("\n⚠ LOW ATTENDANCE STUDENTS\n")

    for row in data:
        print(row[0], ":", row[1], "%")

    return data

s = student_average()

sub = subject_average()

t = topper_student()

l = low_attendance()

def show_insights(s, sub, t):

    print("\n📊 ===== STUDENT PERFORMANCE INSIGHTS =====\n")

    highest_student = max(s, key=lambda x: x[1])

    lowest_student = min(s, key=lambda x: x[1])

    print("🏆 Student Performance")
    print("Topper Student  :", highest_student[0], "→", round(highest_student[1], 2))
    print("Lowest Student  :", lowest_student[0], "→", round(lowest_student[1], 2))

    top_subject = max(sub, key=lambda x: x[1])

    low_subject = min(sub, key=lambda x: x[1])

    print("\n📚 Subject Performance")
    print("Highest Scoring Subject :", top_subject[0], "→", round(top_subject[1], 2))
    print("Lowest Scoring Subject  :", low_subject[0], "→", round(low_subject[1], 2)) 

    print("\n🔍 Observations")
    print("-", highest_student[0], "is performing best overall.")
    print("-", low_subject[0], "needs more student improvement.")
    print("-", top_subject[0], "has the strongest class performance.")

    print("\n💡 Recommendations")
    print("- Give extra practice in", low_subject[0])
    print("- Support low-performing students")
    print("- Maintain strong performance in", top_subject[0])

# ---------------- CHARTS ----------------

def student_average_chart(s):

    students = []
    averages = []

    for row in s:
        students.append(row[0])
        averages.append(row[1])

    plt.figure(figsize=(8,5))

    plt.bar(students, averages)

    plt.title("Student Average Marks")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    plt.show()


def subject_average_chart(sub):

    subjects = []
    averages = []

    for row in sub:
        subjects.append(row[0])
        averages.append(row[1])

    plt.figure(figsize=(8,5))

    plt.bar(subjects, averages)

    plt.title("Subject Average Marks")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")

    plt.xticks(rotation=10)

    plt.show()


def attendance_chart():

    cursor.execute("""
    SELECT student_name,
           attendance

    FROM students
    """)

    data = cursor.fetchall()

    students = []
    attendance = []

    for row in data:
        students.append(row[0])
        attendance.append(row[1])

    plt.figure(figsize=(8,5))

    plt.plot(students, attendance, marker='o')

    plt.title("Student Attendance")
    plt.xlabel("Students")
    plt.ylabel("Attendance %")

    plt.grid(True)

    plt.show()


def pass_fail_chart():

    cursor.execute("""
    SELECT
    SUM(CASE WHEN marks >= 40 THEN 1 ELSE 0 END) AS pass_students,

    SUM(CASE WHEN marks < 40 THEN 1 ELSE 0 END) AS fail_students

    FROM exam_records
    """)

    data = cursor.fetchone()

    labels = ["Pass", "Fail"]

    values = [data[0], data[1]]

    plt.figure(figsize=(6,6))

    plt.pie(values, labels=labels, autopct='%1.1f%%')

    plt.title("Pass vs Fail Ratio")

    plt.show()


# ---------------- SHOW CHARTS ----------------

student_average_chart(s)

subject_average_chart(sub)

attendance_chart()

pass_fail_chart()

print("\n✅ Project Completed Successfully")