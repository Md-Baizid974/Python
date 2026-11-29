# Store the following word meanings in a Python dictionary.
# table : "a piece of furniture", "list of facts & figures"
# cat : "a small animal"

print("1.")
dictionary = {
    "table" : ["a piece of furniture", "list of facts & figures"],
    "cat"   : "a small animal"
}
print(dictionary)

# Count the classrooms needed for the subjects below (one classroom per subject).
# "python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"

print("2.")
subjects = {"python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"}
print(subjects)
print(len(subjects), "class room needed")

# Enter marks of 3 subjects from the user and store them in a dictionary.
# Start with an empty dictionary and add one by one. Use subject name as key and marks as value

print("3.")
marks = {}
# marks["phy"] = int(input("Enter your phy mark: "))
# marks["chem"] = int(input("Enter your chem mark: "))
# marks["math"] = int(input("Enter your math mark: "))

x = int(input("Enter your phy marks: "))
marks.update({"phy" : x})

x = int(input("Enter your chem marks: "))
marks.update({"chem" : x})

x = int(input("Enter your math marks: "))
marks.update({"math" : x})

print(marks)

# Store 9 and 9.0 as separate values in a set.
# Python treats 9 and 9.0 as equal, so a set keeps only one of them
# To keep both, store each as a tuple that also records its type

print("4.")
set1 = {9, 9.0}
print(set1)

set1 = {("int", 9), ("float", 9.0)}
print(len(set1))

