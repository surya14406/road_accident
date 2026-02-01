import pandas as pd

# Load dataset
data = pd.read_csv("kaggleinputroad-accidents-india-2017-2020India_Injury_Road_Accident_Fatality_2017-2020.csv")

print("Dataset Loaded!")
print(data.head())

print("\nColumns in dataset:")
print(data.columns)



# ---------------- CLEAN DATA ----------------
data = data.dropna()
data = data.drop_duplicates()


# ---------------- CREATE TARGET (RISK) ----------------
# Change column name if needed
# Example: if your accident column name is different, edit here

def risk_level(x):
    if x > 50:
        return "High"
    elif x > 20:
        return "Medium"
    else:
        return "Low"

# CHANGE "accidents_2019" to your main accident column
# Remove spaces in column names
data.columns = data.columns.str.replace(" ", "_")

print("\nCLEANED COLUMNS:")
print(list(data.columns))


#Create Impact using 2019 data
# Auto find 2019 accident and death columns

# Auto find 2019 accident and death columns

acc_cols = [c for c in data.columns if "2019" in c and "Accident" in c]
kill_cols = [c for c in data.columns if "2019" in c and "Killed" in c]

print("Accident Columns Found:", acc_cols)
print("Killed Columns Found:", kill_cols)

acc_col = acc_cols[0]
kill_col = kill_cols[0]

print("Using Accident Column:", acc_col)
print("Using Killed Column:", kill_col)

data["Impact"] = data[acc_col] + data[kill_col]


print("Using Accident Column:", acc_col)
print("Using Killed Column:", kill_col)

data["Impact"] = data[acc_col] + data[kill_col]


# Define Risk Level
def risk_level(x):
    if x > 50000:
        return "High"
    elif x > 20000:
        return "Medium"
    else:
        return "Low"

data["Risk"] = data["Impact"].apply(risk_level)



# ---------------- ENCODING ----------------
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

for col in data.columns:
    if data[col].dtype == "object":
        data[col] = le.fit_transform(data[col])


# ---------------- SPLIT DATA ----------------
from sklearn.model_selection import train_test_split

X = data.drop("Risk", axis=1)
y = data["Risk"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ---------------- TRAIN MODEL ----------------
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=100, random_state=42)

model.fit(X_train, y_train)


# ---------------- TEST MODEL ----------------
from sklearn.metrics import accuracy_score, classification_report

y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", acc*100, "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# ---------------- SAVE MODEL ----------------
import joblib

joblib.dump(model, "accident_model.pkl")

print("\nModel Saved as accident_model.pkl")
