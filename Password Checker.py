def check_password(password):
    score = 0

    # check length
    if len(password) >= 8:
        score += 1

    # check for uppercase letter
    if any(char.isupper() for char in password):
        score += 1

    # check for lowercase letter
    if any(char.islower() for char in password):
        score += 1

    # check for number
    if any(char.isdigit() for char in password):
        score += 1

    # check for special character
    if any(char in "!@#$%^&*" for char in password):
        score += 1

    # decide strength
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Moderate"
    else:
        return "Strong"


print("Password Strength Checker")

password = input("Enter a password: ")

strength = check_password(password)

print("Password strength is:", strength)