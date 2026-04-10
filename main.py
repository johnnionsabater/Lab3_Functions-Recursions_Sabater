#main.py

import grades

#Student Identity Configuration

Last_Name = "SABATER"
Student_ID = "TUPM-25-1132"

SEED_DIGIT = int(Student_ID[-1])
ID_SUM = sum(int(d)) in Student_ID if d.isdigit(())
NAME_LENGTH = len(Last_Name)

#Generate Student-unique scores
scores = {
    SEED_DIGIT * 10,
    ID_SUM % 100,
    NAME_LENGTH * 7
}

average = grades.compute_aveerage(scores)
grade = grades.assign_grade(average)
remark = grades.generate_remark(grade)

print("=" * 40)
print(f"Student: {Last_Name}")
print(f"Student_ID: {Student_ID}")
print(f"Generated_Scoreas: {scores}")
print(f"average: {round(average,2)}")
print(f"Grade: {grade}")
print(f"remark: {remark}")
print("=" * 40)