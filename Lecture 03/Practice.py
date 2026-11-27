# WAP to ask the user to enter names of their 3 favorite movies and store them in a list.
print("1.")

f_mov = []
# mov = input("Enter your 1st favorite movies: ")
# f_mov.append(mov)
# mov = input("Enter your 2nd favorite movies: ")
# f_mov.append(mov)
# mov = input("Enter your 3rd favorite movies: ")
# f_mov.append(mov)

f_mov.append(input("Enter your 1st favorite movies: "))
f_mov.append(input("Enter your 2nd favorite movies: "))
f_mov.append(input("Enter your 3rd favorite movies: "))

print(f_mov)

# WAP to check if a list contains a palindrome of elements. (Hint: use copy() method)
print("2.")

list1 = [1, 2, 1]
c_list = list1.copy()
c_list.reverse()

if(list1 == c_list):
    print("Palindrome")
else:
    print("Not Palindrome")

# WAP to count the number of students with the "A" grade in the following tuple
print("3.")

grade = ("C", "D", "A", "A", "B", "B", "A")
print(grade.count("A"))

# Store the above values in a list & sort them form "A" to "D"
new_g = list(grade)
new_g.sort()
print(new_g)