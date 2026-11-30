# Print numbers from 1 to 100
print("1.")
num = 1
while num <= 100:
    print(num)
    num += 1

# Print numbers from 100 to 1
print("2.")
num = 100
while num >= 1:
    print(num)
    num -= 1

# Print the multiplication table of a number n
print("3.")
num = int(input("Enter a number: "))

i = 1
while i <= 10:
    print(num, "*", i ,"=", i * num)
    i += 1
print("Ended")
# Print the elements of the following list using a loop: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print("4.")
num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# linear search
i = 0
while i < len(num):
    print(num[i])
    # print(i)
    i += 1

heros = ["ironman", "thor", "superman", "batman"]

idx = 0
while idx <= len(heros)-1:
    print(heros[idx])
    idx += 1

# Search for a number x in this tuple using loop: (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
print("5.")

tup = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 36)
x = int(input("Enter a square number: "))
# linear search
idx = 1
count = 0
while idx <= len(tup)-1:
    if(tup[idx] == x):
        print("Found at", idx, "no index")
        count += 1
    else:
        print("finding...")
    idx += 1
print("total found", count, "times")
print("Ended")

# Print the elements of the following list using a loop: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print("6.")
# linear search
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

for el in nums:
    print(el)

# Search for a number x in this tuple using loop: (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
print("7.")
# linear search
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49)
x = 49
idx = 0
for el in nums:
    if(el == x):
        print("number found at idx", idx)
        break
    idx += 1

# Print numbers from 1 to 100 using for & range()
print("8.")

for i in range(1,101):
    print(i)

# Print numbers from 100 to 1 using for & range()
print("9.")

for i in range(100, 0, -1):
    print(i)

# Print the multiplication table of a number n
print("10.")
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(i * num)

# WAP to find the sum of first n numbers. (using while)
print("11.")
n = int(input("Enter the number: "))

i = 1
sum = 0
while i <= n:
    sum += i
    i += 1
print(sum) 

# WAP to find the factorial of first n numbers. (using for)
print("12.")

n = int(input("Enter a number: "))

fact = 1

for i in range(1, n+1):
    fact *= i
print(fact)
