# Parent class
class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100  # base fare per seat

class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        maintenance_charge = base_fare * 0.10  # 10% extra
        total_fare = base_fare + maintenance_charge
        return total_fare

bus = Bus(50)  # bus with 50 seats
print("Total Bus Fare:", bus.fare())