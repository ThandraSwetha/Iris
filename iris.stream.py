import streamlit as st
import requests

st.title("🌸 Iris Flower Species Prediction 🪻")
st.sidebar.write("Enter your inputs")

a = st.sidebar.slider("Sepal_length", 0.0, 10.0)
b = st.sidebar.slider("Sepal_width", 0.0, 10.0)
c = st.sidebar.slider("Petal_length", 0.0, 10.0)
d = st.sidebar.slider("Petal_Width", 0.0, 10.0)

sub = st.sidebar.button("Submit")

if sub:
    st.write("Sepal_length:", a)
    st.write("Sepal_width:", b)
    st.write("Petal_length:", c)
    st.write("Petal_Width:", d)

p = st.button("Predict")

if p:
    data = {
        "sepal_length": a,
        "sepal_width": b,
        "petal_length": c,
        "petal_width": d
        }

        
    res = requests.post("http://127.0.0.8000/prd", json=data)

    result = res.json()
    st.success(f"🌼 Predicted Species: {result['Predicted_Species']}")
        

