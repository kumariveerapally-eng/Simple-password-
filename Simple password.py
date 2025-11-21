import random
import string

def generate_password(length=12):
    # Available characters: letters, digits, and special symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly choose characters to form the password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Example usage
print("Generated password:", generate_password(12)) 