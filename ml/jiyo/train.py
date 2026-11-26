import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def weather_class(code):
    if code in [0, 1]: return "Clear"
    if code in [2, 3]: return "Cloudy"
    if code in [51, 53, 55]: return "Drizzle"
    if code in [61, 63, 65]: return "Rain"
    return "Other"

df = pd.read_csv("weather.csv")
df.rename(columns={
    "temperature_2m": "temperature",
    "relative_humidity_2m": "humidity",
    "wind_speed_10m": "wind_speed"
}, inplace=True)

df["weather_class"] = df["weather_code"].apply(weather_class)

features = ["temperature", "humidity", "precipitation",
            "cloud_cover", "wind_speed", "surface_pressure"]

df = df.dropna(subset=features + ["weather_class"])
X = df[features]
y = df["weather_class"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

print("Accuracy:", accuracy_score(y_test, model.predict(X_test)))
joblib.dump(model, "model.pkl")
print("Model saved as model.pkl")
