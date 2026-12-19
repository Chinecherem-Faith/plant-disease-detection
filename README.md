# AI-Based Plant Disease Detection System Using CNN

## 1. Project Overview

This project involves the development of an AI-based system for detecting tomato leaf diseases using a Convolutional Neural Network (CNN).

The system classifies tomato leaf images into three categories:

- Tomato Early Blight
- Tomato Late Blight
- Tomato Healthy

A simple web application was developed using Streamlit to allow users to upload tomato leaf images and receive predictions.

## 2. Dataset Description

The project uses a labelled image dataset containing 4,500 tomato leaf images belonging to three classes.

The images were divided into three datasets:

| Dataset | Number of Images |
|---|---:|
| Training | 3,149 |
| Validation | 674 |
| Testing | 677 |
| **Total** | **4,500** |

The images were resized to 128 × 128 pixels and normalised before model training.

**Dataset:** PlantVillage Dataset

**Source:** Kaggle

**Dataset Link:** https://www.kaggle.com/datasets/arjuntejaswi/plant-village

The project uses three tomato leaf categories: Early Blight, Late Blight, and Healthy.

## 3. Technologies Used

- Python
- TensorFlow and Keras
- NumPy
- Matplotlib
- Scikit-learn
- Pillow
- Streamlit

## 4. Model Development

A Convolutional Neural Network (CNN) was developed using TensorFlow/Keras.

The model consists of:
- Rescaling layer
- Two convolutional layers
- Two max-pooling layers
- Flatten layer
- Dense layer
- Output layer with three classes

The model was trained for 5 epochs using the Adam optimizer.

## 5. Model Evaluation

The model was evaluated using the separate testing dataset containing 677 images.

The following results were obtained:

- Test Accuracy: 92.91%
- Test Loss: 0.1962

### Classification Report

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Tomato Early Blight | 0.79 | 0.93 | 0.86 |
| Tomato Late Blight | 0.96 | 0.87 | 0.91 |
| Tomato Healthy | 1.00 | 1.00 | 1.00 |

The confusion matrix and misclassified image analysis were also used to examine the model's performance.

## 6. Application Features

The Streamlit application provides the following features:

- Upload tomato leaf images.
- Display uploaded images.
- Predict tomato leaf conditions.
- Classify images into Early Blight, Late Blight, or Healthy.

## 7. How to Run the Project

### Step 1: Install the required libraries

```bash
pip install -r requirements.txt
```

### Step 2: Run the application

```bash
python -m streamlit run app.py
```

### Step 3: Upload an image

Upload a tomato leaf image through the application to receive a prediction.

## 8. Project Limitations

- The system is limited to the three tomato leaf categories used during training.
- Some Early Blight and Late Blight images were incorrectly classified.
- Variations in leaf appearance and image quality may affect prediction performance.
- The system should be treated as an image classification tool rather than a substitute for professional agricultural diagnosis.

## 9. Conclusion

The project demonstrates how deep learning and computer vision can be applied to agricultural disease detection.

The developed CNN model achieved 92.91% accuracy on the testing dataset and was successfully integrated into a Streamlit application.

The project provides a simple demonstration of how artificial intelligence can support the identification of selected tomato leaf diseases.