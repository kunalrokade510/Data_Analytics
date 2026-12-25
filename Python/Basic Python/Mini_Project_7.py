import pyperclip
import os

FILE_NAME = "pwd.txt"

def save_password(website, password):
    with open(FILE_NAME, "a") as f:
        f.write(f"{website}: {password}\n")
    print(f"Password saved successfully to {FILE_NAME}")


def get_password(website):
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                if line.startswith(f"{website}:"):
                    password = line.split(": ")[1].strip()
                    pyperclip.copy(password)
                    print(f"{website}: {password}")
                    print("password copied successfully..!!!")
                    return
        print("Sorry..!!! No website found with that name..!!!")
    else:
        print(f"No password found. Please save a password first.")

def main():
    while True:
        print("\nPassword Manager")
        print("1. Save Password")
        print("2. Get Password")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            website = input("Enter the website: ")
            password = input("Enter the password to save: ")
            save_password(website, password)
        elif choice == "2":
            website = input("Enter the website: ")
            get_password(website)
        elif choice == "3":
            print("Exiting Password Manager..!!!")
            break
        else:
            print("Invalid choice. Please try again..!!!")

main()