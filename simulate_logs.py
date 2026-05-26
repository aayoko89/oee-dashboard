import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set a random seed so we get the same data every time we run this
# Without this, the numbers would be different every run
random.seed(42)
np.random.seed(42)

# ── STEP 1: Define our machines and shift schedule ───────────────────
machines   = ['M-001', 'M-002', 'M-003']
start_date = datetime(2026, 1, 1)  # start from January 1st 2026
days       = 30                     # simulate 30 days of data
hours_per_shift = 8                 # each shift is 8 hours long

# ── STEP 2: Generate one row of data per machine per hour ────────────
# Every row represents one hour of one machine running
rows = []

for day in range(days):
    for shift_hour in range(hours_per_shift):
        timestamp = start_date + timedelta(days=day, hours=shift_hour)

        for machine in machines:

            # planned_time = how many minutes the machine was supposed to run
            # Every hour it should run 60 minutes
            planned_time = 60

            # run_time = how many minutes it actually ran
            # Sometimes machines stop for breakdowns or changeovers
            # random.randint(45, 60) picks a random number between 45 and 60
            run_time = random.randint(45, 60)

            # ideal_rate = how many parts per hour the machine should make
            # at full speed
            ideal_rate = 100

            # actual_output = how many parts it actually made
            # Sometimes it runs slower than ideal
            actual_output = random.randint(70, 100)

            # good_parts = how many of those parts were not defective
            # Some parts always come out wrong
            good_parts = random.randint(
                int(actual_output * 0.90),  # at least 90% good
                actual_output               # at most 100% good
            )

            rows.append({
                'timestamp':     timestamp,
                'machine_id':    machine,
                'planned_time':  planned_time,
                'run_time':      run_time,
                'ideal_rate':    ideal_rate,
                'actual_output': actual_output,
                'good_parts':    good_parts
            })

# ── STEP 3: Turn the list of rows into a pandas DataFrame ───────────
# A DataFrame is like an Excel spreadsheet in Python
df = pd.DataFrame(rows)

# ── STEP 4: Save it to a CSV file ───────────────────────────────────
# CSV = Comma Separated Values — like a simple spreadsheet
df.to_csv('machine_logs.csv', index=False)

print(f"Generated {len(df)} rows of machine log data")
print(f"Date range: {df['timestamp'].min()} to {df['timestamp'].max()}")
print(f"Machines: {df['machine_id'].unique()}")
print("\nFirst 5 rows:")
print(df.head())