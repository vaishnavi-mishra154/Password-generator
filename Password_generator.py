import random
import string

def generate_password(length):
    """Generates a random password of a given length."""
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choices(characters, k=length))

length = int(input("Enter the length of the password: "))
print("Your password is:", generate_password(length))
