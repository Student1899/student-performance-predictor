import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt
import pickle

# Load dataset
df = pd.read_excel("student_exam_score.xlsx")

# Clean column names
df.columns = df.columns.str.strip()

# Fill missing values
df = df.fillna(0.5)

# Features and target
# IMPORTANT:
# Feature order must remain same everywhere
X = df[[
    "Hours_Studied",
    "Previous_Scores",
    "Sleep_Hours",
    "Sample_Papers_Practiced"
]]

y = df["Exam_Score"]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Make predictions on test data
y_pred = model.predict(X_test)

# Calculate accuracy metrics
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

# Print metrics
print("Mean Absolute Error (MAE):", round(mae, 3))
print("R2 Score:", round(r2, 3))

# ---------------- GRAPH 1 ----------------

plt.figure(figsize=(8,6))

plt.scatter(y_test, y_pred)

plt.xlabel("Actual Exam Scores")
plt.ylabel("Predicted Exam Scores")

plt.title("Actual vs Predicted Exam Scores")

plt.savefig("static/graph1.png")

plt.close()

# -----------------------------------------

# ---------------- GRAPH 2 ----------------

plt.figure(figsize=(8,6))

plt.scatter(df["Hours_Studied"], df["Exam_Score"])

plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")

plt.title("Study Hours vs Exam Score")

plt.savefig("static/graph2.png")

plt.close()

# -----------------------------------------

# Save trained model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved successfully!")