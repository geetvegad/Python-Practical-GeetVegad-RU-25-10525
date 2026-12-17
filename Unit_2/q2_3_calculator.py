# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 2 | Question: 2.3
# Scientific calculator with exception handling
import math

# Custom exception
class NegativeSqrtError(Exception):
    pass

history = []          # valid calculations ki list

while True:
    print("\nOptions: add sub mul div pow sqrt log sin cos history exit")
    op = input("Enter operation: ")
    if op == "exit":
        break
    if op == "history":
        print(history)
        continue

    status = "success"
    try:
        a = float(input("Enter number: "))
        if op in ["add", "sub", "mul", "div", "pow"]:
            b = float(input("Enter second number: "))

        if op == "add":
            result = a + b
        elif op == "sub":
            result = a - b
        elif op == "mul":
            result = a * b
        elif op == "div":
            result = a / b                    # zero se divide -> ZeroDivisionError
        elif op == "pow":
            result = math.pow(a, b)           # bahut bada -> OverflowError
        elif op == "sqrt":
            if a < 0:
                raise NegativeSqrtError("Negative number ka sqrt nahi hota")
            result = math.sqrt(a)
        elif op == "log":
            result = math.log(a)              # 0 ya negative -> ValueError
        elif op == "sin":
            result = math.sin(math.radians(a))
        elif op == "cos":
            result = math.cos(math.radians(a))
        else:
            print("Unknown operation")
            continue
    except ValueError:
        status = "ValueError"
        print("Invalid value entered")
    except ZeroDivisionError:
        status = "ZeroDivisionError"
        print("Cannot divide by zero")
    except OverflowError:
        status = "OverflowError"
        print("Result too big")
    except NegativeSqrtError as e:
        status = "NegativeSqrtError"
        print("Error:", e)
    else:                                     # error nahi aaya to chalega
        print("Result:", result)
        history.append(op + " -> " + str(result))
    finally:                                  # hamesha chalega
        print("Audit: status =", status, "| valid calculations =", len(history))
