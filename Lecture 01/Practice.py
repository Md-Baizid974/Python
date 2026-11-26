# Write a program to input 2 numbers & print their sum.
print("1.")
num1 = int(input("Enter your first number (integer): "))
num2 = int(input("Enter your second number (integer): "))
sum = num1 + num2
print("The total of 2 numbers:", sum)

# WAP to input side of a square & print its area
print("2.")
side = float(input("Enter the value of side: "))
area = side * side
print("The area of a square is:",area)

# WAP to input 2 floating-point numbers and print their average
print("3.")
f1 = float(input("Enter your 1st number (floating): "))
f2 = float(input("Enter your 2nd number (floating): "))
Avg = (f1 + f2) / 2
print("Average:", Avg)

# Input 2 integers a and b. Print True if a is greater than or equal to b, otherwise print False.
print("4.")
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
# print((a > b) or (a == b))
print(a >= b)