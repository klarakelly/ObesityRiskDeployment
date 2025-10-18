import streamlit as st
import requests

label_map = {
    0: 'Insufficient_Weight',
    1: 'Normal_Weight',
    2: 'Obesity_Type_I',
    3: 'Obesity_Type_II',
    4: 'Obesity_Type_III',
    5: 'Overweight_Level_I',
    6: 'Overweight_Level_II'
}

def main():
    st.title("Obesity Prediction")

    Gender = st.radio("Gender", ["Male", "Female"])
    Age = st.slider("Age", min_value=14, max_value=55, value=24)
    Height = st.number_input("Height (in meters)", min_value=1.45, max_value=1.95, value=1.70, step=0.01)
    Weight = st.number_input("Weight (in kg)", min_value=39.0, max_value=173.0, value=86.0, step=1.0)
    family_history_with_overweight = st.radio("Family history with overweight?", ["yes", "no"])
    FAVC = st.radio("Do you frequently eat high-calorie food? (FAVC)", ["yes", "no"])
    FCVC = st.number_input("Frequency of vegetable consumption (FCVC)", 1.0, 3.0, 2.41, step=0.01)
    NCP = st.number_input("Number of main meals per day (NCP)", 1.0, 4.0, 2.64, step=0.01)
    CAEC = st.radio("Do you eat between meals? (CAEC)", ["no", "Sometimes", "Frequently", "Always"])
    SMOKE = st.radio("Do you smoke?", ["yes", "no"])
    CH2O = st.number_input("Daily water intake (liters) (CH2O)", 1.0, 3.0, 2.0, step=0.01)
    SCC = st.radio("Do you monitor your caloric intake? (SCC)", ["yes", "no"])
    FAF = st.number_input("Physical activity frequency (FAF)", 0.0, 3.0, 0.98, step=0.01)
    TUE = st.number_input("Time spent using technology (TUE)", 0.0, 2.0, 0.63, step=0.01)
    CALC = st.radio("Alcohol consumption frequency (CALC)", ["no", "Sometimes", "Frequently", "Always"])
    MTRANS = st.radio("Main mode of transportation (MTRANS)", [
        "Public_Transportation", "Automobile", "Walking", "Bike", "Motorbike"
    ])

    if st.button("Make Prediction"):
        features = {
            "Gender": Gender,
            "Age": Age,
            "Height": Height,
            "Weight": Weight,
            "family_history_with_overweight": family_history_with_overweight,
            "FAVC": FAVC,
            "FCVC": FCVC,
            "NCP": NCP,
            "CAEC": CAEC,
            "SMOKE": SMOKE,
            "CH2O": CH2O,
            "SCC": SCC,
            "FAF": FAF,
            "TUE": TUE,
            "CALC": CALC,
            "MTRANS": MTRANS
        }

        result = make_prediction(features)
        if isinstance(result, int):
            st.success(f"Predicted obesity level: **{label_map.get(result, 'Unknown')}**")
        else:
            st.error(result)        

def make_prediction(features):
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=features)
        return response.json()["prediction"]
    except Exception as e:
        return f"Error: {e}"

if __name__ == '__main__':
    main()
