import pandas as pd

# Load your wide-format data
df = pd.read_csv("Output/forecast_with_history.csv")

# Melt into long format
stations = ["NSW1", "QLD1", "VIC1", "TAS1", "SA1"]
demand_cols = [f"TOTALDEMAND_{s}" for s in stations]
rrp_cols = [f"RRP_{s}" for s in stations]

# Create long-form DataFrame
df_long = pd.DataFrame()
for s, d_col, r_col in zip(stations, demand_cols, rrp_cols):
    temp = df[['ds', d_col, r_col]].copy()
    temp.columns = ['ds', 'TOTALDEMAND', 'RRP']
    temp['Station'] = s
    df_long = pd.concat([df_long, temp])

# Add coordinates for Power BI maps
coords = {
    "NSW1": (-33.8688, 151.2093),
    "QLD1": (-27.4698, 153.0251),
    "VIC1": (-37.8136, 144.9631),
    "TAS1": (-42.8821, 147.3272),
    "SA1": (-34.9285, 138.6007)
}

df_long["Latitude"] = df_long["Station"].map({k: v[0] for k, v in coords.items()})
df_long["Longitude"] = df_long["Station"].map({k: v[1] for k, v in coords.items()})

df_long.to_csv("Output/forecast_powerbi_ready.csv", index=False)
