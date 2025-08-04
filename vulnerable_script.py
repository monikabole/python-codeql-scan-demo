import os

def vulnerable():
    user_input = input("Enter a command: ")
    os.system(user_input)  # CodeQL will flag this as command injection

vulnerable()
