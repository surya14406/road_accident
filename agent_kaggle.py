# This Python 3 environment comes with many helpful analytics libraries installed
# It is defined by the kaggle/python Docker image: https://github.com/kaggle/docker-python
# For example, here's several helpful packages to load

import numpy as np # linear algebra
import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)
import warnings 
warnings.filterwarnings('ignore')

# Input data files are available in the read-only "../input/" directory
# For example, running this (by clicking run or pressing Shift+Enter) will list all files under the input directory

import os
for dirname, _, filenames in os.walk('/kaggle/input'):
    for filename in filenames:
        print(os.path.join(dirname, filename))

        
# You can write up to 20GB to the current directory (/kaggle/working/) that gets preserved as output when you create a version using "Save & Run All" 
# You can also write temporary files to /kaggle/temp/, but they won't be saved outside of the current session
rac = pd.read_csv("kaggleinputroad-accidents-india-2017-2020India_Injury_Road_Accident_Fatality_2017-2020.csv")


# Clean headers properly (final)
rac.columns = (
    rac.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
    .str.replace(',', '')
    .str.replace('-', '_')
)

print(rac.columns.tolist())

print("\n===== REAL COLUMN NAMES =====\n")
for c in rac.columns:
    print(c)




columns = [
    'accidents_per_10000_vehicles_2017',
    'accidents_per_10000_vehicles_2018',
    'accidents_per_10000_vehicles_2019',

    'persons_killed_per_10000_vehicles_2017',
    'persons_killed_per_10000_vehicles_2018',
    'persons_killed_per_10000_vehicles_2019',

    'road_accidents_per_10000_vehicles_2017',
    'road_accidents_per_10000_vehicles_2018',
    'road_accidents_per_10000_vehicles_2019'
]


# Clean data
for col in columns:
    rac[col] = pd.to_numeric(rac[col], errors='coerce')


rac.head(5)
rac.shape
rac.size
rac.describe().round(2)
rac.isna().sum()
rac.dropna(inplace=True)
rac.isnull().any()
rac.isnull().any()
rac.info()
rac.columns
rac.columns=[i.replace(' ','_')for i in rac.columns]
rac.columns
years =['Road_Accidents__during_2018', '_Road_Accidents__during_2019',
       'Road_Accidents__during_2020', 'Accidents__Per_Lakh_Population_-_2017',
       'Total_Number_of_Accidents__Per_Lakh_Population_-_2018',
       'Total_Number_of_Accidents__Per_Lakh_Population_-_2019',
       'Total_Number_of_Accidents__Per_Lakh_Population_-_2020',
       'Accidents_per_10,000_Vehicles_-_2017',
       'Accidents_per_10,000_Vehicles_-_2018',
       'Accidents_per_10,000_Vehicles_-_2019',
       'Accidents_per_10,000_Km_of_Roads_-_2017',
       'Accidents_per_10,000_Km_of_Roads_-_2018', 'Persons_Killed_2017',
       'Persons_Killed_2018', 'Persons_Killed_2019', 'Persons_Killed_2020',
       'Share_in_Death-_2017', 'Share_in_Death-_2018', 'Share_in_Death-_2019',
       'Share_in_Death-_2020', 'Persons_Killed_Per_Lakh_Population_-_2017',
       'Persons_Killed_Per_Lakh_Population_-_2018',
       'Persons_Killed_Per_Lakh_Population_-_2019',
       'Persons_Killed_Per_Lakh_Population_-_2020',
       'Persons_Killed_per_10,000_Vehicles_-_2017',
       'Persons_Killed_per_10,000_Vehicles_-_2018',
       'Persons_Killed_per_10,000_Vehicles_-_2019',
       'Persons_Killed_per_10,000_Km_of_Roads_-_2017',
       'Persons_Killed_per_10,000_Km_of_Roads_-_2018',
       'Persons_Injured_-_2017', 'Persons_Injured_-_2018',
       'Persons_Injured_-_2019', 'Persons_Injured_-_2020',
       'Injury_Per_Lakh_Population_-_2017',
       'Injury_Per_Lakh_Population_-_2018',
       'Injury_Per_Lakh_Population_-_2019',
       'Injury_Per_Lakh_Population_-_2020',
       'Road_Accidents_per_10,000_Vehicles-_2016',
       'Road_Accidents_per_10,000_Vehicles-_2017',
       'Road_Accidents_per_10,000_Vehicles-_2018',
       'Road_Accidents_per_10,000_Vehicles-_2019',
       'Injury_per_10,000_Km_of_Roads_-_2016',
       'Injury_per_10,000_Km_of_Roads_-_2017',
       'Injury_per_10,000_Km_of_Roads_-_2018']
sorted_rac = rac.sort_values(by=years, ascending=False)  
sorted_rac.head(5)
states = sorted_rac['State']
states

import matplotlib.pyplot as plt
# Get the accident counts for each year
accidents_2018 = sorted_rac['Road_Accidents__during_2018']
accidents_2019 = sorted_rac['_Road_Accidents__during_2019']
accidents_2020 = sorted_rac['Road_Accidents__during_2020']

# Set up the figure and axis
fig, ax = plt.subplots(figsize=(15, 9))

# Plot the data
bar_width = 0.2
index = range(len(states))
ax.bar(index, accidents_2018, width=bar_width, label='2018')
ax.bar([i + bar_width for i in index], accidents_2019, width=bar_width, label='2019')
ax.bar([i + 2 * bar_width for i in index], accidents_2020, width=bar_width, label='2020')

# Set the x-axis labels to be the state names
ax.set_xticks([i + bar_width for i in index])
ax.set_xticklabels(states, rotation=90)

# Set labels and title
ax.set_xlabel('State')
ax.set_ylabel('Number of Accidents')
ax.set_title('Accident Trends by Year')

# Add a legend
ax.legend()
# Show the plot
plt.tight_layout()
plt.show()


highest_2017=rac['Accidents__Per_Lakh_Population_-_2017'].max()
lowest_2017 = rac['Accidents__Per_Lakh_Population_-_2017'].min()

highest_2018=rac['Total_Number_of_Accidents__Per_Lakh_Population_-_2018'].max()
lowest_2018 = rac['Total_Number_of_Accidents__Per_Lakh_Population_-_2018'].min()


highest_2019 = rac['Total_Number_of_Accidents__Per_Lakh_Population_-_2019'].max()
lowest_2019 = rac['Total_Number_of_Accidents__Per_Lakh_Population_-_2019'].min()

highest_2020 = rac['Total_Number_of_Accidents__Per_Lakh_Population_-_2020'].max()
lowest_2020 = rac['Total_Number_of_Accidents__Per_Lakh_Population_-_2019'].min()

labels = ['highest_2017','lowest_2017','highest_2018', 'lowest_2018', 'highest_2019', 'lowest_2019', 'highest_2020', 'lowest_2020']
values = [highest_2017,lowest_2017,highest_2018, lowest_2018, highest_2019, lowest_2019, highest_2020, lowest_2020]
plt.pie(values, labels=labels, autopct='%1.1f%%', 
        startangle=90,explode =[0.5,0,0.5,0,0.5,0,0.5,0],shadow = 'True')
plt.title('Change in Accidents per Lakh Population- 2017 -2020')
plt.axis('equal')
plt.show()

import seaborn as sns
columns = [
    'Accidents_per_10,000_Vehicles_-_2017',
    'Accidents_per_10,000_Vehicles_-_2018',
    'Accidents_per_10,000_Vehicles_-_2019',
    'Persons_Killed_per_10,000_Vehicles_-_2017',
    'Persons_Killed_per_10,000_Vehicles_-_2018',
    'Persons_Killed_per_10,000_Vehicles_-_2019',
    'Road_Accidents_per_10,000_Vehicles-_2017',
    'Road_Accidents_per_10,000_Vehicles-_2018',
    'Road_Accidents_per_10,000_Vehicles-_2019'
]
accidents_data = rac[columns]

# Calculate the correlation matrix
correlation_matrix = accidents_data.corr()

# Plot the correlation matrix as a heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation Matrix - Road Accidents')
plt.show()

columns = ['State', 'Persons_Killed_2017', 'Persons_Killed_2018', 'Persons_Killed_2019', 'Persons_Killed_2020']
persons_killed = rac[columns]

# Calculate the trend in the number of persons killed from 2017 to 2020
persons_killed['Trend'] = persons_killed['Persons_Killed_2020'] - persons_killed['Persons_Killed_2017']

# Identify states with consistently high fatality rates
high_fatality_states = persons_killed[persons_killed['Trend'] > 0]

# Print the trend in the number of persons killed and states with consistently high fatality rates
print(persons_killed[['State', 'Persons_Killed_2017', 'Persons_Killed_2018', 'Persons_Killed_2019', 'Persons_Killed_2020', 'Trend']])
print(high_fatality_states[['State', 'Trend']])

persons_killed_sorted = persons_killed.sort_values(by='Trend', ascending=False)

plt.figure(figsize=(20, 16))
plt.plot(persons_killed_sorted['State'], persons_killed_sorted['Persons_Killed_2017'], label='2017')
plt.plot(persons_killed_sorted['State'], persons_killed_sorted['Persons_Killed_2018'], label='2018')
plt.plot(persons_killed_sorted['State'], persons_killed_sorted['Persons_Killed_2019'], label='2019')
plt.plot(persons_killed_sorted['State'], persons_killed_sorted['Persons_Killed_2020'], label='2020')
plt.xticks(rotation=90)
plt.xlabel('State')
plt.ylabel('Number of Persons Killed')
plt.title('Trend in the Number of Persons Killed in Road Accidents (2017-2020)')
plt.legend()
plt.tight_layout()
plt.show()

# Extract the relevant columns
columns = ['State', 'Share_in_Death-_2017', 'Share_in_Death-_2018', 'Share_in_Death-_2019', 'Share_in_Death-_2020']
share_of_deaths = rac[columns]

# Calculate the changes in the share of deaths from 2017 to 2020
share_of_deaths['Change_2017_to_2020'] = share_of_deaths['Share_in_Death-_2020'] - share_of_deaths['Share_in_Death-_2017']

# Identify states with significant changes
significant_changes = share_of_deaths[abs(share_of_deaths['Change_2017_to_2020']) > 0.1]

# Print the states with significant changes
print(significant_changes[['State', 'Change_2017_to_2020']])

columns = ['State', 'Persons_Killed_Per_Lakh_Population_-_2017', 'Persons_Killed_Per_Lakh_Population_-_2018', 'Persons_Killed_Per_Lakh_Population_-_2019', 'Persons_Killed_Per_Lakh_Population_-_2020']
persons_killed_rates = rac[columns]

# Print the rate of persons killed per lakh population for each year
print(persons_killed_rates)
# Calculate the average rate for each state
persons_killed_rates['Average_Rate'] = persons_killed_rates.mean(axis=1)

# Define threshold values for high and low rates
high_threshold = persons_killed_rates['Average_Rate'].mean()
low_threshold = persons_killed_rates['Average_Rate'].mean()

# Identify states with consistently high or low rates
high_rates = persons_killed_rates[persons_killed_rates['Average_Rate'] > high_threshold]
low_rates = persons_killed_rates[persons_killed_rates['Average_Rate'] < low_threshold]

# Print states with consistently high rates
print("States with consistently high rates:")
print(high_rates[['State', 'Average_Rate']])

# Print states with consistently low rates
print("States with consistently low rates:")
print(low_rates[['State', 'Average_Rate']])

columns = ['State', 'Persons_Killed_2017', 'Persons_Killed_2018', 'Persons_Killed_2019', 'Persons_Killed_2020',
           'Persons_Killed_Per_Lakh_Population_-_2017','Persons_Killed_Per_Lakh_Population_-_2018',
           'Persons_Killed_Per_Lakh_Population_-_2019','Persons_Killed_Per_Lakh_Population_-_2020',
           'Persons_Killed_per_10,000_Vehicles_-_2017','Persons_Killed_per_10,000_Vehicles_-_2018',
           'Persons_Killed_per_10,000_Vehicles_-_2019','Persons_Killed_per_10,000_Km_of_Roads_-_2017',
           'Persons_Killed_per_10,000_Km_of_Roads_-_2018']
data_subset = rac[columns]

# Calculate the correlation matrix
correlation_matrix = data_subset.corr()

# Create a heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='RdYlGn')
plt.title('Correlation Matrix')
plt.show()

columns = ['State','Persons_Injured_-_2017', 'Persons_Injured_-_2018',
       'Persons_Injured_-_2019', 'Persons_Injured_-_2020']
persons_injuried = rac[columns]

# Print the rate of persons killed per lakh population for each year
print(persons_injuried)

columns = ['State','Injury_Per_Lakh_Population_-_2017',
           'Injury_Per_Lakh_Population_-_2018',
           'Injury_Per_Lakh_Population_-_2019',
           'Injury_Per_Lakh_Population_-_2020',]
persons_injuried_rates = rac[columns]

# Print the rate of persons killed per lakh population for each year
print(persons_injuried_rates)

persons_injuried_rates['Trend'] = persons_injuried_rates['Injury_Per_Lakh_Population_-_2020'] - persons_injuried_rates['Injury_Per_Lakh_Population_-_2017']

# Identify states with consistently high fatality rates
high_fatality_states = persons_injuried_rates[persons_injuried_rates['Trend'] > 0]

persons_injuried_sorted = persons_injuried_rates.sort_values(by='Trend', ascending=False)

plt.figure(figsize=(20, 16))
plt.plot(persons_injuried_sorted['State'], persons_injuried_sorted['Injury_Per_Lakh_Population_-_2017'], label='2017')
plt.plot(persons_injuried_sorted['State'], persons_injuried_sorted['Injury_Per_Lakh_Population_-_2018'], label='2018')
plt.plot(persons_injuried_sorted['State'], persons_injuried_sorted['Injury_Per_Lakh_Population_-_2019'], label='2019')
plt.plot(persons_injuried_sorted['State'], persons_injuried_sorted['Injury_Per_Lakh_Population_-_2020'],label ='2020')
plt.xticks(rotation=90)
plt.xlabel('State')
plt.ylabel('Number of Persons injuried per lakh population')
plt.title('Trend in the Number of Persons Killed in Road Accidents (2017-2020)')
plt.legend()
plt.tight_layout()
plt.show()

columns = ['State', 'Injury_per_10,000_Km_of_Roads_-_2016', 'Injury_per_10,000_Km_of_Roads_-_2017','Injury_per_10,000_Km_of_Roads_-_2018']
injury_road = rac[columns]

# Calculate the change in injuries per 10,000 km of roads
injury_road['Change'] = injury_road['Injury_per_10,000_Km_of_Roads_-_2018'] - injury_road['Injury_per_10,000_Km_of_Roads_-_2016']

# Sort the DataFrame by the change in descending order
injury_road_sorted = injury_road.sort_values(by='Change', ascending=False)

# Print the states with significant changes
threshold = 0.5  # Define the threshold for significant change
significant_changes = injury_road_sorted[abs(injury_road_sorted['Change']) > threshold]
print(significant_changes)

columns = ['State','Injury_per_10,000_Km_of_Roads_-_2016',
           'Injury_per_10,000_Km_of_Roads_-_2017',
           'Injury_per_10,000_Km_of_Roads_-_2018']
injuries_per_10k = rac[columns]

# Calculate the changes in the share of deaths from 2017 to 2020
injuries_per_10k['Change_2016_to_2018'] = injuries_per_10k['Injury_per_10,000_Km_of_Roads_-_2016'] - injuries_per_10k['Injury_per_10,000_Km_of_Roads_-_2018']

# Identify states with significant changes
significant_changes = injuries_per_10k[abs(injuries_per_10k['Change_2016_to_2018']) > 0.1]

# Print the states with significant changes
print(significant_changes[['State', 'Change_2016_to_2018']])


features =rac.drop(columns={'State','Road_Accidents__during_2018', '_Road_Accidents__during_2019','Road_Accidents__during_2020'})
features.columns

target = rac[['Road_Accidents__during_2018', '_Road_Accidents__during_2019','Road_Accidents__during_2020']]
target.columns

from sklearn.model_selection import train_test_split
# Split the data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

# X_train and y_train are the training features and target, respectively
# X_test and y_test are the test features and target, respectively

# Print the shapes of the resulting datasets
print("Training set shape:", X_train.shape, y_train.shape)
print("Test set shape:", X_test.shape, y_test.shape)


from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error,mean_squared_error,accuracy_score
from sklearn.decomposition import FactorAnalysis
from factor_analyzer import FactorAnalyzer

fa = FactorAnalyzer(n_factors=5)
fa.fit_transform(X_train.select_dtypes(exclude= ('object','category')))
fa.loadings_

sc = StandardScaler()
X_train_scaled = sc.fit_transform(X_train)
X_test_scaled = sc.fit_transform(y_test)
print("X:",X_train[:1])
print("Y:",y_test[:1])

lr = LinearRegression()
lr.fit(X_train,y_train)
pred = lr.predict(X_test)
print("Predict",pred)

r2_score(y_test,pred)

mean_absolute_error(y_test, pred)

mean_squared_error(y_test, pred)

np.sqrt(mean_squared_error(y_test,pred))

r2_score(y_train, lr.predict(X_train_scaled))

lr.coef_