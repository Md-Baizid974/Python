info = {
    "key" : "value",
    "name" : "Baizid",
    "learning" : "Python",
    "sub" : ["C", "C++", "Java"],
    "topics" : ("dict", "set"),
    "age" : 35,
    "is_Adult" : True,
    "marks" : 94.4
}

info["name"] = "Antor"
info["surname"] = "Akram"

print(info["name"])
print(info["topics"])
print(info)
print(type(info))

null_dict = {}
print(null_dict)
null_dict["name"] = "apnaCollege"
print(null_dict)

# Nested Dictionary
student = {
    "name" : "Sajib Uddin",
    "subjects" : {
        "phy" : 97,
        "chem" : 90,
        "math" : 99
    }
}

print(student)
print(student["subjects"])
print(student["subjects"]["chem"])