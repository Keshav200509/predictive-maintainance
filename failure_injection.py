import pandas as pd
import numpy as np

class FailureInjector:
    """
    Injects realistic failure patterns into the sensor data
    """
    
    def __init__(self, sensor_df, fleet_df):
        self.sensor_df = sensor_df.copy()
        self.fleet_df = fleet_df
        self.failures_injected = []
    
    def inject_failures(self, target_failure_rate=0.04):
        """
        Inject failures into ~200 vehicles (4% of 5000)
        Failures must be REALISTIC:
        - Gradual degradation (not sudden)
        - Tied to supplier/batch
        - Correlate with other sensors
        - Have clear RCA (Root Cause Analysis)
        """
        
        num_failures = int(len(self.fleet_df) * target_failure_rate)
        failure_vehicles = np.random.choice(
            self.fleet_df['vehicle_id'].values,
            size=num_failures,
            replace=False
        )
        
        print(f"Injecting {num_failures} failures...")
        
        for vehicle_id in failure_vehicles:
            self._inject_single_failure(vehicle_id)
        
        return self.sensor_df, self.failures_injected
    
    def _inject_single_failure(self, vehicle_id):
        """
        Inject ONE failure pattern into ONE vehicle
        """
        
        # Get vehicle profile
        vehicle = self.fleet_df[self.fleet_df['vehicle_id'] == vehicle_id].iloc[0]
        
        # Failure type depends on supplier batch and usage
        if vehicle['brake_pad_supplier'] == 'Supplier_X':
            failure_type = 'BRAKE_PAD_WEAR'
            failure_day = np.random.randint(200, 280)  # Supplier X fails earlier
        elif vehicle['usage_type'] == 'Highway':
            failure_type = 'ENGINE_OIL_PRESSURE_DROP'
            failure_day = np.random.randint(250, 300)
        else:
            failure_type = 'BATTERY_VOLTAGE_DROP'
            failure_day = np.random.randint(280, 320)
        
        # Get records for this vehicle starting from failure_day
        vehicle_mask = (self.sensor_df['vehicle_id'] == vehicle_id) & \
                      (self.sensor_df['day_of_simulation'] >= failure_day)
        
        if failure_type == 'BRAKE_PAD_WEAR':
            # Accelerate brake pad wear
            self.sensor_df.loc[vehicle_mask, 'brake_pad_thickness_mm'] = \
                self.sensor_df.loc[vehicle_mask, 'brake_pad_thickness_mm'] * 0.6
            
            # Increase brake temperature (worn pads = hotter)
            self.sensor_df.loc[vehicle_mask, 'brake_temperature_celsius'] = \
                self.sensor_df.loc[vehicle_mask, 'brake_temperature_celsius'] * 1.3
            
            # Ensure failure by day 320
            actual_failure_day = failure_day + np.random.randint(20, 60)
            mask_failure = (self.sensor_df['vehicle_id'] == vehicle_id) & \
                          (self.sensor_df['day_of_simulation'] >= actual_failure_day)
            self.sensor_df.loc[mask_failure, 'brake_pad_thickness_mm'] = \
                np.random.uniform(0.1, 0.8, mask_failure.sum())
        
        elif failure_type == 'ENGINE_OIL_PRESSURE_DROP':
            # Oil pressure drops sharply
            self.sensor_df.loc[vehicle_mask, 'oil_pressure_psi'] = \
                self.sensor_df.loc[vehicle_mask, 'oil_pressure_psi'] * 0.5
            
            actual_failure_day = failure_day + np.random.randint(20, 60)
            mask_failure = (self.sensor_df['vehicle_id'] == vehicle_id) & \
                          (self.sensor_df['day_of_simulation'] >= actual_failure_day)
            self.sensor_df.loc[mask_failure, 'oil_pressure_psi'] = \
                np.random.uniform(15, 25, mask_failure.sum())
        
        elif failure_type == 'BATTERY_VOLTAGE_DROP':
            # Battery voltage degrades
            self.sensor_df.loc[vehicle_mask, 'battery_voltage'] = \
                self.sensor_df.loc[vehicle_mask, 'battery_voltage'] * 0.8
            
            actual_failure_day = failure_day + np.random.randint(20, 60)
            mask_failure = (self.sensor_df['vehicle_id'] == vehicle_id) & \
                          (self.sensor_df['day_of_simulation'] >= actual_failure_day)
            self.sensor_df.loc[mask_failure, 'battery_voltage'] = \
                np.random.uniform(10.5, 11.5, mask_failure.sum())
        
        # Record failure
        self.failures_injected.append({
            'vehicle_id': vehicle_id,
            'registration': vehicle['registration'],
            'failure_type': failure_type,
            'failure_day': failure_day,
            'actual_failure_day': actual_failure_day,
            'batch': vehicle['batch_manufacturing'],
            'supplier': vehicle['brake_pad_supplier'],
            'usage_type': vehicle['usage_type'],
            'rca': f"{failure_type} due to {vehicle['brake_pad_supplier']} - {vehicle['usage_type']} usage"
        })
    
    def get_failure_summary(self):
        """
        Display failure injection summary
        """
        failure_df = pd.DataFrame(self.failures_injected)
        
        print("=" * 80)
        print("FAILURE INJECTION SUMMARY")
        print("=" * 80)
        print(f"Total Failures Injected: {len(failure_df)}")
        print(f"\nFailure Distribution by Type:")
        print(failure_df['failure_type'].value_counts())
        print(f"\nFailure Distribution by Supplier:")
        print(failure_df['supplier'].value_counts())
        print(f"\nFailure Distribution by Batch:")
        print(failure_df['batch'].value_counts())
        print("\nSample Failures:")
        print(failure_df[['vehicle_id', 'registration', 'failure_type', 'actual_failure_day']].head(10))
        print("=" * 80)
        
        return failure_df

    RISK_WINDOW_HOURS = 24 * 7   # look back 7 days for risk
FAILURE_HORIZON_HOURS = 24 * 7  # label: failure in next 7 days

def compute_risk_scores(df_all: pd.DataFrame, fleet_cfg: pd.DataFrame) -> pd.DataFrame:
    df = df_all.merge(
        fleet_cfg[["vehicle_id", "driver_aggressiveness", "road_quality",
                   "load_factor", "maintenance_quality"]],
        on="vehicle_id",
        how="left",
    )

    df = df.sort_values(["vehicle_id", "timestamp"])
    df["failure_type_future"] = "NO_FAILURE"

    for vid, group in df.groupby("vehicle_id"):
        g = group.copy()
        g = g.sort_values("timestamp")

        # rolling stats over last 7 days (risk window)
        window = f"{RISK_WINDOW_HOURS}H"
        g.set_index("timestamp", inplace=True)

        # example: brake risk – thin pads + hot brakes
        g["brake_risk"] = (
            (10 - g["brake_pad_thickness_mm"]).clip(lower=0) / 10.0
            + (g["brake_temperature_celsius"] - 100).clip(lower=0) / 80.0
        )

        # engine risk – low oil + high coolant
        g["engine_risk"] = (
            (40 - g["oil_pressure_psi"]).clip(lower=0) / 30.0
            + (g["coolant_temperature_celsius"] - 95).clip(lower=0) / 30.0
        )

        # battery risk – low voltage
        g["battery_risk"] = (12.5 - g["battery_voltage"]).clip(lower=0) / 1.5

        # rolling mean risk
        g["brake_risk_roll"] = g["brake_risk"].rolling(window=RISK_WINDOW_HOURS, min_periods=6).mean()
        g["engine_risk_roll"] = g["engine_risk"].rolling(window=RISK_WINDOW_HOURS, min_periods=6).mean()
        g["battery_risk_roll"] = g["battery_risk"].rolling(window=RISK_WINDOW_HOURS, min_periods=6).mean()

        # convert back to normal index
        g.reset_index(inplace=True)

        # now probabilistically sample failures in future horizon
        fail_flags = np.zeros(len(g), dtype=bool)
        fail_types = np.array(["NO_FAILURE"] * len(g), dtype=object)

        for i in range(len(g)):
            # skip last HORIZON window because no "future" data
            if i + FAILURE_HORIZON_HOURS >= len(g):
                continue

            br = g.loc[i, "brake_risk_roll"]
            er = g.loc[i, "engine_risk_roll"]
            brt = g.loc[i, "battery_risk_roll"]

            # simple combined risk
            p_brake = min(0.25, br * 0.15)
            p_engine = min(0.20, er * 0.12)
            p_batt = min(0.15, brt * 0.15)

            # random failures according to probabilities
            r = np.random.rand()
            if r < p_brake:
                fail_types[i] = "BRAKE_FAILURE"
                fail_flags[i : i + FAILURE_HORIZON_HOURS] = True  # mark window
            elif r < p_brake + p_engine:
                fail_types[i] = "ENGINE_DEGRADATION"
                fail_flags[i : i + FAILURE_HORIZON_HOURS] = True
            elif r < p_brake + p_engine + p_batt:
                fail_types[i] = "BATTERY_ISSUE"
                fail_flags[i : i + FAILURE_HORIZON_HOURS] = True

        # mark multiple failures if more than one type occurred for same index
        # here: if already had a different non-NO type in that horizon
        # for simplicity, treat any overlap as MULTIPLE_FAILURES later

        # Attach back
        g["failure_type_future"] = fail_types

        df.loc[g.index, "failure_type_future"] = g["failure_type_future"].values

    return df


# Usage
if __name__ == "__main__":
    from fleet_config import FleetConfiguration
    from sensor_simulation import SensorSimulator
    
    fleet = FleetConfiguration(num_vehicles=5000)
    fleet_df = fleet.get_fleet_summary()
    
    simulator = SensorSimulator(fleet_df, days=365, readings_per_day=24)
    sensor_data = simulator.generate_sensor_stream()
    
    injector = FailureInjector(sensor_data, fleet_df)
    sensor_data_with_failures, failures = injector.inject_failures(target_failure_rate=0.04)
    failure_summary = injector.get_failure_summary()
