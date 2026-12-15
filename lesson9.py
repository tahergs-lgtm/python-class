class student:
    print("Python read the student blueprint")
    school="sunrise school"

    grade = 15
    print("Class variable grade:", grade)

anna = student()
ryan= student()
print("anna is a good girl in whole class", type(anna))

print("anna's school:", anna.school, "ryan's school:", ryan.school)

new_grade = int(input("new class grade? "))
student.grade = new_grade
print("after changing the class grade: anna", anna.grade," ryan", ryan.grade)

anna.grade = 12
print("anna", anna.grade,"ryan", ryan.grade,"student",student.grade)