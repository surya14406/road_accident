# =====================================
# 1. IMPORT LIBRARIES
# =====================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")


# =====================================
# 2. LOAD DATA
# =====================================
rac = pd.read_csv(
    "kaggleinputroad-accidents-india-2017-2020India_Injury_Road_Accident_Fatality_2017-2020.csv"
)


# =====================================
# 3. CLEAN COLUMN NAMES (CRITICAL FIX)
# =====================================
rac.columns = (
    rac.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
    .str.replace(',', '')
    .str.replace('-', '_')
)

print("\nCLEANED COLUMNS:\n")
print(rac.columns.tolist())


# =====================================
# 4. AUTO-DETECT REQUIRED COLUMNS
# =====================================
keywords = [
    'accidents_per_10000_vehicles',
    'persons_killed_per_10000_vehicles',
    'road_accidents_per_10000_vehicles'
]

selected_columns = [c for c in rac.columns if any(k in c for k in keywords)]

print("\nUSING THESE COLUMNS:\n")
print(selected_columns)


# =====================================
# 5. CONVERT TO NUMERIC SAFELY
# =====================================
rac[selected_columns] = rac[selected_columns].apply(
    pd.to_numeric, errors='coerce'
)

rac.dropna(subset=selected_columns, inplace=True)


# =====================================
# 6. CORRELATION HEATMAP
# =====================================
plt.figure(figsize=(12, 8))
corr = rac[selected_columns].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation Between Road Accident Indicators")
plt.tight_layout()
plt.show()


# =====================================
# 7. BAR CHART – ACCIDENTS PER 10,000 VEHICLES
# =====================================
accident_cols = [c for c in selected_columns if 'accidents_per_10000_vehicles' in c]

rac_acc = rac[['state'] + accident_cols]

rac_acc.set_index('state').plot(
    kind='bar',
    figsize=(16, 8)
)

plt.title("Accidents per 10,000 Vehicles (Year-wise)")
plt.xlabel("State")
plt.ylabel("Accidents")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()


# =====================================
# 8. LINE PLOT – PERSONS KILLED TREND
# =====================================
killed_cols = [c for c in selected_columns if 'persons_killed_per_10000_vehicles' in c]

rac_killed = rac[['state'] + killed_cols].set_index('state')

plt.figure(figsize=(16, 8))
for col in killed_cols:
    plt.plot(rac_killed.index, rac_killed[col], label=col[-4:])

plt.title("Persons Killed per 10,000 Vehicles (Trend)")
plt.xlabel("State")
plt.ylabel("Persons Killed")
plt.xticks(rotation=90)
plt.legend()
plt.tight_layout()
plt.show()


# =====================================
# 9. LINE PLOT – ROAD ACCIDENT TREND
# =====================================
road_cols = [c for c in selected_columns if 'road_accidents_per_10000_vehicles' in c]

rac_road = rac[['state'] + road_cols].set_index('state')

plt.figure(figsize=(16, 8))
for col in road_cols:
    plt.plot(rac_road.index, rac_road[col], label=col[-4:])

plt.title("Road Accidents per 10,000 Vehicles (Trend)")
plt.xlabel("State")
plt.ylabel("Road Accidents")
plt.xticks(rotation=90)
plt.legend()
plt.tight_layout()
plt.show()


# =====================================
# 10. PIE CHART – HIGHEST VS LOWEST (LATEST YEAR)
# =====================================
latest_col = sorted(accident_cols)[-1]

highest = rac[latest_col].max()
lowest = rac[latest_col].min()

labels = ['Highest', 'Lowest']
values = [highest, lowest]

plt.figure(figsize=(6, 6))
plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=90, explode=(0.1, 0))
plt.title(f"Highest vs Lowest Accidents ({latest_col[-4:]})")
plt.axis('equal')
plt.show()