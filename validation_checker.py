

def validate_synthetic_data(sensor_df, failures_df):
    """
    Comprehensive data quality checks
    """
    
    print("Running Data Quality Validation...\n")
    
    checks = {
        "✓ No missing values": sensor_df.isnull().sum().sum() == 0,
        
        "✓ Brake pad thickness realistic": (
            (sensor_df['brake_pad_thickness_mm'] >= 0.5) & 
            (sensor_df['brake_pad_thickness_mm'] <= 10.5)
        ).all(),
        
        "✓ Engine RPM in range": (
            (sensor_df['engine_rpm'] >= 1000) & 
            (sensor_df['engine_rpm'] <= 5500)
        ).all(),
        
        "✓ Oil pressure in range": (
            (sensor_df['oil_pressure_psi'] >= 15) & 
            (sensor_df['oil_pressure_psi'] <= 65)
        ).all(),
        
        "✓ Battery voltage realistic": (
            (sensor_df['battery_voltage'] >= 10.5) & 
            (sensor_df['battery_voltage'] <= 15.0)
        ).all(),
        
        "✓ Supplier batch correlation": (
            (failures_df[failures_df['supplier'] == 'Supplier_X'].shape[0] > 
             failures_df[failures_df['supplier'] == 'Supplier_B'].shape[0])
        ),
        
        "✓ Failure rate ~4%": (
            (len(failures_df) / sensor_df['vehicle_id'].nunique()) >= 0.035
        ) and (
            (len(failures_df) / sensor_df['vehicle_id'].nunique()) <= 0.045
        ),
    }
    
    for check, result in checks.items():
        status = "PASS" if result else "FAIL"
        print(f"{check}: {status}")
    
    all_passed = all(checks.values())
    print(f"\nOverall: {'ALL CHECKS PASSED ✓' if all_passed else 'SOME CHECKS FAILED ✗'}")
    
    return all_passed
