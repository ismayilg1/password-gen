import random

print("Welcome to Ismayil Guliyev Password Generator")


letters = "abcdefghijklmnopqrstuvwxyz"
letters_upper = letters.upper()
nums = "0123456789"
symbols = "!@#$%^&*()_+-="


mix = letters + letters_upper + nums + symbols 

length = int(input("Enter the password length: "))

while length  <= 0 or length <= 8 :
    length = int(input("Enter the password length: "))
    


password = ""


for i in range(length):
    password += random.choice(mix)

print("Your password is:" ,password)
