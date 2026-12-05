# a = 5
# b = 10

# sum = a + b
# print(sum)

def calc_sum(a, b):
    sum = a + b
    print(sum)
    return sum

calc_sum(5, 10)
calc_sum(2, 10)
calc_sum(12, 7)

# function definition
def cal_sub(a, b):  # parameters
    return a + b

print(cal_sub(5, 2))    # function call; arguments

def print_hello():
    print("hello")

# A function without return gives back None 
output = print_hello()
print(output)

# Default Parameters
def cal_product(a = 2, b = 4):
    print(a * b)
    return a * b

cal_product()
cal_product(1)