import re

password = input("Input your password: ")

if len(password) < 8:
    print("Invalid Password: Must be at least 8 characters")
elif not re.search("[A-Z]", password):
    print("Invalid Password: Must contain an uppercase letter")
elif not re.search("[a-z]", password):
    print("Invalid Password: Must contain a lowercase letter")
elif not re.search("[0-9]", password):
    print("Invalid Password: Must contain a digit")
elif not re.search("[!@#$%^&*(),.?\":{}|<>]", password):
    print("Invalid Password: Must contain a special character")
else:
    print("Valid Password.")