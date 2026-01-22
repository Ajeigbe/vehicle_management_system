
from abc import ABC, abstractmethod


class Vehicle(ABC):
    """
    Abstract base class for all vehicles.
    Demonstrates Abstraction and Encapsulation.
    """
    
    def __init__(self, brand, model, year, rental_price_per_day):
        self.brand = brand
        self.model = model
        self.year = year
        self.rental_price_per_day = rental_price_per_day
        self.__is_available = True  # Private attribute (Encapsulation)
    
    @abstractmethod
    def calculate_rental_cost(self, days):
        """
        Abstract method that forces child classes to implement their own pricing logic.
        Demonstrates Abstraction and Polymorphism.
        """
        pass
    
    def display_info(self):
        """
        Concrete method to display vehicle information.
        """
        availability = "Available" if self.__is_available else "Rented Out"
        return (f"{self.year} {self.brand} {self.model} - "
                f"${self.rental_price_per_day}/day - {availability}")
    
    def check_availability(self):
        """Getter method for availability status."""
        return self.__is_available
    
    def rent_vehicle(self):
        """
        Safely rent the vehicle.
        Demonstrates Encapsulation - protects private data.
        """
        if self.__is_available:
            self.__is_available = False
            return True
        else:
            return False
    
    def return_vehicle(self):
        """Return the vehicle and make it available again."""
        self.__is_available = True


class Car(Vehicle):
    """
    Car class demonstrating Inheritance and Polymorphism.
    """
    
    def __init__(self, brand, model, year, rental_price_per_day, seating_capacity):
        super().__init__(brand, model, year, rental_price_per_day)
        self.seating_capacity = seating_capacity
    
    def calculate_rental_cost(self, days):
        """
        Polymorphic implementation: straightforward calculation.
        """
        return self.rental_price_per_day * days
    
    def display_info(self):
        """Override to include car-specific information."""
        base_info = super().display_info()
        return f"{base_info} | Seats: {self.seating_capacity}"


class Truck(Vehicle):
    """
    Truck class demonstrating Inheritance and Polymorphism.
    """
    
    def __init__(self, brand, model, year, rental_price_per_day, cargo_capacity_tons):
        super().__init__(brand, model, year, rental_price_per_day)
        self.cargo_capacity_tons = cargo_capacity_tons
    
    def calculate_rental_cost(self, days):
        """
        Polymorphic implementation: adds heavy-load fee.
        """
        base_cost = self.rental_price_per_day * days
        heavy_load_fee = 50
        return base_cost + heavy_load_fee
    
    def display_info(self):
        """Override to include truck-specific information."""
        base_info = super().display_info()
        return f"{base_info} | Cargo: {self.cargo_capacity_tons} tons"


class ElectricBike(Vehicle):
    """
    ElectricBike class demonstrating Inheritance and Polymorphism.
    """
    
    def __init__(self, brand, model, year, rental_price_per_day, battery_capacity):
        super().__init__(brand, model, year, rental_price_per_day)
        self.battery_capacity = battery_capacity
    
    def calculate_rental_cost(self, days):
        """
        Polymorphic implementation: applies eco-friendly discount.
        """
        base_cost = self.rental_price_per_day * days
        eco_discount = 0.9  # 10% discount
        return base_cost * eco_discount
    
    def display_info(self):
        """Override to include electric bike-specific information."""
        base_info = super().display_info()
        return f"{base_info} | Battery: {self.battery_capacity}mAh"




