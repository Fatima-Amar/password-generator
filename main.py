
# Password Generator
# Created by Fatima Amar


print("===============================")
print("Welcome to Password Generator!")
print("===============================")


print("\nLets create a secure password!")

#Step:1: Get password length

password_length = int (input("\n How long should your password be?"))

#Step2: Ask for password character preferences

print ("\n Choose what your password should contain.")

print("Enter Y for Yes or N for No.")

include_uppercase = input("Include uppercase letters (A-Z)?").lower() == "y"

include_numbers = input ("Include numbers (0-9)?").lower() == "y"

Include_symbols = input("Include special characters (!, @, #, $ etc.)?").lower() == "y"


#step3: Display the user's preferneces

print("\n========== YOUR SETTINGS ===========")

print(f"Password length: {password_length}")

print(f"Include uppercase letters: {include_uppercase}")

print(f"Include numbers: {include_numbers}")

print(f"Include special characters: {Include_symbols}")


print("==========================================")

print("Your password setting have been saved!")


