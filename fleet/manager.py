# fleet/manager.py


class RentalManager:
    """
    Manages the vehicle rental fleet.
    Demonstrates Composition and Integration.
    """
    
    def __init__(self):
        self._fleet = []  # Private list to store vehicle objects
    
    def add_vehicle(self, vehicle):
        """
        Add a vehicle to the fleet.
        """
        self._fleet.append(vehicle)
        print(f"✓ Added: {vehicle.brand} {vehicle.model} to the fleet.")
    
    def show_available_vehicles(self):
        """
        Display all available vehicles.
        Demonstrates Polymorphism - treats all vehicle types uniformly.
        """
        print("\n" + "="*60)
        print("AVAILABLE VEHICLES")
        print("="*60)
        
        available_count = 0
        for idx, vehicle in enumerate(self._fleet):
            if vehicle.check_availability():
                print(f"[{idx}] {vehicle.display_info()}")
                available_count += 1
        
        if available_count == 0:
            print("No vehicles currently available.")
        
        print("="*60 + "\n")
    
    def rent_vehicle(self, vehicle_index):
        """
        Rent a vehicle by its index in the fleet.
        Returns the vehicle object if successful, None otherwise.
        """
        if 0 <= vehicle_index < len(self._fleet):
            vehicle = self._fleet[vehicle_index]
            
            if vehicle.rent_vehicle():
                print(f"✓ Successfully rented: {vehicle.brand} {vehicle.model}")
                return vehicle
            else:
                print(f"✗ Sorry, {vehicle.brand} {vehicle.model} is already rented out.")
                return None
        else:
            print(f"✗ Invalid vehicle index: {vehicle_index}")
            return None
    
    def return_vehicle(self, vehicle_index):
        """
        Return a rented vehicle by its index in the fleet.
        """
        if 0 <= vehicle_index < len(self._fleet):
            vehicle = self._fleet[vehicle_index]
            vehicle.return_vehicle()
            print(f"✓ {vehicle.brand} {vehicle.model} has been returned and is now available.")
        else:
            print(f"✗ Invalid vehicle index: {vehicle_index}")
    
    def get_fleet_summary(self):
        """
        Display a summary of the entire fleet.
        """
        print("\n" + "="*60)
        print("FLEET SUMMARY")
        print("="*60)
        print(f"Total Vehicles: {len(self._fleet)}")
        
        available = sum(1 for v in self._fleet if v.check_availability())
        rented = len(self._fleet) - available
        
        print(f"Available: {available}")
        print(f"Rented Out: {rented}")
        print("="*60 + "\n")