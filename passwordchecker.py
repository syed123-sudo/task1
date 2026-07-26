password = input("Enter your password: ")
has_upper = False
has_lower = False
has_digit = False
has_symbol = False
symbols = "!@#$%^&*()-_=+[]{}|\\:;\"'<>,.?/"
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    elif ch in symbols:
        has_symbol = True
score = 0
if len(password) >= 8:
    score += 1
if has_upper:
    score += 1
if has_digit:
    score += 1
if has_symbol:
    score += 1
print("\n----------- Password Analysis -----------")
print("Password Length :", len(password))
print("Uppercase       :", has_upper)
print("Lowercase       :", has_lower)
print("Number          :", has_digit)
print("Symbol          :", has_symbol)
print("\n----------- Result -----------")
if score <= 1:
    print("Password Strength : WEAK")
elif score <= 3:
    print("Password Strength : MEDIUM")
else:
    print("Password Strength : STRONG")