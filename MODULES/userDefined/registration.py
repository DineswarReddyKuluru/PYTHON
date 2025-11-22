# registration.py
users = []  # Global list to store user data

def register():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    user = {'name': name, 'email': email, 'password': password}
    users.append(user)
    print("Registration successful!")
