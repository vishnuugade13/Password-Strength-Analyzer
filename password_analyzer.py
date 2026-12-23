import string
import secrets

def analyze_password(password):

    score = 0

    if len(password) >= 8:
        score += 1
        print("Length: Good")
    else:
        print("Length: Too short")

    if any(c.isupper() for c in password):
        score += 1
        print("Uppercase: Present")

    if any(c.islower() for c in password):
        score += 1
        print("Lowercase: Present")

    if any(c.isdigit() for c in password):
        score += 1
        print("Numbers: Present")

    if any(c in string.punctuation for c in password):
        score += 1
        print("Special Characters: Present")

    print("\nPassword Strength:")

    if score <= 2:
        print("WEAK")
    elif score <= 4:
        print("MEDIUM")
    else:
        print("STRONG")


def generate_password():

    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    password = ''.join(
        secrets.choice(characters) for i in range(14)
    )

    return password


print("===== PASSWORD STRENGTH ANALYZER =====")

user_password = input("Enter your password: ")

analyze_password(user_password)

print("\nSuggested Strong Password:")
print(generate_password())
