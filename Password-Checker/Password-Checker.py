import random
import string



def check_password(password):
    """شرایط رمز عبور را بررسی می‌کند و نتیجه را برمی‌گرداند."""

    missing_conditions = []

    if not any(char.islower() for char in password):
        missing_conditions.append("At least one lowercase letter")

    if not any(char.isupper() for char in password):
        missing_conditions.append("At least one uppercase letter")

    if not any(char.isdigit() for char in password):
        missing_conditions.append("At least one digit")

    special_characters = "!@#$%^&*()-_+="
    if not any(char in special_characters for char in password):
        missing_conditions.append("At least one special character")

    if len(password) < 8:
        missing_conditions.append("At least 8 characters")

    return missing_conditions


def generate_password():
    """یک رمز عبور تصادفی می‌سازد که همه شرایط را دارد."""

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*()-_+=")

    all_characters = (
        string.ascii_letters + string.digits + "!@#$%^&*()-_+="
    )

    password_characters = [lowercase, uppercase, digit, special]

    for i in range(4):
        password_characters.append(random.choice(all_characters))

    random.shuffle(password_characters)
    return "".join(password_characters)


print("===== Password Checker =====")
user_password = input("Enter your password: ")

problems = check_password(user_password)

if len(problems) == 0:
    print("\nYour password is strong!")
else:
    print("\nYour password is weak.")
    print("The following conditions are missing:")

    for problem in problems:
        print("-", problem)

    print("\nSuggested strong password:", generate_password())
