# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 1 | Question: 1.2
# Text analysis and password checker

text = input("Enter a paragraph: ")

# Words aur sentences count
words = text.split()                     # space se todke list banao
print("Total words:", len(words))
print("Total sentences:", text.count(".") + text.count("!") + text.count("?"))

# Character breakdown
upper = lower = digits = spaces = special = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1
    else:
        special += 1
print("Uppercase:", upper, "Lowercase:", lower, "Digits:", digits,
      "Spaces:", spaces, "Special:", special)

# Palindrome words aur reversed words
print("Palindrome words:")
for w in words:
    w = w.lower().strip(".,!?")
    if len(w) > 1 and w == w[::-1]:      # [::-1] slicing se ulta
        print("  ", w)
print("Reversed words:")
for w in words:
    print("  ", w[::-1])

# Masking (phone number ke pehle 2 aur aakhri 2 digit dikhao)
phone = input("Enter a phone number: ")
masked = phone[:2] + "*" * (len(phone) - 4) + phone[-2:]
print("Masked phone:", masked)

# Password check - 5 rules
password = input("Enter a password to check: ")
score = 0
if len(password) >= 10:
    score += 1
else:
    print("- Length should be at least 10")
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
else:
    print("- Need both upper and lower case")
if any(c.isdigit() for c in password):
    score += 1
else:
    print("- Need at least one digit")
if any(not c.isalnum() and c != " " for c in password):
    score += 1
else:
    print("- Need at least one symbol")
if " " not in password:
    score += 1
else:
    print("- Spaces are not allowed")
print("Password strength:", score, "/ 5")
