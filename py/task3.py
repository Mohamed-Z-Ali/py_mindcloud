import random
import string

def generate_password(length):
    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

    all_chars = upper + lower + digits + special

    password = [
        random.choice(upper),
        random.choice(lower),
        random.choice(digits),
        random.choice(special)
    ]

    password += [random.choice(all_chars) for _ in range(length - 4)]

    random.shuffle(password)

    return ''.join(password)

length = int(input("Enter the desired password length: "))
if length < 4:
    print("Password length must be at least 4 to include all character types.")
else:
    print("Generated password:", generate_password(length))