student = {
    "name" : "Sajib Uddin",
    "subjects" : {
        "phy" : 97,
        "chem" : 90,
        "math" : 99
    }
}

print(len(student))
print(list(student.keys()))
print(list(student.values()))

pairs = list(student.items())
# print(list(student.items()))
print(pairs[0])

# print(student["name2"]) #Error
print(student.get("name2"))

new_dict = {"city" : "Dhaka", "age" : 23}
student.update(new_dict)
print(student)