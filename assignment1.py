# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived class with encapsulation
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # inheritance
        self.__storage = storage         # encapsulated (private)
        self.__battery = battery         # encapsulated (private)

    def make_call(self, number):
        print(f"📞 Calling {number} from {self.device_info()}")

    def get_specs(self):
        return f"Storage: {self.__storage}GB, Battery: {self.__battery}mAh"

# Usage
phone1 = Smartphone("Apple", "iPhone 15", 256, 5000)
phone2 = Smartphone("Samsung", "Galaxy S23 ultra", 128, 4800)

print(phone1.device_info())  # Apple iPhone 15
print(phone1.get_specs())    # Storage: 256GB, Battery: 5000mAh
phone1.make_call("+254707678534")
