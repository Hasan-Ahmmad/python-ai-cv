
# Daily-life problem: Will I be late for class or work?

# IMPORT LIBRARIES
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


# 1. CREATE SIMULATED COMMUTE DATA

rng = np.random.default_rng(42)

n = 1000

df = pd.DataFrame({
    'minutes_before_class': rng.integers(20, 101, n),
    'distance_km': rng.uniform(2, 15, n).round(1),
    'traffic_level': rng.integers(1, 6, n),
    'raining': rng.integers(0, 2, n)
})


# 2. CALCULATE ESTIMATED TRAVEL TIME

travel = (
    df['distance_km'] * (2 + 1.2 * df['traffic_level'])
    + 10 * df['raining']
    + rng.normal(0, 5, n)
)


# 3. CREATE TARGET VARIABLE (LATE)

df['late'] = (travel > df['minutes_before_class']).astype(int)


# 4. SEPARATE FEATURES AND TARGET

X = df.drop(columns='late')
y = df['late']


# 5. SPLIT DATA INTO TRAINING AND TESTING SETS

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 6. CREATE RANDOM FOREST MODEL

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)


# 7. TRAIN THE MODEL

model.fit(X_train, y_train)


# 8. MAKE PREDICTIONS ON TEST DATA

pred = model.predict(X_test)


# 9. EVALUATE MODEL ACCURACY

accuracy = accuracy_score(y_test, pred)

print("\nMODEL ACCURACY:", round(accuracy, 2))


# 10. DISPLAY CONFUSION MATRIX

print("\nCONFUSION MATRIX:")

print(confusion_matrix(y_test, pred))


# 11. DISPLAY FEATURE IMPORTANCE

print("\nFEATURE IMPORTANCE:")

for name, score in sorted(
    zip(X.columns, model.feature_importances_),
    key=lambda t: -t[1]
):
    print(f"{name:22s} {score:.2f}")


# 12. PREDICT FOR THIS MORNING

today = pd.DataFrame(
    [[40, 8.0, 4, 1]],
    columns=X.columns
)


# 13. CALCULATE PROBABILITY OF BEING LATE

late_probability = model.predict_proba(today)[0, 1]


# 14. DISPLAY TODAY'S WEATHER AND FINAL RESULT

print("\nTODAY'S COMMUTE:")
print("Minutes before class:", 40)
print("Distance:", 8.0, "km")
print("Traffic level:", 4)
print("Raining:", "Yes")

print(f"\nCHANCE OF BEING LATE: {late_probability:.0%}")

if model.predict(today)[0] == 1:
    print("RESULT: You may be late!")
else:
    print("RESULT: You will probably arrive on time.")
