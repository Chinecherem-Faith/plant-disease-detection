import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image


st.title("AI-Based Plant Disease Detection System")

st.write("Upload a tomato leaf image to detect whether it is healthy or affected by Early Blight or Late Blight.")

model = tf.keras.models.load_model("plant_disease_model.keras")

class_names = [
    "Tomato_Early_blight",
    "Tomato_Late_blight",
    "Tomato_healthy"
]

uploaded_file = st.file_uploader(
    "Upload a tomato leaf image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file is not None:
    uploaded_image = Image.open(uploaded_file).convert("RGB")

    st.image(
        uploaded_image,
        caption="Uploaded Tomato Leaf",
        use_container_width=True
    )

    img = uploaded_image.resize((128, 128))

    img_array = np.array(img)
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)

    predicted_class = class_names[np.argmax(prediction)]

    st.success(f"Prediction: {predicted_class}")