class Smartphone:
    def __init__(self, brand, model, os, battery_capacity):
        self.brand = brand
        self.model = model
        self.os = os
        self.battery_capacity = battery_capacity
        self.is_on = False

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now turned on.")
        else:
            print(f"{self.brand} {self.model} is already on.")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is now turned off.")
        else:
            print(f"{self.brand} {self.model} is already off.")

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Operating System: {self.os}")
        print(f"Battery Capacity: {self.battery_capacity} mAh")

# Example usage
my_phone = Smartphone("Apple", "iPhone 15", "iOS 18", 4000)
my_phone.display_info()
my_phone.turn_on()
my_phone.turn_off()