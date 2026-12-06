class BMW:
    def fuel_type(self):
        print("Fuel Type: Petrol")

    def max_speed(self):
        print("Max Speed: 240 km/h")

class Ferrari:
    def fuel_type(self):
        print("Fuel Type: Diesel")

    def max_speed(self):
        print("Max Speed: 350 km/h")

# Create objects for both classes
bmw = BMW()
ferrari = Ferrari()

# Implement polymorphism by iterating through objects with shared method names
for car in (bmw, ferrari):
    car.fuel_type()
    car.max_speed()
