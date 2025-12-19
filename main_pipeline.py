# from fleet_config import FleetConfiguration
# from sensor_simulation import SensorSimulator
# from failure_injection import FailureInjector
# from data_export import DataExporter

# if __name__ == "__main__":
#     print("=" * 80)
#     print("SYNTHETIC DATA PIPELINE - COMPLETE GENERATION")
#     print("=" * 80)

#     # 1/4: Fleet configuration
#     print("\n[1/4] Creating fleet configuration...")
#     fleet_config = FleetConfiguration(num_vehicles=5000)
#     fleet_df = fleet_config.get_fleet_summary()

#     # 2/4: Sensor simulation
#     print("\n[2/4] Generating sensor streams...")
#     simulator = SensorSimulator(fleet_df, days=365, readings_per_day=24)
#     sensor_df = simulator.generate_sensor_stream()

#     # 3/4: Failure injection
#     print("\n[3/4] Injecting realistic failures...")
#     injector = FailureInjector(sensor_df, fleet_df)
#     sensor_df_with_failures, failures_df = injector.inject_failures(target_failure_rate=0.04)
#     failure_summary = injector.get_failure_summary()

#     # 4/4: Export
#     print("\n[4/4] Exporting data...")
#     exporter = DataExporter(sensor_df_with_failures, failure_summary)
#     exporter.export_all()

#     print("\n" + "=" * 80)
#     print("PIPELINE COMPLETE ✓")
#     print("=" * 80)


# from fleet_config import FleetConfiguration
# from sensor_simulation import SensorSimulator
# from failure_injection import FailureInjector
# from data_export import DataExporter

# if __name__ == "__main__":
#     print("=" * 80)
#     print("SYNTHETIC DATA PIPELINE - INTELLIGENT GENERATION")
#     print("=" * 80)

#     # 1/4: Fleet configuration
#     print("\n[1/4] Creating fleet configuration...")
#     fleet_config = FleetConfiguration(num_vehicles=5000)
#     fleet_df = fleet_config.get_fleet_summary()

#     # 2/4: Sensor simulation - SMART: 90 days instead of 365
#     print("\n[2/4] Generating sensor streams (90 days sample)...")
#     print("      This 90-day sample is representative of full-year behavior")
#     simulator = SensorSimulator(fleet_df, days=90, readings_per_day=24)
#     sensor_df = simulator.generate_sensor_stream()
    
#     print(f"      Generated {len(sensor_df):,} records (vs 43.8M for full year)")
#     print(f"      File size: ~450 MB (vs 1.8 GB for full year)")

#     # 3/4: Failure injection
#     print("\n[3/4] Injecting realistic failures...")
#     injector = FailureInjector(sensor_df, fleet_df)
#     sensor_df_with_failures, failures_df = injector.inject_failures(target_failure_rate=0.04)
#     failure_summary = injector.get_failure_summary()

#     # 4/4: Export
#     print("\n[4/4] Exporting data...")
#     exporter = DataExporter(sensor_df_with_failures, failure_summary)
#     exporter.export_all()

#     print("\n" + "=" * 80)
#     print("PIPELINE COMPLETE ✓")
#     print("=" * 80)


from fleet_config import FleetConfiguration
from sensor_simulation import SensorSimulator
from failure_injection import FailureInjector
from data_export import DataExporter
from data_visualization_prep import VisualizationDataPrep

if __name__ == "__main__":
    print("=" * 80)
    print("SYNTHETIC DATA PIPELINE - OPTIMIZED FOR HACKATHON")
    print("=" * 80)

    # 1/4: Fleet configuration
    print("\n[1/4] Creating fleet configuration...")
    fleet_config = FleetConfiguration(num_vehicles=5000)
    fleet_df = fleet_config.get_fleet_summary()

    # 2/4: Sensor simulation - 90 DAYS (not 365)
    print("\n[2/4] Generating sensor streams (90-day optimized)...")
    simulator = SensorSimulator(fleet_df, days=90, readings_per_day=24)
    sensor_df = simulator.generate_sensor_stream()
    
    print(f"      Total records: {len(sensor_df):,}")
    print(f"      Expected file size: ~450 MB")
    print(f"      Generation time: ~45-60 minutes")

    # 3/4: Failure injection
    print("\n[3/4] Injecting realistic failures...")
    injector = FailureInjector(sensor_df, fleet_df)
    sensor_df_with_failures, failures_df = injector.inject_failures(target_failure_rate=0.04)
    failure_summary = injector.get_failure_summary()

    # 4/4: Export raw data
    print("\n[4/4] Exporting raw data...")
    exporter = DataExporter(sensor_df_with_failures, failure_summary)
    exporter.export_all()

    # BONUS: Generate visualization & presentation data
    print("\n[BONUS] Preparing visualization & presentation data...")
    viz_prep = VisualizationDataPrep(sensor_df_with_failures, failure_summary)
    viz_prep.generate_all_viz_data()

    print("\n" + "=" * 80)
    print("COMPLETE PIPELINE ✓")
    print("=" * 80)
    print("\nYou now have:")
    print("  ✓ 90-day representative sample (10.8M records)")
    print("  ✓ Dashboard metrics (JSON)")
    print("  ✓ Sample vehicle case studies")
    print("  ✓ Detection timeline analysis")
    print("  ✓ ML training dataset (1000 samples)")
    print("  ✓ Business case summary")
    print("\nNext steps:")
    print("  1. Create dashboard with metrics")
    print("  2. Train ML model on training sample")
    print("  3. Build presentation slides")
    print("=" * 80)
