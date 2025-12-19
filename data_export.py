import pandas as pd
import numpy as np
from datetime import datetime
import os

class DataExporter:
    """
    Export synthetic data in multiple formats for different use cases
    """
    
    def __init__(self, sensor_df, failures_df):
        self.sensor_df = sensor_df
        self.failures_df = failures_df
        self.export_dir = './synthetic_data'
        
        # Create export directory
        os.makedirs(self.export_dir, exist_ok=True)
    
    def export_all(self):
        """
        Export data in all required formats
        """
        print("Exporting synthetic data...")
        
        # 1. Full sensor stream (CSV)
        self._export_sensor_csv()
        
        # 2. Aggregated daily summaries (CSV)
        self._export_daily_aggregates()
        
        # 3. Failure ground truth (CSV)
        self._export_failures()
        
        # 4. Validation statistics (JSON)
        self._export_validation_stats()
        
        # 5. Dashboard data (JSON - for easy visualization)
        self._export_dashboard_data()
        
        print(f"✓ All data exported to {self.export_dir}/")
    
    def _export_sensor_csv(self):
        """
        Export full 1.825M record sensor stream
        """
        filename = os.path.join(self.export_dir, '01_sensor_stream_full.csv')
        self.sensor_df.to_csv(filename, index=False)
        print(f"✓ Full sensor stream: {filename}")
        print(f"  Size: {len(self.sensor_df):,} records, {self.sensor_df.memory_usage(deep=True).sum() / 1e6:.1f} MB")
    
    def _export_daily_aggregates(self):
        """
        Export aggregated daily statistics per vehicle
        (More efficient for analysis)
        """
        # Group by vehicle and day, calculate daily statistics
        daily_agg = self.sensor_df.groupby(['vehicle_id', 'day_of_simulation']).agg({
            'brake_pad_thickness_mm': ['min', 'mean', 'std'],
            'brake_temperature_celsius': ['max', 'mean'],
            'oil_pressure_psi': ['min', 'mean'],
            'engine_rpm': ['mean', 'max'],
            'coolant_temperature_celsius': 'mean',
            'battery_voltage': ['min', 'mean'],
            'fuel_efficiency_kmpl': 'mean',
            'num_error_codes': 'max',
        }).reset_index()
        
        # Flatten column names
        daily_agg.columns = ['_'.join(col).strip('_') if col[1] else col[0] 
                            for col in daily_agg.columns.values]
        
        filename = os.path.join(self.export_dir, '02_daily_aggregates.csv')
        daily_agg.to_csv(filename, index=False)
        print(f"✓ Daily aggregates: {filename}")
        print(f"  Size: {len(daily_agg):,} records")
    
    def _export_failures(self):
        """
        Export failure ground truth
        """
        filename = os.path.join(self.export_dir, '03_failure_ground_truth.csv')
        self.failures_df.to_csv(filename, index=False)
        print(f"✓ Failure ground truth: {filename}")
        print(f"  Total failures: {len(self.failures_df)}")
    
    def _export_validation_stats(self):
        """
        Export statistics for validation
        """
        stats = {
            'generation_timestamp': datetime.now().isoformat(),
            'total_records': len(self.sensor_df),
            'total_vehicles': self.sensor_df['vehicle_id'].nunique(),
            'days_simulated': 365,
            'readings_per_vehicle': len(self.sensor_df) // self.sensor_df['vehicle_id'].nunique(),
            'total_failures': len(self.failures_df),
            'failure_rate': len(self.failures_df) / self.sensor_df['vehicle_id'].nunique(),
            'sensor_statistics': {
                'brake_pad_thickness_mm': {
                    'min': float(self.sensor_df['brake_pad_thickness_mm'].min()),
                    'max': float(self.sensor_df['brake_pad_thickness_mm'].max()),
                    'mean': float(self.sensor_df['brake_pad_thickness_mm'].mean()),
                    'std': float(self.sensor_df['brake_pad_thickness_mm'].std()),
                },
                'oil_pressure_psi': {
                    'min': float(self.sensor_df['oil_pressure_psi'].min()),
                    'max': float(self.sensor_df['oil_pressure_psi'].max()),
                    'mean': float(self.sensor_df['oil_pressure_psi'].mean()),
                },
                'battery_voltage': {
                    'min': float(self.sensor_df['battery_voltage'].min()),
                    'max': float(self.sensor_df['battery_voltage'].max()),
                    'mean': float(self.sensor_df['battery_voltage'].mean()),
                },
            }
        }
        
        import json
        filename = os.path.join(self.export_dir, '04_validation_stats.json')
        with open(filename, 'w') as f:
            json.dump(stats, f, indent=2)
        print(f"✓ Validation stats: {filename}")
    
    def _export_dashboard_data(self):
        """
        Export pre-aggregated data for dashboard visualization
        (Fleet overview, failure distribution, etc.)
        """
        import json
        
        # Fleet overview
        fleet_overview = {
            'total_vehicles': int(self.sensor_df['vehicle_id'].nunique()),
            'vehicles_with_failures': int(len(self.failures_df)),
            'failure_rate_percent': float(len(self.failures_df) / self.sensor_df['vehicle_id'].nunique() * 100),
            'critical_vehicles': int((self.sensor_df['brake_pad_thickness_mm'] < 2.0).groupby(
                self.sensor_df['vehicle_id']).any().sum()),
            'by_model': self.sensor_df.groupby('model')['vehicle_id'].nunique().to_dict(),
            'by_failure_type': self.failures_df['failure_type'].value_counts().to_dict(),
        }
        
        filename = os.path.join(self.export_dir, '05_dashboard_data.json')
        with open(filename, 'w') as f:
            json.dump(fleet_overview, f, indent=2)
        print(f"✓ Dashboard data: {filename}")

# Master script: generate everything
if __name__ == "__main__":
    print("=" * 80)
    print("SYNTHETIC DATA PIPELINE - COMPLETE GENERATION")
    print("=" * 80)
    
    # Step 1: Fleet configuration
    print("\n[1/4] Creating fleet configuration...")
    from fleet_config import FleetConfiguration
    fleet_config = FleetConfiguration(num_vehicles=5000)
    fleet_df = fleet_config.get_fleet_summary()
    
    # Step 2: Sensor simulation
    print("\n[2/4] Generating sensor streams...")
    from sensor_simulation import SensorSimulator
    simulator = SensorSimulator(fleet_df, days=365, readings_per_day=24)
    sensor_df = simulator.generate_sensor_stream()
    
    # Step 3: Failure injection
    print("\n[3/4] Injecting realistic failures...")
    from failure_injection import FailureInjector
    injector = FailureInjector(sensor_df, fleet_df)
    sensor_df_with_failures, failures_df = injector.inject_failures(target_failure_rate=0.04)
    failure_summary = injector.get_failure_summary()
    
    # Step 4: Export
    print("\n[4/4] Exporting data...")
    exporter = DataExporter(sensor_df_with_failures, failure_summary)
    exporter.export_all()
    
    print("\n" + "=" * 80)
    print("PIPELINE COMPLETE ✓")
    print("=" * 80)
