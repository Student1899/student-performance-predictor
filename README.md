# Student Performance Predictor

A Machine Learning web application built using Flask and Linear Regression that predicts student exam scores based on study-related factors.

---

# Project Overview

This project uses a Linear Regression model trained on student performance data to predict exam scores based on:

- Hours Studied
- Previous Scores
- Sleep Hours
- Sample Papers Practiced

The application provides:
- Real-time score prediction
- Model accuracy metrics
- Data visualization graphs
- Input validation
- Interactive web interface using Flask

---

# Features

## Machine Learning
- Data preprocessing and cleaning
- Linear Regression model training
- Train-test split
- Model evaluation using:
  - MAE (Mean Absolute Error)
  - R² Score

## Web Application
- Flask backend integration
- HTML/CSS frontend
- User input form
- Prediction display
- Clear/reset functionality

## Data Visualization
- Actual vs Predicted Exam Scores graph
- Study Hours vs Exam Score graph

## Input Validation
- Range restrictions for user inputs
- Decimal value support

---

# Technologies Used

## Backend
- Python
- Flask

## Machine Learning
- Scikit-learn
- Pandas
- NumPy

## Visualization
- Matplotlib

## Frontend
- HTML
- CSS

---

# Project Structure

```text
STUDENT-PERFORMANCE-PREDICTOR/
│
├── static/
│   ├── graph1.png
│   └── graph2.png
│
├── templates/
│   └── index.html
│
├── app.py
├── model.pkl
├── student_exam_score.xlsx
├── train_model.py
├── requirements.txt
└── README.md
```

---

# Input Ranges

| Feature | Allowed Range |
|---|---|
| Hours Studied | 0 to 18 |
| Previous Scores | 0 to 100 |
| Sleep Hours | 4 to 12 |
| Sample Papers Practiced | 0 to 20 |

---

# Model Performance

| Metric | Value |
|---|---|
| Mean Absolute Error (MAE) | 0.568 |
| R² Score | 0.998 |

---

# How To Run The Project

## Step 1: Clone Repository

```bash
git clone <repository-link>
```

---

## Step 2: Open Project Folder

```bash
cd STUDENT-PERFORMANCE-PREDICTOR
```

---

## Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## Step 4: Train Model

```bash
python train_model.py
```

This will:
- train the model
- generate graphs
- save model.pkl

---

## Step 5: Run Flask Application

```bash
python app.py
```

---

## Step 6: Open Browser

Visit:

```text
http://127.0.0.1:5000
```

---

# Sample Inputs

| Hours Studied | Previous Scores | Sleep Hours | Sample Papers Practiced |
|---|---|---|---|
| 8 | 85 | 7 | 5 |
| 5.5 | 72 | 6.5 | 3 |
| 10 | 95 | 6 | 8 |

---

# Future Improvements

- Deploy application online
- Add more machine learning algorithms
- Improve UI design
- Add more visualizations
- Add database integration

---

# Learning Outcomes

This project helped in understanding:
- Machine Learning workflow
- Data preprocessing
- Model evaluation
- Flask web development
- Frontend-backend integration
- Graph visualization
- Project structuring

---

# Author

Created as a beginner Machine Learning + Flask integration project.