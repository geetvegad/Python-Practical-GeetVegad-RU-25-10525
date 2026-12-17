# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 1 | Question: 1.1
# Menu-driven number program

# Prime check karne ka function
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):          # 2 se n-1 tak check karo
        if n % i == 0:
            return False           # koi number divide kar gaya to prime nahi
    return True

# Prime factors nikalne ka function
def prime_factors(n):
    factors = []
    i = 2
    while n > 1:
        if n % i == 0:             # i se divide ho raha hai
            factors.append(i)
            n = n // i
        else:
            i = i + 1
    return factors

# GCD nikalne ka function
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

while True:
    print("\n--- MENU ---")
    print("1. Prime factors and prime check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Pyramid pattern")
    print("5. Future option")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice not in ["0", "1", "2", "3", "4", "5"]:
        print("Wrong choice, try again")
        continue                    # continue: wapas menu par jao
    if choice == "0":
        print("Bye!")
        break                       # break: loop se bahar
    if choice == "5":
        pass                        # pass: abhi kuch nahi, baad mein code likhenge
        print("Coming soon...")
        continue

    # type casting: input string hota hai, int() se number banaya
    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid number")
        continue

    if choice == "1":
        print("Prime factors:", prime_factors(num))
        if is_prime(num):
            print(num, "is Prime")
        else:
            print(num, "is not Prime")
    elif choice == "2":
        # Armstrong: har digit ki power (digits ki count) ka sum
        digits = len(str(num))
        total = 0
        temp = num
        while temp > 0:
            d = temp % 10
            total = total + d ** digits
            temp = temp // 10
        if total == num:
            print("Armstrong number")
        else:
            print("Not Armstrong")
        # Palindrome: ulta karke compare
        if str(num) == str(num)[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")
    elif choice == "3":
        num2 = int(input("Enter second number: "))
        g = gcd(num, num2)
        print("GCD =", g)
        print("LCM =", (num * num2) // g)
    elif choice == "4":
        for i in range(1, num + 1):         # outer loop: rows
            for j in range(1, i + 1):       # inner loop: columns
                print(j, end=" ")
            print()
