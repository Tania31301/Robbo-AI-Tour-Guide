import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
data = pd.read_csv("travel_data.csv")

print("✅ Dataset Loaded Successfully")
print("Rows:", len(data))
print("Columns:", list(data.columns))

# Encode categorical text values into numbers
encoders = {}

for col in ["city", "interest", "solo", "recommendation"]:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col])
    encoders[col] = le

# Features and target
X = data[["city", "interest", "budget", "solo"]]
y = data["recommendation"]

# Train Decision Tree model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Training prediction
y_pred = model.predict(X)

accuracy = accuracy_score(y, y_pred)
matrix = confusion_matrix(y, y_pred)

print("\n✅ AI Tour Guide ML Model Trained!")
print("Model: Decision Tree Classifier")
print("Learning Type: Supervised Learning")
print("Training Accuracy:", round(accuracy * 100, 2), "%")
print("Confusion Matrix:")
print(matrix)

# Example prediction
city = encoders["city"].transform(["Munich"])[0]
interest = encoders["interest"].transform(["history"])[0]
solo = encoders["solo"].transform(["yes"])[0]

prediction = model.predict([[city, interest, 10, solo]])
result = encoders["recommendation"].inverse_transform(prediction)

print("\nExample Input:")
print("City: Munich")
print("Interest: history")
print("Budget: 10")
print("Solo: yes")
print("Recommendation:", result[0])

print("\n⚠️ Note:")
print("High training accuracy is expected because this is a prototype dataset.")
print("In a real-world version, the model should be trained on a larger Europe-wide travel dataset.")