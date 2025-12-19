import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from scipy import signal

class SensorSimulator:
    """
    Generates realistic sensor readings with degradation curves
    """
    
    def __init__(self, fleet_df, days=365, readings_per_day=24):
        self.fleet = fleet_df
        self.days = days
        self.readings_per_day = readings_per_day
        self.total_readings = len(fleet_df) * days * readings_per_day
        
        print(f"Simulating {len(fleet_df)} vehicles × {days} days × {readings_per_day} readings/day")
        print(f"Total records to generate: {self.total_readings:,}")
    
    def update_sensors(state, vehicle_cfg, dt_hours: float = 1.0):
      aggr = vehicle_cfg["driver_aggressiveness"]
      road = vehicle_cfg["road_quality"]
      load = vehicle_cfg["load_factor"]
      maint = vehicle_cfg["maintenance_quality"]

    # Brake pad wear: faster with high aggr + load, worse roads
      wear_rate = 0.0002 + 0.0004 * aggr + 0.0003 * load + 0.0003 * (1 - road)
      state["brake_pad_thickness_mm"] = max(
          0.5,
          state["brake_pad_thickness_mm"] - wear_rate * dt_hours,
        )

    # Brake temperature baseline + spikes with aggr + low pads
      base_brake_temp = 80 + 30 * aggr
      pad_factor = max(0, (10 - state["brake_pad_thickness_mm"]) / 10)
      noise = np.random.normal(0, 5)
      state["brake_temperature_celsius"] = base_brake_temp + 80 * pad_factor + noise

    # Engine oil pressure: degrades faster with poor maintenance and heavy load
      degr_rate = 0.002 + 0.004 * (1 - maint) + 0.003 * load
      state["oil_pressure_psi"] = max(
          10.0,
          state["oil_pressure_psi"] - degr_rate * dt_hours,
      )

    # Coolant temperature: rises more with poor maintenance and aggr driving
      base_coolant = 90 + 10 * aggr + 5 * load
      extra = 15 * (1 - maint)
      state["coolant_temperature_celsius"] = base_coolant + extra + np.random.normal(0, 3)

    # Battery voltage: very slow decay; faster if many starts (proxy by aggr)
      batt_decay = 0.00002 + 0.00005 * aggr
      state["battery_voltage"] = max(11.0, state["battery_voltage"] - batt_decay * dt_hours)

    # Fuel efficiency: depends on load, roads, aggressiveness
      base_eff = 14.0 - 4.0 * load - 2.0 * aggr - 2.0 * (1 - road)
      state["fuel_efficiency_kmpl"] = max(4.0, base_eff + np.random.normal(0, 0.3))

    # RPM can be simulated as you already do
    # state["engine_rpm"] = ...

      return state

    def generate_sensor_stream(self):
        """
        Generate complete 365-day sensor stream for all vehicles
        """
        all_records = []
        
        start_date = datetime(2024, 1, 1)
        
        for vehicle_idx, vehicle_id in enumerate(self.fleet['vehicle_id'].values):
            if vehicle_idx % 500 == 0:
                print(f"Processing vehicle {vehicle_idx+1}/5000...")
            
            # Get vehicle profile
            vehicle = self.fleet.iloc[vehicle_idx]
            
            for day in range(self.days):
                current_date = start_date + timedelta(days=day)
                
                for reading in range(self.readings_per_day):
                    timestamp = current_date + timedelta(hours=reading)
                    
                    # Generate sensors based on vehicle characteristics
                    sensor_data = self._generate_single_reading(
                        vehicle, day, reading, timestamp, vehicle_idx
                    )
                    all_records.append(sensor_data)
        
        sensor_df = pd.DataFrame(all_records)
        return sensor_df
    
    def _generate_single_reading(self, vehicle, day, reading_num, timestamp, vehicle_idx):
        """
        Generate ONE sensor reading for ONE vehicle at ONE time
        """
        
        # Base degradation factor (increases over time)
        degradation_factor = (day / self.days) * 0.4  # 0-40% degradation over year
        
        # Supplier batch impact (Supplier_X has early failures)
        supplier_multiplier = 1.5 if vehicle['brake_pad_supplier'] == 'Supplier_X' else 1.0
        
        # Usage type impact (highway causes faster wear)
        usage_multiplier = 1.2 if vehicle['usage_type'] == 'Highway' else 0.9
        
        # Time-of-day variation (engine hotter during day)
        hour_of_day = timestamp.hour
        time_factor = np.sin((hour_of_day - 6) * np.pi / 18) + 1  # 0-2 range
        if time_factor < 0:
            time_factor = 0.5
        
        # ============ BRAKE SYSTEM SENSORS ============
        # Brake pad thickness (starts at 10mm, degrades to ~0.5mm at failure)
        base_brake_pad = 10.0
        pad_wear_rate = 0.01 * supplier_multiplier * usage_multiplier  # mm/day
        brake_pad_thickness = base_brake_pad - (day * pad_wear_rate)
        # Add some noise
        brake_pad_thickness += np.random.normal(0, 0.1)
        brake_pad_thickness = max(0.5, min(brake_pad_thickness, 10.0))
        
        # Brake temperature (higher when pads worn)
        base_brake_temp = 85 + (time_factor * 40)  # 85-125°C base
        temp_increase_due_to_wear = (10 - brake_pad_thickness) * 8  # Worn pads = hotter
        brake_temp = base_brake_temp + temp_increase_due_to_wear + np.random.normal(0, 5)
        brake_temp = max(80, min(brake_temp, 180))
        
        # ============ ENGINE SENSORS ============
        # Engine RPM (varies by time of day and driving pattern)
        if 6 <= hour_of_day <= 9 or 17 <= hour_of_day <= 20:  # Peak traffic times
            base_rpm = 2500
        else:
            base_rpm = 1800
        engine_rpm = base_rpm + np.random.normal(0, 300)
        engine_rpm = max(1000, min(engine_rpm, 5000))
        
        # Oil pressure (decreases with wear/age)
        age_years = (datetime.now() - datetime(vehicle['manufacturing_year'], 1, 1)).days / 365
        base_oil_pressure = 50 - (age_years * 1.5)
        oil_pressure = base_oil_pressure + np.random.normal(0, 2)
        oil_pressure = max(20, min(oil_pressure, 60))
        
        # Coolant temperature
        base_coolant = 95 + (time_factor * 10)
        coolant_temp = base_coolant + np.random.normal(0, 3)
        coolant_temp = max(85, min(coolant_temp, 120))
        
        # ============ TRANSMISSION SENSORS ============
        transmission_fluid_temp = 88 + (time_factor * 15) + np.random.normal(0, 2)
        transmission_fluid_temp = max(80, min(transmission_fluid_temp, 110))
        
        # ============ ELECTRICAL SYSTEM ============
        # Battery voltage (degrades over time)
        base_voltage = 13.8 - (age_years * 0.3)
        battery_voltage = base_voltage + np.random.normal(0, 0.1)
        battery_voltage = max(11.0, min(battery_voltage, 14.5))
        
        # ============ FUEL SYSTEM ============
        # Fuel efficiency (worsens with maintenance neglect)
        base_fuel_eff = 14.2
        fuel_eff = base_fuel_eff - (degradation_factor * 2) + np.random.normal(0, 0.3)
        fuel_eff = max(10.0, min(fuel_eff, 16.0))
        
        # ============ DIAGNOSTICS ============
        # Error codes (increase if maintenance neglected)
        num_error_codes = int(degradation_factor * 5) + np.random.randint(0, 2)
        
        return {
            'timestamp': timestamp,
            'vehicle_id': vehicle['vehicle_id'],
            'registration': vehicle['registration'],
            'model': vehicle['model'],
            'odometer_km': vehicle['current_odometer_km'] + (day * vehicle['avg_km_per_day']),
            
            # Brake system
            'brake_pad_thickness_mm': brake_pad_thickness,
            'brake_temperature_celsius': brake_temp,
            
            # Engine
            'engine_rpm': engine_rpm,
            'oil_pressure_psi': oil_pressure,
            'coolant_temperature_celsius': coolant_temp,
            
            # Transmission
            'transmission_fluid_temperature': transmission_fluid_temp,
            
            # Electrical
            'battery_voltage': battery_voltage,
            
            # Fuel
            'fuel_efficiency_kmpl': fuel_eff,
            
            # Metadata
            'brake_pad_supplier': vehicle['brake_pad_supplier'],
            'batch_manufacturing': vehicle['batch_manufacturing'],
            'usage_type': vehicle['usage_type'],
            'num_error_codes': num_error_codes,
            'day_of_simulation': day,
        }

# Usage
if __name__ == "__main__":
    from fleet_config import FleetConfiguration
    
    fleet = FleetConfiguration(num_vehicles=5000)
    fleet_df = fleet.get_fleet_summary()
    
    simulator = SensorSimulator(fleet_df, days=365, readings_per_day=24)
    sensor_data = simulator.generate_sensor_stream()
    
    print(f"\nGenerated {len(sensor_data):,} sensor records")
    print(sensor_data.head(10))

               


def project_to_full_year(self, sensor_df_90days):
    """
    Project 90-day data to estimate full-year behavior
    for visualization and business case without generating all 365 days
    """
    print("\nProjecting 90-day data to full-year estimates...")
    
    # Group by vehicle and calculate degradation rate
    vehicle_stats = sensor_df_90days.groupby('vehicle_id').agg({
        'brake_pad_thickness_mm': ['min', 'max', 'mean'],
        'engine_rpm': 'mean',
        'oil_pressure_psi': 'min',
        'battery_voltage': 'min',
    }).reset_index()
    
    # Calculate degradation rates (per day)
    brake_degradation_rate = (
        sensor_df_90days.groupby('vehicle_id')['brake_pad_thickness_mm']
        .apply(lambda x: (x.iloc[0] - x.iloc[-1]) / 90)  # Change over 90 days
    )
    
    # Project to 365 days
    projected_data = []
    
    for vehicle_id in sensor_df_90days['vehicle_id'].unique():
        vehicle_data = sensor_df_90days[sensor_df_90days['vehicle_id'] == vehicle_id]
        
        # Last reading in 90-day sample
        last_reading = vehicle_data.iloc[-1].copy()
        
        # Estimate degradation for remaining 275 days
        days_remaining = 365 - 90
        
        # Brake pad: linear extrapolation
        estimated_brake_at_365 = last_reading['brake_pad_thickness_mm'] - \
                                (brake_degradation_rate[vehicle_id] * days_remaining)
        estimated_brake_at_365 = max(0.5, estimated_brake_at_365)
        
        projected_data.append({
            'vehicle_id': vehicle_id,
            'days_90_brake_pad': last_reading['brake_pad_thickness_mm'],
            'projected_365_brake_pad': estimated_brake_at_365,
            'degradation_rate_per_day': brake_degradation_rate[vehicle_id],
            'expected_failure_day': self._calculate_failure_day(
                last_reading['brake_pad_thickness_mm'],
                brake_degradation_rate[vehicle_id]
            ),
        })
    
    projection_df = pd.DataFrame(projected_data)
    return projection_df

def _calculate_failure_day(self, current_pad_thickness, degradation_rate):
    """
    Calculate when brake pad will fail (reach 0.5mm threshold)
    """
    if degradation_rate <= 0:
        return 999  # No failure expected
    
    days_until_failure = (current_pad_thickness - 0.5) / degradation_rate
    return int(max(1, min(365, days_until_failure)))


    