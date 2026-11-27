# marks1 = 94.4
# marks2 = 87.5
# marks3 = 95.2
# marks4 = 66.4
# marks5 = 45.1

marks = [94.4, 87.5, 95.2, 66.4, 45.1]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0])
print(marks[1])

student = ["karim", 23, "Dhaka", 55.43]
print(student)

# str = "hello"
# print(str[0])
# str[0] = "y" (Not possible in string)

student[0] = "Rakib"
print(student)
# print(student[4])   error because out of range

# List slicing
print(marks[0:4])
print(marks[:4])
print(marks[0:])
print(marks[-4:-1])
