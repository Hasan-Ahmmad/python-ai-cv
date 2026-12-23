# Daily-life problem: Should I carry an umbrella today?

import pandas as pd
import numpy as np

from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 1. CREATE SIMULATED WEATHER DATA

rng = np.random.default_rng(42)

n = 500
df = pd.DataFrame({
    'cloud_percent': rng.integers(0, 101, n),
    'humidity': rng.integers(30, 101, n),
    'rainy_season': rng.integers(0, 2, n)
})

# 2. CREATE TARGET VARIABLE (UMBRELLA)

df['umbrella'] = (
    (df['cloud_percent'] > 60) &
    (
        (df['humidity'] > 70) |
        (df['rainy_season'] == 1)
    )
).astype(int)

# 3. SEPARATE FEATURES AND TARGET

X = df.drop(columns='umbrella')
y = df['umbrella']

# 4. SPLIT DATA INTO TRAINING AND TESTING SETS

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 5. CREATE DECISION TREE MODEL

model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

# 6. TRAIN THE MODEL

model.fit(X_train, y_train)

# 7. EVALUATE MODEL ACCURACY

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:", round(accuracy, 2))

# 8. DISPLAY LEARNED DECISION TREE RULES

print("\nDECISION TREE RULES:")

rules = export_text(
    model,
    feature_names=list(X.columns)
)

print(rules)

# 9. PREDICT FOR TODAY

today = pd.DataFrame(
    [[85, 80, 1]],
    columns=X.columns
)

prediction = model.predict(today)[0]

print("\nTODAY'S WEATHER:")
print("Cloud percentage: 85%")
print("Humidity: 80%")
print("Rainy season: Yes")

if prediction == 1:
    print("\nRESULT: Carry an umbrella!")
else:
    print("\nRESULT: No umbrella needed.")