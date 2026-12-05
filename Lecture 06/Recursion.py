# recursive function
def show(n):
    if n == 0:  # base case
        return
    print(n)
    show(n-1)   # call itself

show(5)

def fact(n):
    if (n == 1 or n== 0):
        return 1
    else:
        return fact(n-1) * n

print(fact(4))