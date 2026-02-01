# ==============================
# 1. IMPORT LIBRARIES
# ==============================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')


# ==============================
# 2. LOAD DATASET
# ==============================
rac = pd.read_csv(
    "kaggleinputroad-accidents-india-2017-2020India_Injury_Road_Accident_Fatality_2017-2020.csv"
)


# ==============================
# 3. CLEAN COLUMN NAMES (MAIN FIX)
# ==============================
rac.columns = (
    rac.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
    .str.replace(',', '')
    .str.replace('-', '_')
)

print("\n===== CLEANED COLUMN NAMES =====\n")
print(rac.columns.tolist())


# ==============================
# 4. DEFINE CORRECT COLUMN LIST
# ==============================
columns = [
    'accidents_per_10000_vehicles__2017',
    'accidents_per_10000_vehicles__2018',
    'accidents_per_10000_vehicles__2019',

    'persons_killed_per_10000_vehicles__2017',
    'persons_killed_per_10000_vehicles__2018',
    'persons_killed_per_10000_vehicles__2019',

    'road_accidents_per_10000_vehicles__2017',
    'road_accidents_per_10000_vehicles__2018',
    'road_accidents_per_10000_vehicles__2019'
]


# ==============================
# 5. CONVERT DATA TO NUMERIC
# ==============================
for col in columns:
    if col in rac.columns:
        rac[col] = pd.to_numeric(rac[col], errors='coerce')
    else:
        print(f"⚠️ Column missing: {col}")


# ==============================
# 6. HANDLE MISSING VALUES
# ==============================
print("\nMissing values before cleaning:")
print(rac[columns].isna().sum())

rac.dropna(subset=columns, inplace=True)

print("\nMissing values after cleaning:")
print(rac[columns].isna().sum())


# ==============================
# 7. BASIC DATA CHECK
# ==============================
print("\nDataset Info:")
print(rac.info())

print("\nDataset Description:")
print(rac[columns].describe().round(2))


# ==============================
# 8. CORRELATION HEATMAP
# ==============================
plt.figure(figsize=(12, 8))
correlation_matrix = rac[columns].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title("Correlation Matrix – Road Accidents (2017–2019)")
plt.tight_layout()
plt.show()


# ==============================
# 9. SIMPLE BAR PLOT (EXAMPLE)
# ==============================
states = rac['state']

plt.figure(figsize=(15, 7))
plt.bar(states, rac['accidents_per_10000_vehicles__2017'], label='2017')
plt.bar(states, rac['accidents_per_10000_vehicles__2018'], label='2018', alpha=0.7)
plt.bar(states, rac['accidents_per_10000_vehicles__2019'], label='2019', alpha=0.5)

plt.xticks(rotation=90)
plt.xlabel("State")
plt.ylabel("Accidents per 10,000 Vehicles")
plt.title("Road Accident Trend by State (2017–2019)")
plt.legend()
plt.tight_layout()
plt.show()