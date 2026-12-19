# AI-Based Plant Disease Detection System

# Project Overview
This project uses a Convolutional Neural Network (CNN) to identify tomato leaf conditions from images. It classifies tomato leaves into three categories: Tomato Early Blight, Tomato Late Blight, and Tomato Healthy.

The system also provides a simple web application built with Streamlit, where users can upload tomato leaf images and receive predictions.

# Dataset
The dataset was obtained from the PlantVillage dataset on Kaggle.

It contains 4,500 images distributed across three classes:

- Tomato Early Blight: 1,000 images
- Tomato Healthy: 1,591 images
- Tomato Late Blight: 1,909 images

The dataset was divided into:
- Training data: 80% (3,600 images)
- Validation data: 20% (900 images)

# Technologies Used
- Python
- TensorFlow and Keras
- NumPy
- Matplotlib
- Pillow
- Streamlit

# Model Development
A simple Convolutional Neural Network (CNN) was developed to classify the tomato leaf images.

The images were resized to 128 × 128 pixels and the model was trained for 5 epochs.

# Model Performance
The model achieved the following validation results:

- Validation Accuracy: 90.44%
- Validation Loss: 0.3125

# Application Features
- Upload tomato leaf images.
- Display uploaded images.
- Predict whether a tomato leaf is healthy or affected by Early Blight or Late Blight.
- Display the predicted class.

# How to Run the Project

1. Install the required libraries:

```bash
pip install tensorflow streamlit numpy matplotlib pillow
```

2. Ensure that `app.py` and `plant_disease_model.keras` are in the project folder.

3. Run the application:

```bash
python -m streamlit run app.py
```

4. Upload a tomato leaf image to obtain a prediction.

# Conclusion
The project demonstrates the use of deep learning and image classification to identify selected tomato leaf conditions. The trained model achieved 90.44% validation accuracy and was integrated into a Streamlit web application.

**Note:** The system is limited to the three tomato leaf categories used during training. Its predictions should be treated as model outputs rather than professional agricultural diagnoses.