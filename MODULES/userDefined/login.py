# login.py
from registration import users  # Import the users list

def login():
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    for user in users:
        if user['email'] == email and user['password'] == password:
            print("Login successful!")
            return user['name']
    print("Invalid credentials!")
    return None
