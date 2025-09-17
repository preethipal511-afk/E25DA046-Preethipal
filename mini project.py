
import string

def is_strong_password(pwd):
    if len(pwd) < 8:
        print("X Password must be at least 8 characters long")
        return False
    if not any(char.isupper() for char in pwd):
        print("X Password must have at least one uppercase letter")
        return False
    if not any(char.islower() for char in pwd):
        print("X Password must have at least one lowercase letter")
        return False
    if not any(char.isdigit() for char in pwd):
        print("X Password must have at least one digit")
        return False
    if not any(char in string.punctuation for char in pwd):
        print("X Password must have at least one special character")
        return False
    return True

while True:
    password = input("Enter the password: ")
    if is_strong_password(password):
        print(" Password set successfully! It's strong.")
        break
    else:
        print(" Password is weak. Try a stronger one.\n")
