# 🎓 Student Placement Prediction AI

An AI-powered Student Placement Prediction System built using Python, Pandas, Scikit-learn and Streamlit. This application predicts whether a student is likely to get placed based on academic performance and other student-related features.

## 🚀 Project Overview

The Student Placement Prediction AI uses Machine Learning to classify students into two categories:

- Placed
- Not Placed

The project uses a Semi-Supervised Learning approach with the SelfTrainingClassifier algorithm. It can learn from both labelled and unlabelled student records.

## 🧠 Machine Learning Algorithm

**Self-Training Classifier**

Base Estimator: Logistic Regression

Preprocessing: StandardScaler

Label Encoding: LabelEncoder

The model uses a confidence threshold of 0.80 to assign pseudo-labels to eligible unlabelled records.

## 📊 Input Features

The model uses the following five features:

| Feature | Description |
|---|---|
| CGPA | Student's academic performance |
| Aptitude_Score | Student's aptitude assessment score |
| Projects | Number of completed projects |
| Degree | Student's degree |
| Department | Student's academic department |

## ✨ Key Features

- Excel dataset upload (.xlsx)
- Automatic dataset reading using Pandas
- Student placement prediction
- Machine Learning-based classification
- Placement status display
- Total student count
- Placed and Not Placed summary
- Download prediction results as CSV
- Support for additional Excel columns, which are ignored during prediction

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- NumPy
- Joblib
- Machine Learning

## 📂 Project Structure

```text
Student-Placement-Prediction-AI/
│
├── app.py
├── model.py
├── placeai.pkl
├── degree.pkl
├── department.pkl
├── PlaceWiseDATA.csv
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder

```bash
cd Student-Placement-Prediction-AI
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

## 📁 Excel File Upload

Upload an Excel file containing these columns:

- CGPA
- Aptitude_Score
- Projects
- Degree
- Department

Additional columns are allowed and will not be used by the prediction model.

The Degree and Department values must belong to categories supported by the trained encoders.

## 📈 Model Evaluation

The model can be evaluated using:

- Training Accuracy
- Testing Accuracy

The dataset is divided into training and testing subsets using `train_test_split()`.

## 🌐 Live Demo

**Live Application:** [https://placement-prediction-ai-ajay.streamlit.app/]

## 👨‍💻 Developer

**Ajay Dhangar**

BCA Student | Aspiring Data Scientist

**LinkedIn:** https://www.linkedin.com/in/ajay-dhangar-563b65370/

---

⭐ If you find this project useful, consider giving it a star!
