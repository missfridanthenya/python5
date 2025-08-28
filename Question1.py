# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def info(self):
        print(f"📱 {self.brand} {self.model} with {self.storage}GB storage")

# Derived class (Inheritance)
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, android_version):
        super().__init__(brand, model, storage)
        self.android_version = android_version

    def info(self):
        # Overriding info() (polymorphism)
        print(f"🤖 {self.brand} {self.model} running Android {self.android_version} with {self.storage}GB storage")

    def install_app(self, app):
        print(f"Installing {app} on {self.model}...")

# Testing
phone1 = Smartphone("Apple", "iPhone 15", 256)
phone1.info()
phone_number = input("Enter the number to call: ")
phone1.call(phone_number)


phone2 = AndroidPhone("Samsung", "Galaxy S23", 128, "13")
phone2.info()
phone2.install_app("WhatsApp")
