# fleet/__init__.py
"""
PyFleet: Vehicle Rental Management System
A package for managing vehicle rentals with different vehicle types.
"""

from fleet.vehicles import Vehicle, Car, Truck, ElectricBike
from fleet.manager import RentalManager

__all__ = ['Vehicle', 'Car', 'Truck', 'ElectricBike', 'RentalManager']

