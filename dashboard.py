import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sqlalchemy import create_engine

# ── STEP 1: Load OEE data from the database ─────────────────────────
# We connect to the same database file we created in calculate_oee.py
engine = create_engine('sqlite:///oee_data.db')
df = pd.read_sql('SELECT * FROM oee_metrics', engine)
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = pd.to_datetime(df['date'])

# ── STEP 2: Calculate daily averages per machine ─────────────────────
# Instead of showing every single hour (720 rows)
# we group by day and machine and take the average
# This makes the charts cleaner and easier to read
daily = (df.groupby(['date', 'machine_id'])
           .agg(
               oee=('oee', 'mean'),
               availability=('availability', 'mean'),
               performance=('performance', 'mean'),
               quality=('quality', 'mean')
           )
           .round(3)
           .reset_index())

# ── STEP 3: Build the dashboard with 4 charts ────────────────────────
# make_subplots creates a grid of charts
# rows=2, cols=2 means 2 rows and 2 columns = 4 charts total
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        'Daily OEE by Machine',
        'OEE Components - Today',
        'Availability Trend',
        'Average OEE Summary'
    )
)

# Colors for each machine so they are easy to tell apart
colors = {'M-001': '#1D9E75', 'M-002': '#185FA5', 'M-003': '#E24B4A'}

# ── CHART 1: Daily OEE line chart (top left) ─────────────────────────
# Shows how OEE changes over 30 days for each machine
for machine in ['M-001', 'M-002', 'M-003']:
    machine_data = daily[daily['machine_id'] == machine]
    fig.add_trace(
        go.Scatter(
            x=machine_data['date'],
            y=machine_data['oee'],
            name=machine,
            line=dict(color=colors[machine], width=2),
            mode='lines+markers'
        ),
        row=1, col=1
    )

# Add a red dashed line at 0.85 showing world class target
fig.add_hline(
    y=0.85, line_dash='dash',
    line_color='red', opacity=0.5,
    annotation_text='World Class Target (85%)',
    row=1, col=1
)

# ── CHART 2: OEE Components bar chart (top right) ────────────────────
# Shows Availability, Performance, Quality for each machine today
today_data = daily[daily['date'] == daily['date'].max()]
components = ['availability', 'performance', 'quality']
component_colors = ['#185FA5', '#1D9E75', '#E24B4A']

for component, color in zip(components, component_colors):
    fig.add_trace(
        go.Bar(
            name=component.title(),
            x=today_data['machine_id'],
            y=today_data[component],
            marker_color=color,
            showlegend=True
        ),
        row=1, col=2
    )

# ── CHART 3: Availability trend (bottom left) ─────────────────────────
for machine in ['M-001', 'M-002', 'M-003']:
    machine_data = daily[daily['machine_id'] == machine]
    fig.add_trace(
        go.Scatter(
            x=machine_data['date'],
            y=machine_data['availability'],
            name=f'{machine} availability',
            line=dict(color=colors[machine], width=2, dash='dot'),
            showlegend=False
        ),
        row=2, col=1
    )

# ── CHART 4: Average OEE summary bar chart (bottom right) ────────────
avg_oee = daily.groupby('machine_id')['oee'].mean().reset_index()
fig.add_trace(
    go.Bar(
        x=avg_oee['machine_id'],
        y=avg_oee['oee'],
        marker_color=[colors[m] for m in avg_oee['machine_id']],
        text=[f"{v:.1%}" for v in avg_oee['oee']],
        textposition='outside',
        showlegend=False
    ),
    row=2, col=2
)

# ── STEP 4: Style the dashboard ──────────────────────────────────────
fig.update_layout(
    title=dict(
        text='🏭 OEE Dashboard - Factory Performance Monitor',
        font=dict(size=20)
    ),
    height=700,
    template='plotly_dark',
    barmode='group'
)

# Set Y axis ranges to 0-1 for all charts (OEE is always 0 to 1)
fig.update_yaxes(range=[0, 1.1])

# ── STEP 5: Save and open in browser ─────────────────────────────────
fig.write_html('oee_dashboard.html')
print("Dashboard saved to oee_dashboard.html")
print("Opening in your browser now...")
fig.show()