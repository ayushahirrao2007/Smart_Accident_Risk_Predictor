# 🚗 Smart Accident Risk Predictor

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)

</p>

---

## 📌 Project Overview

The **Smart Accident Risk Predictor** is a Machine Learning application that predicts the **risk level of road accidents** based on different road and environmental conditions.

The model analyzes several factors such as:

- 🛣 Road Type
- 🚧 Number of Lanes
- ↩ Road Curvature
- 🚗 Speed Limit
- 💡 Lighting Condition
- 🌦 Weather Condition
- 🚸 Road Signs Availability
- 🛤 Public Road
- 🕒 Time of Day
- 🎉 Holiday
- 🏫 School Season
- ⚠ Previous Reported Accidents

The prediction is displayed as a **risk score** along with an easy-to-understand **Low**, **Medium**, or **High** risk category.

---

# 📂 Project Structure

```text
Smart_Accident_Risk_Predictor/
│
├── app.py
├── README.md
│
├── data/
│   ├── raw_data.csv
│   ├── x_train_transformed.csv
│   ├── x_test_transformed.csv
│   ├── y_train.csv
│   └── y_test.csv
│
├── models/
│   ├── decision_tree.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│   ├── EDA.ipynb
│   ├── Preprocessing.ipynb
│   ├── model.ipynb
│   └── Model_Evaluation.ipynb
│
└── src/
    ├── predict.py
    └── utils.py
```

---

# 🚀 Features

✅ Interactive Streamlit Dashboard

✅ Modern User Interface

✅ Data Preprocessing Pipeline

✅ Machine Learning Prediction

✅ Decision Tree Regression Model

✅ Risk Classification

✅ Real-time Prediction

---

# 📊 Dataset Features

| Feature | Description |
|----------|-------------|
| Road Type | Urban, Rural, Highway |
| Number of Lanes | Total lanes on the road |
| Curvature | Road curvature (0–1) |
| Speed Limit | Maximum speed allowed |
| Lighting | Daylight, Dim, Night |
| Weather | Clear, Rainy, Foggy |
| Road Signs Present | Yes / No |
| Public Road | Yes / No |
| Time of Day | Morning, Afternoon, Evening |
| Holiday | Yes / No |
| School Season | Yes / No |
| Number of Reported Accidents | Historical accident count |

---

# 🤖 Machine Learning Workflow

```
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Encoding
      │
      ▼
Scaling
      │
      ▼
Train/Test Split
      │
      ▼
Decision Tree Model
      │
      ▼
Model Serialization (.pkl)
      │
      ▼
Streamlit Web App
```

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- Streamlit
- Matplotlib
- Jupyter Notebook

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/ayushahirrao2007/Smart_Accident_Risk_Predictor.git
```

```bash
cd Smart_Accident_Risk_Predictor
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Run the Application

```bash
streamlit run app.py
```

After running the application, open your browser:

```
http://localhost:8501
```

---

# 📷 Application Preview

```
+------------------------------------------------------+

        🚗 Smart Accident Risk Predictor

--------------------------------------------------------

Road Type             [ Urban ▼ ]

Number of Lanes       [ 2 ]

Curvature             [ 0.34 ]

Speed Limit           [ 45 ]

Lighting              [ Daylight ▼ ]

Weather               [ Clear ▼ ]

...

           🚀 Predict Accident Risk

--------------------------------------------------------

Prediction Score

0.81

🔴 High Risk

--------------------------------------------------------
```

---

# 📈 Model Information

| Property | Value |
|-----------|-------|
| Algorithm | Decision Tree Regressor |
| Framework | Scikit-Learn |
| Target | Accident Risk Score |
| Output | Continuous Risk Score |
| UI | Streamlit |

---

# 📌 Future Improvements

- XGBoost Model
- Random Forest Model
- Feature Importance Visualization
- SHAP Explainability
- Cloud Deployment
- Live Weather API Integration
- Google Maps Integration
- Model Comparison Dashboard

---

# 📄 License

This project is intended for **educational and portfolio purposes**.

---

# 👨‍💻 Author

**Ayush Ahirrao**

Artificial Intelligence Student

Machine Learning & AI Developer

---

## ⭐ If you found this project useful, consider giving it a star on GitHub.