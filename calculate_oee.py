import pandas as pd
import numpy as np
from sqlalchemy import create_engine

# ── STEP 1: Load the machine logs we just created ────────────────────
df = pd.read_csv('machine_logs.csv', parse_dates=['timestamp'])

print("Loaded", len(df), "rows of machine log data")

# ── STEP 2: Calculate the 3 OEE components ──────────────────────────

# AVAILABILITY = how much of planned time was the machine running?
# Example: ran 48 minutes out of 60 planned = 48/60 = 0.80 = 80%
df['availability'] = (df['run_time'] / df['planned_time']).round(3)

# PERFORMANCE = was the machine running at full speed?
# Example: made 70 parts but ideal is 100 per hour = 70/100 = 0.70 = 70%
df['performance'] = (df['actual_output'] / df['ideal_rate']).round(3)

# QUALITY = what fraction of output was good (not defective)?
# Example: 67 good parts out of 70 total = 67/70 = 0.957 = 95.7%
df['quality'] = (df['good_parts'] / df['actual_output']).round(3)

# OEE = all three multiplied together
# This is the single number that tells you overall machine health
# World class = above 0.85
# Most factories = around 0.60
df['oee'] = (df['availability'] * 
             df['performance'] * 
             df['quality']).round(3)

# ── STEP 3: Add a date column for easier grouping later ──────────────
df['date'] = df['timestamp'].dt.date

# ── STEP 4: Save to a local SQLite database ──────────────────────────
# SQLite is a simple database that saves as a single file
# No installation needed — perfect for our project
# create_engine sets up the connection to the database file
engine = create_engine('sqlite:///oee_data.db')

# to_sql saves our DataFrame into the database as a table
# if_exists='replace' means overwrite any existing data
df.to_sql('oee_metrics', engine, if_exists='replace', index=False)

print("OEE metrics saved to oee_data.db")
print("\nAverage OEE by machine:")
print(df.groupby('machine_id')['oee'].mean().round(3))
print("\nSample OEE data:")
print(df[['timestamp', 'machine_id', 'availability',
          'performance', 'quality', 'oee']].head(6))