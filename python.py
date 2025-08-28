# Activity 1: Smartphone Class with Inheritance & Encapsulation

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage   # private (encapsulated) attribute

    # Encapsulation: getter method
    def get_storage(self):
        return self.__storage

    # Encapsulation: setter method
    def set_storage(self, storage):
        if storage > 0:
            self.__storage = storage
        else:
            print("Storage must be positive!")

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.__storage}GB")


# Inheritance Example: Adding Camera Features
class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_resolution):
        super().__init__(brand, model, storage)  # call parent constructor
        self.camera_resolution = camera_resolution

    def take_photo(self):
        print(f"📸 Taking a {self.camera_resolution}MP photo with {self.brand} {self.model}!")


# Usage
phone1 = Smartphone("Samsung", "Galaxy S21", 128)
phone1.call("0722334455")
phone1.info()

camera_phone = SmartphoneWithCamera("Apple", "iPhone 14", 256, 48)
camera_phone.take_photo()
camera_phone.info()
