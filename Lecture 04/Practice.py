# Store the following word meanings in a Python dictionary.
# table : "a piece of furniture", "list of facts & figures"
# cat : "a small animal"

print("1.")
dictionary = {
"table": ["a piece of furniture", "list of facts & figures"],
"cat": "a small animal",
}
print(dictionary)

# Count the classrooms needed for the subjects below (one
# classroom per subject).
# "python", "java", "C", "python", "javascript", "java", "python", "java", "C", "C"

print("2.")
subjects = {"python", "java", "C++", "python", "javascript",
"java", "python", "java", "C++", "C"}
print("Classrooms needed:", len(subjects))

# Enter marks of 3 subjects from the user and st a dictionary.
# Start with an empty dictionary and add one by one. Use subject name as key and marks as value

print("3.")
marks = {}
marks["phy"] = int(input("Enter phy marks: "))
marks["chem"] = int(input("Enter chem marks: "))
marks["math"] = int(input("Enter math marks: "))
print(marks)

# Store 9 and 9.0 as separate values in a set.
# Python treats 9 and 9.0 as equal, so a set keeps only one of them

print("4.")
values = {9, 9.0}
print(values)


