# OEE Dashboard 🏭

Calculates and visualizes Overall Equipment Effectiveness (OEE) 
for 3 factory machines over 30 days using simulated machine log data.

## What is OEE?
OEE = Availability × Performance × Quality
- World class target: 85%+
- Industry average: ~60%

## Results
| Machine | Availability | Performance | Quality | OEE |
|---------|-------------|-------------|---------|-----|
| M-001   | ~87%        | ~85%        | ~96%    | 71.3% |
| M-002   | ~86%        | ~84%        | ~96%    | 69.6% |
| M-003   | ~87%        | ~85%        | ~96%    | 71.0% |

## Dashboard Features
- Daily OEE trend over 30 days per machine
- OEE component breakdown (Availability, Performance, Quality)
- Availability trend chart
- Average OEE summary with percentage labels
- World class target line at 85%

## Tech Stack
- Python
- pandas & numpy
- Plotly (interactive charts)
- SQLAlchemy + SQLite
- Simulated factory machine logs

## How to run
1. conda activate oee-dashboard
2. python simulate_logs.py
3. python calculate_oee.py
4. python dashboard.py