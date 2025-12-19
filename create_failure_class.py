import pandas as pd
import numpy as np

# 1) Load existing ML sample
df = pd.read_csv("visualization_data/04_ml_training_sample.csv")


# 2) Start with NO_FAILURE
df["failure_class"] = 0

# We only classify rows where a failure happens at that time
fail_mask = df["has_failure"] == 1

# 3) Basic heuristics to split failure rows into types
brake_fail = fail_mask & (
    (df["brake_pad_thickness_mm"] < 3.0) |
    (df["brake_temperature_celsius"] > 150)
)

engine_fail = fail_mask & ~brake_fail & (
    (df["oil_pressure_psi"] < 30) |
    (df["coolant_temperature_celsius"] > 105) |
    (df["fuel_efficiency_kmpl"] < 8.0)
)

battery_fail = fail_mask & ~brake_fail & ~engine_fail & (
    df["battery_voltage"] < 12.0
)

# 4) Assign base classes
df.loc[brake_fail,  "failure_class"] = 1  # BRAKE_FAILURE
df.loc[engine_fail, "failure_class"] = 2  # ENGINE_DEGRADATION
df.loc[battery_fail,"failure_class"] = 3  # BATTERY_ISSUE

# 5) MULTIPLE_FAILURES if >1 condition at once
multi_mask = fail_mask & (
    brake_fail.astype(int) +
    engine_fail.astype(int) +
    battery_fail.astype(int)
    >= 2
)
df.loc[multi_mask, "failure_class"] = 4

# 6) Optional: add small noise so it’s not perfectly separable
rng = np.random.default_rng(42)
flip_idx = rng.choice(df.index[df["failure_class"] != 0], size=int(0.02 * df["failure_class"].ne(0).sum()), replace=False)
# randomly downgrade a few MULTIPLE to single‑type for realism
df.loc[flip_idx, "failure_class"] = rng.choice([1, 2, 3], size=len(flip_idx))

# 7) Save back
df.to_csv("04_ml_training_sample.csv", index=False)

# Quick check
print("failure_class distribution:")
print(df["failure_class"].value_counts(normalize=True))
