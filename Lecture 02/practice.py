# WAP to input user's first name & print its length
print("1.")
name = input("Enter your first name: ")
# print(len(name))
print("length of your name is:",len(name))

# WAP to find the occurencee of '$' in a string
print("2.")
str = input("Enter a string try to use $: ")
print(str.count("$"))

# WAP to check if a number entered by the user is odd or even
print("3.")
num = int(input("Enter a number: "))
if(num % 2 == 0):
    print("Even")
else: 
    print("Odd")

# WAP to find the greatest of 3 numbers entered by the user
print("4.")
num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
num3 = int(input("Enter 3rd number: "))

# if(num1 > num2):
#     if(num1 > num3):
#         print(num1 ," is greater than " , num2 , " and " , num3)
#     else:
#         print(num3 , " is greater than " , num1 , " and " , num2)
# elif(num1 < num2):
#     if(num2 < num3):
#         print(num3 , " is greater than " , num1 , " and " , num2)
#     else:
#         print(num2 , " is greater than " , num1 , " and " , num3)
# else:
#     print(num3 , " is greater than " , num1 , " and " , num2)

if(num1 > num2 and num1 > num3):
    print(num1 ," is greater than " , num2 , " and " , num3)
elif(num2 > num1 and num2 > num3):
     print(num2 , " is greater than " , num1 , " and " , num3)
else:
      print(num3 , " is greater than " , num1 , " and " , num2)

# WAP to check if a number is a multiple of 7 or not
print("5.")
n = int(input("Enter a number (check multiple of 7 or not): "))
if(n % 7 == 0):
     print("Yes")
else:
     print("No")