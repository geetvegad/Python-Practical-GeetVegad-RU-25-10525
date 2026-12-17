# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 2 | Question: 2.2
# Recursion, functions and lambda/map/filter toolkit

operations = 0        # global variable: total operations ginne ke liye

# ---- Recursive functions ----
def factorial(n):
    if n <= 1:                     # base case
        return 1
    return n * factorial(n - 1)    # function khud ko call karta hai

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

def binary_search(lst, key, low, high):
    if low > high:
        return -1                  # mila nahi
    mid = (low + high) // 2
    if lst[mid] == key:
        return mid
    elif key < lst[mid]:
        return binary_search(lst, key, low, mid - 1)
    else:
        return binary_search(lst, key, mid + 1, high)

# ---- Default / keyword arguments + global scope ----
def greet(name, msg="Hello"):      # msg ki default value hai
    global operations
    operations += 1                # global variable badla
    local_var = "I am local"       # sirf function ke andar chalega
    print(msg, name)

def make_list():
    return [int(x) for x in input("Enter numbers separated by space: ").split()]

while True:
    print("\n1.Recursion  2.Functions/Scope  3.Lambda pipeline  0.Exit")
    ch = input("Choice: ")
    if ch == "0":
        break
    elif ch == "1":
        n = int(input("Enter n (small number): "))
        print("Factorial:", factorial(n))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        lst = make_list()
        print("Sum of list:", list_sum(lst))
        key = int(input("Search key (list sorted hona chahiye): "))
        pos = binary_search(lst, key, 0, len(lst) - 1)
        print("Found at index", pos if pos != -1 else "- not found")
    elif ch == "2":
        greet("Geet")                              # default argument
        greet(msg="Good morning", name="Geet")     # keyword arguments
        print("Total operations executed:", operations)
    elif ch == "3":
        lst = make_list()
        positive = list(filter(lambda x: x >= 0, lst))        # negative hatao
        evens = list(filter(lambda x: x % 2 == 0, positive))  # sirf even
        squared = list(map(lambda x: x ** 2, positive))       # square
        discounted = list(map(lambda x: x * 0.9, positive))   # 10% discount
        print("Without negatives:", positive)
        print("Evens:", evens)
        print("Squared:", squared)
        print("After 10% discount:", discounted)
    else:
        print("Invalid choice")
