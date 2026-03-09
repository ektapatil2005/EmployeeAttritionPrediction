import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Step 1: Load Data
data = pd.read_csv("employee_data.csv")

# Step 2: Encode categorical columns
le = LabelEncoder()
data["Attrition"] = le.fit_transform(data["Attrition"])

# Use a few key features (simplified)
features = ["Age", "MonthlyIncome", "JobLevel", "TotalWorkingYears"]
X = data[features]
y = data["Attrition"]

# Step 3: Split into train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Step 5: Save model
pickle.dump(model, open("attrition_model.pkl", "wb"))

print("✅ Model trained and saved successfully!")