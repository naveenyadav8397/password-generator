import random
import string

def generate_password(lenght):
    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )
    password =''.join(random.choice(characters) for _ in range (lenght))
    return password
lenght = int(input("Enter Password Length : "))
print("\nGenerated Password :")
print(generate_password(lenght))