classmates = ["aiden", "ricky", "taha", "jeffry"]
print("class list:", classmates)

print("total students:", len(classmates))
print("first:", classmates[0],"last:", classmates[-1])
print("first three:", classmates[:3])

def remove_student(names,name):
    if name in names:
        names.remove(name)
        return True
    return False

classmates.append("Maria")

leaver = input("which student leavesthe class?")
print("remove", leaver+":", remove_student(classmates, leaver))
print("Remove kevin(not in class):", remove_student(classmates, "kevin"))
classmates.sort()
print("sorted:", classmates)


teacher ={
    "name":"Mr.Smith",
    "subject":"english",
    "experience":5
}
print("\nTeacher:",teacher)
print("Subject:", teacher["subject"])
print("Experience:", teacher.get("experience","Not specified"))
teacher["experience"] = 6
teacher["room"] = "lab 2"
#teacher.pop("experience")

print("Updated Teacher:", teacher)