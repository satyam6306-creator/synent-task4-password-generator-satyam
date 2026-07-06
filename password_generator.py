import random
import string


# -------------------------------
# Function to Generate Password
# -------------------------------
def generate_password(length, upper, lower, digits, symbols):

    characters = ""

    if upper:
        characters += string.ascii_uppercase

    if lower:
        characters += string.ascii_lowercase

    if digits:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    if characters == "":
        return None

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


# -------------------------------
# Password Strength Checker
# -------------------------------
def check_strength(length):

    if length < 8:
        return "Weak"

    elif length < 12:
        return "Medium"

    else:
        return "Strong"


# -------------------------------
# Main Program
# -------------------------------
def main():

    print("=" * 55)
    print("          🔐 SECURE PASSWORD GENERATOR 🔐")
    print("=" * 55)

    while True:

        try:

            length = int(input("\nEnter Password Length : "))

            if length <= 0:
                print("Length must be greater than zero.")
                continue

            print("\nSelect Password Components")

            upper = input("Include Uppercase Letters? (y/n): ").lower() == "y"
            lower = input("Include Lowercase Letters? (y/n): ").lower() == "y"
            digits = input("Include Numbers? (y/n): ").lower() == "y"
            symbols = input("Include Special Characters? (y/n): ").lower() == "y"

            password = generate_password(
                length,
                upper,
                lower,
                digits,
                symbols
            )

            if password is None:
                print("\nYou must select at least one character type.")
                continue

            print("\n" + "-" * 55)
            print("Generated Password")
            print("-" * 55)
            print(password)
            print("-" * 55)

            print("Password Strength :", check_strength(length))

            save = input("\nDo you want to save password to file? (y/n): ").lower()

            if save == "y":

                with open("passwords.txt", "a") as file:
                    file.write(password + "\n")

                print("Password saved successfully in passwords.txt")

            again = input("\nGenerate Another Password? (y/n): ").lower()

            if again != "y":
                print("\nThank You For Using Secure Password Generator!")
                break

        except ValueError:
            print("\nPlease Enter a Valid Number.")


# -------------------------------
# Program Starts Here
# -------------------------------
if __name__ == "__main__":
    main()