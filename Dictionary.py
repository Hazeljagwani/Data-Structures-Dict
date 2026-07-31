teacher = {
    "name" : "Mrs.Mehta",
    "subject" : "Social Studies",
    "experience" : 18
}
print("Teacher profile is:", teacher)

print(teacher["subject"])
print(teacher.get("experience", 0))

print(teacher.get("availibility"))

print(teacher.pop("experience"))

print("Teacher profile:", teacher)

roll_numbers = [12, 13, 14, 15, 16]
names = ["Ira", "Hazel", "Hanu", "Ditya", "Dev"]
student_dict = dict(zip(roll_numbers, names))
print(student_dict)
print(student_dict[12])