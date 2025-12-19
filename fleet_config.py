import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class FleetConfiguration:
    """
    Creates unique vehicle profiles with realistic characteristics
    """
    
    def __init__(self, num_vehicles=5000, seed=42):
        np.random.seed(seed)
        self.num_vehicles = num_vehicles
        self.vehicles = self._create_fleet()
    
    def _create_fleet(self):
        """
        Generate 5,000 unique vehicles with realistic attributes
        """
        vehicles = pd.DataFrame({
            # Vehicle identification
            'vehicle_id': [f'VH_{i:06d}' for i in range(self.num_vehicles)],
            'registration': self._generate_registrations(),
            # Add these fields per vehicle when creating fleet_config
            
            # Vehicle specifications
            'model': np.random.choice(
                ['City', 'Creta', 'XUV700', 'Eon', 'i10', 'Grand i10', 'Venue'],
                size=self.num_vehicles
            ),
            'manufacturing_year': np.random.randint(2015, 2023, self.num_vehicles),
            'engine_type': np.random.choice(['Petrol', 'Diesel', 'Hybrid'], 
                                           size=self.num_vehicles, 
                                           p=[0.6, 0.3, 0.1]),
            
            # Usage patterns
            'usage_type': np.random.choice(['City', 'Highway', 'Mixed'], 
                                          size=self.num_vehicles,
                                          p=[0.4, 0.3, 0.3]),
            'avg_km_per_day': np.random.normal(45, 15, self.num_vehicles),
            
            # Component supplier batch (THIS MATTERS FOR FAILURE PATTERNS)
            'brake_pad_supplier': np.random.choice(['Supplier_A', 'Supplier_X', 'Supplier_B'], 
                                                   size=self.num_vehicles,
                                                   p=[0.5, 0.3, 0.2]),
            'batch_manufacturing': np.random.choice(
                ['Q2-2024', 'Q3-2024', 'Q4-2024', 'Q1-2025'],
                size=self.num_vehicles,
                p=[0.3, 0.25, 0.25, 0.2]
            ),
            
            # Current odometer reading
            'current_odometer_km': np.random.randint(5000, 150000, self.num_vehicles),
            
            # Last major service date (affects degradation)
            'days_since_last_service': np.random.randint(30, 500, self.num_vehicles),

            # Add these fields per vehicle when creating fleet_config


            # Add these fields per vehicle when creating fleet_config
            'driver_aggressiveness': np.random.uniform(0.0, 1.0, self.num_vehicles),
            'road_quality': np.random.uniform(0.0, 1.0, self.num_vehicles),          # 0=bad, 1=great
            'load_factor': np.random.uniform(0.0, 1.0, self.num_vehicles),           # 0=light, 1=heavy
            'maintenance_quality': np.random.uniform(0.0, 1.0, self.num_vehicles),   # 0=bad, 1=best

        })
        
        return vehicles
    
    def _generate_registrations(self):
        """
        Generate realistic Delhi registration numbers
        DL-XX-AA-YYYY
        """
        states = ['DL', 'MH', 'KA', 'TN', 'UP', 'GJ']
        registrations = []
        
        for _ in range(self.num_vehicles):
            state = np.random.choice(states)
            district = f'{np.random.randint(1, 16):02d}'
            prefix = ''.join(np.random.choice(list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 2))
            number = f'{np.random.randint(1000, 9999)}'
            
            registration = f'{state}-{district}-{prefix}-{number}'
            registrations.append(registration)
        
        return registrations
    
    def get_fleet_summary(self):
        """
        Display fleet composition (for validation)
        """
        print("=" * 60)
        print("FLEET CONFIGURATION SUMMARY")
        print("=" * 60)
        print(f"Total Vehicles: {self.num_vehicles}")
        print(f"\nModel Distribution:")
        print(self.vehicles['model'].value_counts())
        print(f"\nUsage Type Distribution:")
        print(self.vehicles['usage_type'].value_counts())
        print(f"\nBrake Pad Supplier Distribution:")
        print(self.vehicles['brake_pad_supplier'].value_counts())
        print(f"\nBatch Manufacturing Distribution:")
        print(self.vehicles['batch_manufacturing'].value_counts())
        print("=" * 60)
        
        return self.vehicles

# Usage
if __name__ == "__main__":
    fleet_config = FleetConfiguration(num_vehicles=5000)
    fleet_df = fleet_config.get_fleet_summary()
