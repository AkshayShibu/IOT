import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Room Occupancy Detection",
    page_icon="🏢",
    layout="wide"
)


# ==========================================================
# TITLE
# ==========================================================

st.title("🏢 Room Occupancy Detection")
st.write(
    "Decision Tree Classification using Temperature, "
    "Humidity, Light and CO₂ sensor data"
)

st.divider()


# ==========================================================
# LOAD DATASET
# ==========================================================

data = pd.read_csv("datatraining.txt")


# ==========================================================
# SELECT FEATURES AND TARGET
# ==========================================================

X = data[
    ["Temperature", "Humidity", "Light", "CO2"]
]

y = data["Occupancy"]


# ==========================================================
# TRAIN / TEST SPLIT
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================================
# DECISION TREE MODEL
# ==========================================================

model = DecisionTreeClassifier(
    random_state=42
)

model.fit(X_train, y_train)


# ==========================================================
# MODEL EVALUATION
# ==========================================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    y_pred
)

cm = confusion_matrix(
    y_test,
    y_pred
)


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("📌 Model Information")

st.sidebar.write(
    "Algorithm: Decision Tree"
)

st.sidebar.write(
    "Features:"
)

st.sidebar.write("• Temperature")
st.sidebar.write("• Humidity")
st.sidebar.write("• Light")
st.sidebar.write("• CO₂")

st.sidebar.metric(
    "Accuracy",
    f"{accuracy * 100:.2f}%"
)


# ==========================================================
# SENSOR INPUT
# ==========================================================

st.header("🌡️ Enter Room Sensor Data")

col1, col2 = st.columns(2)


with col1:

    temperature = st.number_input(
        "Temperature (°C)",
        min_value=-50.0,
        max_value=100.0,
        value=23.5,
        step=0.1
    )

    humidity = st.number_input(
        "Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=27.0,
        step=0.1
    )


with col2:

    light = st.number_input(
        "Light (Lux)",
        min_value=0.0,
        value=400.0,
        step=1.0
    )

    co2 = st.number_input(
        "CO₂ (ppm)",
        min_value=0.0,
        value=800.0,
        step=10.0
    )


st.write("")


# ==========================================================
# PREDICTION BUTTON
# ==========================================================

if st.button(
    "🔍 PREDICT ROOM OCCUPANCY",
    use_container_width=True
):

    # Create DataFrame from user input

    new_data = pd.DataFrame({

        "Temperature": [temperature],

        "Humidity": [humidity],

        "Light": [light],

        "CO2": [co2]

    })


    # Make prediction

    prediction = model.predict(
        new_data
    )


    # Prediction probability

    probability = model.predict_proba(
        new_data
    )


    # ======================================================
    # DISPLAY PREDICTION
    # ======================================================

    st.divider()

    st.header("🏢 Prediction Result")


    if prediction[0] == 1:

        st.success(
            "🟢 ROOM OCCUPIED"
        )

    else:

        st.info(
            "🔵 ROOM NOT OCCUPIED"
        )


    # ======================================================
    # PROBABILITY
    # ======================================================

    st.subheader("Prediction Probability")


    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "Not Occupied",
            f"{probability[0][0] * 100:.2f}%"
        )


    with col2:

        st.metric(
            "Occupied",
            f"{probability[0][1] * 100:.2f}%"
        )


    # ======================================================
    # DISPLAY ENTERED SENSOR VALUES
    # ======================================================

    st.header("📊 Entered Sensor Data")


    sensor_data = pd.DataFrame({

        "Sensor": [
            "Temperature",
            "Humidity",
            "Light",
            "CO₂"
        ],

        "Value": [
            temperature,
            humidity,
            light,
            co2
        ],

        "Unit": [
            "°C",
            "%",
            "Lux",
            "ppm"
        ]

    })


    st.dataframe(
        sensor_data,
        use_container_width=True,
        hide_index=True
    )


# ==========================================================
# MODEL PERFORMANCE
# ==========================================================

st.divider()

st.header("📈 Model Performance")


col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "Total Records",
        len(data)
    )


with col2:

    st.metric(
        "Training Records",
        len(X_train)
    )


with col3:

    st.metric(
        "Testing Records",
        len(X_test)
    )


st.subheader("Accuracy Score")


st.metric(
    "Decision Tree Accuracy",
    f"{accuracy * 100:.2f}%"
)


# ==========================================================
# CONFUSION MATRIX
# ==========================================================

st.subheader("Confusion Matrix")


fig, ax = plt.subplots()


display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=[
        "Not Occupied",
        "Occupied"
    ]
)


display.plot(
    ax=ax
)


ax.set_title(
    "Room Occupancy Confusion Matrix"
)


st.pyplot(fig)


# ==========================================================
# DATASET
# ==========================================================

st.divider()

st.header("📋 Dataset")


st.write(
    "The following table shows the sensor data used "
    "for training the Decision Tree model."
)


st.dataframe(
    data[
        [
            "Temperature",
            "Humidity",
            "Light",
            "CO2",
            "Occupancy"
        ]
    ],
    use_container_width=True
)
