# 5-m
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    def display(self):
        print(f"User: {self.username}, Email: {self.email}")

u1 = User("john", "john@gmail.com")

u1.display()
