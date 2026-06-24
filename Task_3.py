# ==========================================
# Task 3: Password Generator
#
# Objective:
# Generate a strong random password based
# on the length provided by the user.
#
# Features:
# - User-defined password length
# - Random password generation
# - Uppercase and lowercase letters
# - Numbers and special characters
# - Displays generated password
#
# ==========================================

import random
import string

# Get password length from the user
while True:
    try:
        password_length = int(input("Enter desired password length: "))

        if password_length <= 0:
            print("Please enter a positive number.")
        else:
            break

    except ValueError:
        print("Invalid input. Please enter a valid number.")

# Characters available for password generation
characters = (
    string.ascii_letters +      # A-Z and a-z
    string.digits +             # 0-9
    string.punctuation          # Special characters
)

# Generate random password
password = "".join(
    random.choice(characters)
    for _ in range(password_length)
)

# Display the generated password
print("\nGenerated Password:")
print(password)
