amount = 500
# if condition
if(amount>=500):
    print("Spend 400 tk")

age = 7
# if-else condition
if(age >= 18):
    print("can vote & apply for license")
    print("can drive")
else:
    print("cann't applicable")  #indentation means proper spacing instead of {}

light = "red"
#if-elif-else condition
if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("look around")
else:
    print("Light is broken")

#Grade students based on marks
marks = int(input("Enter your marks: "))
#nested if
if(marks >= 0 and marks <= 100):
    if(100>= marks and marks >= 90):
    # print("grade = A")
        grade = "A"
    elif(90 > marks and marks >= 80):
    # print("grade = B")
        grade = "B"
    elif(80 > marks and marks >=70):
    # print("grade = C")
        grade = "C"
    elif(70 > marks and marks >= 50):
    # print("grade = D")
        grade = "D"
    else:
    # print("grade = F")
        grade = "F"
else:
    grade = "out of range"

print("grade of the student ->", grade)