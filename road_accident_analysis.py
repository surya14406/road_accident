import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
rac = pd.read_csv("road_accident.csv")

# Clean column names
rac.columns = (
    rac.columns
    .str.strip()
    .str.replace(' ', '_')
    .str.replace(',', '')
    .str.replace('__', '_')
)

print("Columns in dataset:")
print(rac.columns)

# Required columns
columns = [
    'Accidents_per_10000_Vehicles_2017',
    'Accidents_per_10000_Vehicles_2018',
    'Accidents_per_10000_Vehicles_2019',
    'Persons_Killed_per_10000_Vehicles_2017',
    'Persons_Killed_per_10000_Vehicles_2018',
    'Persons_Killed_per_10000_Vehicles_2019'
]

# Convert to numeric
for col in columns:
    if col in rac.columns:
        rac[col] = pd.to_numeric(rac[col], errors='coerce')

# Calculate yearly averages
avg_accidents = [
    rac['Accidents_per_10000_Vehicles_2017'].mean(),
    rac['Accidents_per_10000_Vehicles_2018'].mean(),
    rac['Accidents_per_10000_Vehicles_2019'].mean()
]

avg_deaths = [
    rac['Persons_Killed_per_10000_Vehicles_2017'].mean(),
    rac['Persons_Killed_per_10000_Vehicles_2018'].mean(),
    rac['Persons_Killed_per_10000_Vehicles_2019'].mean()
]

years = ['2017', '2018', '2019']

# Plot accidents
plt.figure()
plt.plot(years, avg_accidents, marker='o')
plt.title("Average Accidents per 10,000 Vehicles")
plt.xlabel("Year")
plt.ylabel("Accidents")
plt.grid()
plt.show()

# Plot deaths
plt.figure()
plt.plot(years, avg_deaths, marker='o')
plt.title("Average Persons Killed per 10,000 Vehicles")
plt.xlabel("Year")
plt.ylabel("Deaths")
plt.grid()
plt.show()