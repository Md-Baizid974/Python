# average of 3 numbers
print("1.")

def avg(a, b, c):
    sum = a + b + c
    avg = sum / 3
    print(avg)
    return avg

avg(5, 5, 5)

# WAF to print the length of a list. (list is the parameter)
print("2.")

cities = ["Feni", "Dhaka", "Narayangang", "Cumilla", "Noakhali", "Chittagong"]
heroes = ["Iron-Man", "Captain-America", "Hulk", "Locky", "Thor"]
def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)

# WAF to print the elements of a list in a single line. (list is the parameter)
print("3.")

cities = ["Feni", "Dhaka", "Narayangang", "Cumilla", "Noakhali", "Chittagong"]
def print_list(list):
    for el in list:
        print(el, end = " ")

print_list(cities)

# WAF to find the factorial on n. (n is the parameter)
print("\n4.")

def cal_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

cal_fact(5)
cal_fact(7)

# WAF to convert USD to TK

def converter(usd_val):
    tk_val = usd_val * 124.61
    print(usd_val, "USD =", tk_val, "TK")

converter(1)

# WAF to take input a number & check even or odd
print("5.")

def check_num():
    num = int(input("Enter a number: "))

    if num % 2 == 0:
        print("Even") 
    else:
        print("Odd")

check_num()

# Write a recursive function to calculate the sum of first n natural numbers.
print("6.")

def cal_sum(n):
    if(n == 0):
        return 0
    # print(n)
    return cal_sum(n-1) + n

sum = cal_sum(5)
print(sum)

# Write a recursive function to print all elements in a list. Hint: use list & index as parameters
print("7.")

def print_list(list, idx = 0):
    if idx == len(list):
        return
    print(list[idx])
    print_list(list, idx+1)

fruits = ["mango", "lichi", "apple", "banana"]
print_list(fruits)
