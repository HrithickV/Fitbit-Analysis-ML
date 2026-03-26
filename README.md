# 🏃‍♂️ Fitbit Analysis: Calorie Burn Predictor (ML)

A high-precision Machine Learning application designed to predict calorie expenditure during workouts. This project was developed as part of a physical transformation goal (targeting a drop from 99kg to 80kg) and serves as a technical showcase for the **HCL/GUVI** internship requirements.

## 📊 Project Overview
This application uses a **Random Forest Regressor** to predict calories burned based on biometric data and workout intensity. It features a real-time dashboard built with **Streamlit**.

### Key Achievements:
* **Model Accuracy:** Achieved an **R2 Score of 0.9978** and a Mean Absolute Error (MAE) of only **3.91 kcal**.
* **Data Pipeline:** Full preprocessing of 11,000+ samples, including feature scaling and categorical encoding.
* **Deployment:** Interactive UI for real-time predictions.

---

## 🛠️ Technical Stack
* **Language:** Python 3.9+
* **Libraries:** Pandas, NumPy, Scikit-Learn, Joblib
* **UI Framework:** Streamlit
* **Model:** Random Forest (Comparison performed against SVR, KNN, and Linear Regression)

---

## 📈 Model Performance
Model  R2 Score |MAE (kcal) 

| **Random Forest** | **0.9976** | **4.12** |
| Decision Tree | 0.9931 | 8.59 |
| Linear Regression | 0.9113 | 34.62 |
| SVR | -0.032 | 137.23 |

---

## 🚀 How to Run the App
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Fitbit-Analysis-ML.git](https://github.com/YOUR_USERNAME/Fitbit-Analysis-ML.git)
   cd Fitbit-Analysis-ML

