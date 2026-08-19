# 🧠 AI Mental Health Monitoring

## 📌 Project Overview

AI Mental Health Monitoring is a Machine Learning project designed to analyze factors related to students' mental health and build a prediction system using Python and Machine Learning techniques.

The project uses a student social media and mental health dataset to explore relationships between social media usage, lifestyle factors, and mental health indicators. A trained Machine Learning model is integrated with a simple prediction interface.

> **Note:** This project is intended for educational and analytical purposes. It is not a medical diagnostic or treatment system.

---

## 🎯 Objectives

- Analyze student social media and mental health data.
- Perform data preprocessing and exploratory analysis.
- Identify important factors associated with mental health outcomes.
- Train and evaluate Machine Learning models.
- Save the trained model for future predictions.
- Build a simple prediction interface.
- Demonstrate an end-to-end Machine Learning workflow.

---

## 🗂️ Dataset

**Dataset:** `Student Social Media And Mental Health Impact.csv`

The dataset contains information related to students, social media usage, lifestyle factors, and mental-health-related indicators.

The dataset is used for:

- Data exploration
- Data preprocessing
- Feature analysis
- Machine Learning model development
- Prediction

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Data Analysis

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn

### Machine Learning

- Scikit-learn
- Machine Learning classification techniques

### Database

- SQLite

### Development Tools

- Jupyter Notebook
- HTML
- Python

---

## 🔄 Project Workflow

```text
Dataset
   ↓
Data Collection
   ↓
Data Cleaning
   ↓
Exploratory Data Analysis
   ↓
Feature Preparation
   ↓
Train-Test Split
   ↓
Machine Learning Model
   ↓
Model Evaluation
   ↓
Model Saving
   ↓
Prediction Interface
```

---

## 📊 Data Analysis

The project explores the dataset to understand patterns and relationships between different student and social media factors.

The analysis includes:

- Missing-value analysis
- Data cleaning
- Descriptive statistics
- Feature analysis
- Distribution analysis
- Relationship analysis
- Visualization of important variables

The complete analysis is available in:

`ML_Project.ipynb`

---

## 🤖 Machine Learning

The project includes a trained Machine Learning model that can be used to generate predictions based on the input features.

The trained model is stored as:

```text
Mental_Health_Model.pkl
```

The model is loaded by the Python application to perform predictions.

---

## 🌐 Prediction Interface

The project also includes a simple HTML-based prediction interface:

```text
mental_health_predictor.html
```

The interface provides a user-friendly way to enter relevant information and interact with the prediction system.

---

## 📁 Project Structure

```text
AI-Mental-Health-Monitoring/
│
├── ML_Project.ipynb
│       └── Data analysis and Machine Learning workflow
│
├── main.py
│       └── Main application
│
├── run_all.py
│       └── Project execution script
│
├── models.py
│       └── Machine Learning model-related functions
│
├── database.py
│       └── Database operations
│
├── Mental_Health_Model.pkl
│       └── Trained Machine Learning model
│
├── mental_health_predictor.html
│       └── Prediction interface
│
├── Student Social Media And Mental Health Impact.csv
│       └── Dataset
│
├── requirements.txt
│       └── Required Python libraries
│
├── .gitignore
│       └── Git ignored files
│
└── README.md
        └── Project documentation
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Varshapandey-8757/AI-Mental-Health-Monitoring.git
```

### 2. Open the project folder

```bash
cd AI-Mental-Health-Monitoring
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Run the Python application

```bash
python main.py
```

If the project uses the project runner:

```bash
python run_all.py
```

### Run the Jupyter Notebook

Start Jupyter Notebook:

```bash
jupyter notebook
```

Then open:

```text
ML_Project.ipynb
```

and run the notebook cells sequentially.

---

## 📈 Model Development

The Machine Learning workflow includes:

1. Loading the dataset
2. Understanding the dataset
3. Handling missing values
4. Preparing features
5. Splitting data into training and testing sets
6. Training the Machine Learning model
7. Evaluating the model
8. Saving the trained model
9. Using the model for prediction

---

## 💡 Key Insights

The project demonstrates how Machine Learning and Data Analytics can be used to identify patterns in student-related behavioral and social media data.

Potential applications include:

- Early identification of risk patterns
- Understanding relationships between social media usage and well-being
- Data-driven analysis of student behavior
- Supporting research and educational analytics

These insights should not be interpreted as medical conclusions.

---

## 🚀 Future Improvements

Future versions of this project could include:

- Improved model performance through hyperparameter tuning
- Comparison of multiple Machine Learning algorithms
- Additional evaluation metrics
- Interactive Power BI dashboard
- Improved web application interface
- Cloud deployment
- Real-time prediction API
- Explainable AI techniques
- Larger and more diverse datasets

---

## 📚 Skills Demonstrated

This project demonstrates practical experience with:

- Python
- Pandas
- NumPy
- Data Cleaning
- Exploratory Data Analysis
- Data Visualization
- Machine Learning
- Model Evaluation
- Model Deployment Concepts
- SQLite
- Jupyter Notebook
- Git & GitHub

---

## ⚠️ Disclaimer

This project is created for **educational and portfolio purposes only**.

The predictions generated by this project should **not be considered medical advice, diagnosis, or treatment recommendations**. Mental health assessment should be performed by qualified healthcare professionals.

---

## 👩‍💻 Author

**Varsha Pandey**

Data Analytics & Machine Learning Enthusiast

GitHub:
https://github.com/Varshapandey-8757
