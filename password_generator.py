# generating password
import secrets

print("Welcome to new password generator.")
while True:
    num_of_digit = int(input("Enter how many digit password you want: "))
    try:
        if num_of_digit <=0:
            print("Enter a positive number: ")
        elif num_of_digit <=10:
            password = "". join(secrets.choice("0123456789")for _ in range(num_of_digit))
            print(f"Your {num_of_digit} digit password is: ", password)
        else:
            print("You can't generate password greater then 10.")
        again = input("Do you want to generate another. (Yes/No): ").strip().lower()
        if again in ("no", "n"):
            print("Thank you for using.")
            break
    except ValueError:
        print("Invalid Integer.")
