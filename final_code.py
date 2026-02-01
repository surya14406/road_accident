# ===============================
# 1. IMPORT LIBRARIES
# ===============================
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ===============================
# 2. LOAD DATA
# ===============================
rac = pd.read_csv(
    "kaggleinputroad-accidents-india-2017-2020India_Injury_Road_Accident_Fatality_2017-2020.csv"
)

# ===============================
# 3. CLEAN COLUMN NAMES (FINAL FIX)
# ===============================
rac.columns = (
    rac.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
    .str.replace(',', '')
    .str.replace('-', '_')
)

print("CLEANED COLUMNS:\n")
print(rac.columns.tolist())



# ===============================
# 4. CONVERT REQUIRED COLUMNS TO NUMERIC
# ===============================
numeric_cols = [
    'accidents_per_10000_vehicles___2017',
    'accidents_per_10000_vehicles___2018',
    'accidents_per_10000_vehicles___2019',

    'persons_killed_per_10000_vehicles___2017',
    'persons_killed_per_10000_vehicles___2018',
    'persons_killed_per_10000_vehicles___2019',

    'road_accidents_per_10000_vehicles__2017',
    'road_accidents_per_10000_vehicles__2018',
    'road_accidents_per_10000_vehicles__2019'
]


for col in numeric_cols:
    rac[col] = pd.to_numeric(rac[col], errors='coerce')

rac.dropna(inplace=True)

# ===============================
# 5. BAR PLOT – ACCIDENT TRENDS (2018–2020)
# ===============================
states = rac['state']

acc_2018 = rac['road_accidents__during_2018']
acc_2019 = rac['road_accidents__during_2019']
acc_2020 = rac['road_accidents__during_2020']


plt.figure(figsize=(15,8))
x = np.arange(len(states))
w = 0.25

plt.bar(x-w, acc_2018, width=w, label='2018')
plt.bar(x, acc_2019, width=w, label='2019')
plt.bar(x+w, acc_2020, width=w, label='2020')

plt.xticks(x, states, rotation=90)
plt.xlabel("State")
plt.ylabel("Number of Accidents")
plt.title("Road Accident Trends by State (2018–2020)")
plt.legend()
plt.tight_layout()
plt.show()

# ===============================
# 6. PIE CHART – ACCIDENTS PER LAKH POPULATION
# ===============================
vals = [
    rac['accidents_per_lakh_population_2017'].max(),
    rac['accidents_per_lakh_population_2017'].min(),
    rac['total_number_of_accidents_per_lakh_population_2018'].max(),
    rac['total_number_of_accidents_per_lakh_population_2018'].min(),
    rac['total_number_of_accidents_per_lakh_population_2019'].max(),
    rac['total_number_of_accidents_per_lakh_population_2019'].min(),
    rac['total_number_of_accidents_per_lakh_population_2020'].max(),
    rac['total_number_of_accidents_per_lakh_population_2020'].min()
]

labels = [
    'High 2017','Low 2017','High 2018','Low 2018',
    'High 2019','Low 2019','High 2020','Low 2020'
]

plt.figure(figsize=(8,8))
plt.pie(vals, labels=labels, autopct='%1.1f%%',
        explode=[0.4,0,0.4,0,0.4,0,0.4,0])
plt.title("Accidents per Lakh Population (2017–2020)")
plt.show()

# ===============================
# 7. HEATMAP – CORRELATION
# ===============================
corr_cols = [
    'accidents_per_10000_vehicles__2017',
    'accidents_per_10000_vehicles__2018',
    'accidents_per_10000_vehicles__2019',
    'persons_killed_per_10000_vehicles__2017',
    'persons_killed_per_10000_vehicles__2018',
    'persons_killed_per_10000_vehicles__2019'
]

plt.figure(figsize=(10,6))
sns.heatmap(rac[corr_cols].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix – Road Accidents")
plt.show()

# ===============================
# 8. LINE PLOT – PERSONS KILLED TREND
# ===============================
pk = rac[['state',
          'persons_killed_2017',
          'persons_killed_2018',
          'persons_killed_2019',
          'persons_killed_2020']]

pk['trend'] = pk['persons_killed_2020'] - pk['persons_killed_2017']
pk = pk.sort_values(by='trend', ascending=False)

plt.figure(figsize=(16,8))
plt.plot(pk['state'], pk['persons_killed_2017'], label='2017')
plt.plot(pk['state'], pk['persons_killed_2018'], label='2018')
plt.plot(pk['state'], pk['persons_killed_2019'], label='2019')
plt.plot(pk['state'], pk['persons_killed_2020'], label='2020')

plt.xticks(rotation=90)
plt.xlabel("State")
plt.ylabel("Persons Killed")
plt.title("Trend of Persons Killed (2017–2020)")
plt.legend()
plt.tight_layout()
plt.show()

# ===============================
# 9. INJURY TREND PLOT
# ===============================
inj = rac[['state',
           'injury_per_lakh_population__2017',
           'injury_per_lakh_population__2018',
           'injury_per_lakh_population__2019',
           'injury_per_lakh_population__2020']]

inj['trend'] = inj['injury_per_lakh_population__2020'] - inj['injury_per_lakh_population__2017']
inj = inj.sort_values(by='trend', ascending=False)

plt.figure(figsize=(16,8))
plt.plot(inj['state'], inj['injury_per_lakh_population__2017'], label='2017')
plt.plot(inj['state'], inj['injury_per_lakh_population__2018'], label='2018')
plt.plot(inj['state'], inj['injury_per_lakh_population__2019'], label='2019')
plt.plot(inj['state'], inj['injury_per_lakh_population__2020'], label='2020')

plt.xticks(rotation=90)
plt.xlabel("State")
plt.ylabel("Injuries per Lakh Population")
plt.title("Injury Trend (2017–2020)")
plt.legend()
plt.tight_layout()
plt.show()