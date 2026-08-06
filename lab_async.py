import time  # kept for completeness; not required for the calculation

raw_logs = [24.5, 26.0, -999.0, 25.5, -999.0, 28.0]

# Compute mean using only valid (non-sentinel) readings
valid = [x for x in raw_logs if x != -999.0]
mean_val = sum(valid) / len(valid)

# Reconstruct the list, replacing sentinels with the correct mean
imputed_logs = [x if x != -999.0 else mean_val for x in raw_logs]
print("Imputed Logs:", imputed_logs)

S = [85.0, 92.0, 88.0, 95.0]
W = [0.20, 0.30, 0.20, 0.30]

final_grade = sum(s * w for s, w in zip(S, W))
print("final upgrade: ",final_grade)


import pandas as pd

# Sample DataFrame (for testing)
df = pd.DataFrame({
    "student_id": ["2024-001", "2024-002", "2024-003", "2024-004", "2024-005"],
    "program": ["BSIT", "BSCS", "BSBA", "BSIT", "BSCS"],
    "gpa": [3.75, 3.40, 3.80, 3.60, 3.90],
    "attendance_pct": [95.0, 88.0, 92.0, 91.0, 97.0],
    "disciplinary_flag": [False, False, True, False, False]
})

# Challenge 3.1 – the required filtering statement
filtered_df = df[
    (df["program"].isin(["BSIT", "BSCS"])) &
    (df["gpa"] >= 3.50) &
    (df["attendance_pct"] >= 90.0) &
    (df["disciplinary_flag"] == False)
]

print(filtered_df)