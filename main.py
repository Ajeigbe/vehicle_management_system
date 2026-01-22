# main.py - Entry point for the PyFleet rental system

from fleet.vehicles import Car, Truck, ElectricBike
from fleet.manager import RentalManager


def main():
    # Create the rental manager
    manager = RentalManager()
    
    # Create vehicle instances
    car = Car(brand="Toyota", model="Camry", price=50, seating_capacity=5)
    truck = Truck(brand="Ford", model="F-150", price=80, cargo_capacity_tons=2.5)
    ebike = ElectricBike(brand="Tesla", model="E-Bike Pro", price=30, battery_capacity=500)
    
    # Add vehicles to the fleet
    manager.add_vehicle(car)
    manager.add_vehicle(truck)
    manager.add_vehicle(ebike)
    
    # Show available vehicles
    print("=== Available Vehicles ===")
    manager.show_options()
    
    # Rent the truck for 5 days
    print("\n=== Renting Truck ===")
    if truck.rent():
        cost = truck.calculate_rental_cost(5)
        print(f"Truck rented successfully! Cost for 5 days: ${cost}")
    else:
        print("Truck is not available.")
    
    # Try to rent the truck again (should fail)
    print("\n=== Attempting to Rent Truck Again ===")
    if truck.rent():
        print("Truck rented successfully!")
    else:
        print("Failed: Truck is already rented out.")
    
    # Show available vehicles after rental
    print("\n=== Available Vehicles After Rental ===")
    manager.show_options()
    
    # Return the truck
    print("\n=== Returning Truck ===")
    truck.return_vehicle()
    print("Truck returned successfully!")
    
    # Show available vehicles after return
    print("\n=== Available Vehicles After Return ===")
    manager.show_options()


if __name__ == "_main_":
    main()