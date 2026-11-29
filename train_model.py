
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, balanced_accuracy_score

# Load dataset
df = pd.read_csv("student_placement_synthetic.csv")

# Select all 10 input features
X = df[
    [
        "cgpa",
        "internships",
        "projects_count",
        "backlogs",
        "coding_skills",
        "dsa_score",
        "aptitude_score",
        "communication_skills",
        "ml_knowledge",
        "system_design"
    ]
]

# Select target column
y = df["placement_status"]

# Display data
print("Input features:")
print(X.head())

print("\nTarget values:")
print(y.head())

print("\nTotal records:", len(df))

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

# Train the model
model.fit(X_train, y_train)

print("\nModel training completed successfully!")

# Make predictions on testing data
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")
balanced_acc = balanced_accuracy_score(y_test, y_pred)

print("Balanced Accuracy:", round(balanced_acc * 100, 2), "%")

# Detailed evaluation
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save trained model
joblib.dump(model, "placement_model.pkl")

print("\nModel saved successfully!")
