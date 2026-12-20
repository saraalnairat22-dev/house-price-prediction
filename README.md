# 🏡 House Price Prediction

<p align="center">
  <img src="assets/house_animation.gif" width="100%" alt="Animated House Price Prediction Banner">
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=20C997&center=true&vCenter=true&width=700&lines=Predict+House+Prices+with+Machine+Learning;Explore+Housing+Data;Train+Regression+Models;Turn+Data+into+Smart+Predictions" alt="Animated Project Description">
</p>

<p align="center">
  An End-to-End Machine Learning Project for House Price Prediction
</p>

<p align="center">
  <a href="https://house-price-prediction-saraalnairat.streamlit.app/">
    <img src="https://img.shields.io/badge/🏠_LIVE_DEMO-Launch_Application-20C997?style=for-the-badge" alt="Live Demo">
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Machine_Learning-Regression-orange?style=for-the-badge" alt="Machine Learning">
  <img src="https://img.shields.io/badge/Streamlit-Deployed-FF4B4B?style=for-the-badge&logo=streamlit" alt="Streamlit">
</p>

---

## 🌟 Project Overview

House Price Prediction is an end-to-end Machine Learning project that predicts house prices based on different property characteristics.

The project combines data analysis, visualization, preprocessing, regression algorithms, and model evaluation to build a practical prediction system.

An interactive Streamlit application allows users to enter property details and receive an estimated house price.

## 🌐 Live Application

<p align="center">
  <a href="https://house-price-prediction-saraalnairat.streamlit.app/">
    <img src="assets/streamlit_app.png" width="90%" alt="Live House Price Prediction Application">
  </a>
</p>

<p align="center">
  <a href="https://house-price-prediction-saraalnairat.streamlit.app/">
    <img src="https://img.shields.io/badge/OPEN_APPLICATION-Click_Here-FF4B4B?style=for-the-badge&logo=streamlit" alt="Open Application">
  </a>
</p>

---

## 🎯 Project Objectives

- Analyze housing data and discover meaningful patterns.
- Understand the relationship between house features and prices.
- Apply data preprocessing and feature encoding.
- Train and compare multiple regression models.
- Evaluate prediction performance.
- Deploy an interactive Machine Learning application.

## 📊 Dataset Description

The dataset contains **545 records and 13 columns** describing different housing characteristics.

| Feature | Description |
|---|---|
| price | House selling price |
| area | Total house area |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| stories | Number of floors |
| mainroad | Main road accessibility |
| guestroom | Guest room availability |
| basement | Basement availability |
| hotwaterheating | Hot water heating availability |
| airconditioning | Air conditioning availability |
| parking | Number of parking spaces |
| prefarea | Preferred area |
| furnishingstatus | Furnishing condition |

### Dataset Statistics

- Records: 545
- Features: 13
- Missing Values: 0
- Duplicate Records: 0

---

## 🔍 Exploratory Data Analysis

### 1. Area vs. House Price

<p align="center">
  <img src="assets/area_vs_price.png" width="85%" alt="Area vs House Price Visualization">
</p>

This scatter plot explores the relationship between house area and selling price.

### 2. House Price Distribution

<p align="center">
  <img src="assets/price_distribution.png" width="85%" alt="House Price Distribution">
</p>

This visualization shows how house prices are distributed across the dataset.

### 3. Correlation Heatmap

<p align="center">
  <img src="assets/correlation_heatmap.png" width="85%" alt="Housing Features Correlation Heatmap">
</p>

The heatmap illustrates correlations between numerical features and helps identify relationships with house prices.

---

## ⚙️ Data Preprocessing

The following preprocessing steps were applied:

1. Dataset inspection.
2. Missing values and duplicate checks.
3. Separation of features and target variable.
4. One-Hot Encoding for categorical variables.
5. Train-test splitting.

**Training Set:** 80%

**Testing Set:** 20%

**Random State:** 42

## 🤖 Machine Learning Models

Four regression algorithms were implemented:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

## 📈 Model Evaluation

The models were evaluated using:

- MAE – Mean Absolute Error
- RMSE – Root Mean Squared Error
- R² Score – Coefficient of Determination

### Performance Comparison

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 970,043.40 | 1,324,506.96 | **0.6529** |
| Decision Tree | 1,230,810.49 | 1,643,522.79 | 0.4656 |
| Random Forest | 1,021,546.04 | 1,400,565.97 | 0.6119 |
| Gradient Boosting | 973,405.83 | 1,328,783.17 | 0.6507 |

### 🏆 Best Model

**Linear Regression** achieved the best overall performance, with an R² score of **65.29%**.

It was selected for the final prediction application.

---

## 📊 Feature Importance

Random Forest feature importance was used to understand which housing characteristics contribute most to predictions.

<p align="center">
  <img src="assets/feature_importance.png" width="85%" alt="Random Forest Feature Importance Chart">
</p>

### Top Features

| Feature | Importance |
|---|---:|
| Area | 46.84% |
| Bathrooms | 15.15% |
| Air Conditioning | 6.27% |
| Parking | 5.75% |
| Stories | 5.71% |

House area is the most influential feature among the listed features.

---

## 🖥️ Streamlit Application

The application provides an interactive interface for house price prediction.

### Main Features

- Interactive property inputs.
- House price estimation.
- Integration with the trained Machine Learning model.
- User-friendly interface.
- Real-time prediction based on entered property details.

<p align="center">
  <img src="assets/streamlit_app.png" width="90%" alt="Streamlit Application Screenshot">
</p>

---

## 🛠️ Technologies Used

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,sklearn" alt="Python and Machine Learning">
</p>

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Streamlit | Web application |
| Pickle | Model serialization |

## 📁 Project Structure

```text
house-price-prediction/
│
├── assets/
│   ├── house_animation.gif
│   ├── streamlit_app.png
│   ├── area_vs_price.png
│   ├── price_distribution.png
│   ├── correlation_heatmap.png
│   └── feature_importance.png
│
├── Housing.csv
├── app.py
├── house_price_analysis.ipynb.ipynb
├── house_price_model.pkl
├── feature_names.pkl
├── house_background.jpg
├── requirements.txt
└── README.md
```

## 🚀 Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/saraalnairat22-dev/house-price-prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd house-price-prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

---

## 🔗 Project Links

- 🌐 **Live Application:** [House Price Prediction](https://house-price-prediction-saraalnairat.streamlit.app/)
- 💻 **GitHub Repository:** [House Price Prediction](https://github.com/saraalnairat22-dev/house-price-prediction)
- 👩‍💻 **GitHub Profile:** [Sara Alnairat](https://github.com/saraalnairat22-dev)
- 🔗 **LinkedIn:** [LinkedIn Profile](https://www.linkedin.com/in/sara-al-nairat-4336aa297/)

---

## 👩‍💻 Author

**Sara Alnairat**

Artificial Intelligence Student | Machine Learning & Robotics Enthusiast

<p align="center">
  <a href="https://github.com/saraalnairat22-dev">
    <img src="https://img.shields.io/badge/GitHub-Profile-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://www.linkedin.com/in/sara-al-nairat-4336aa297/">
    <img src="https://img.shields.io/badge/LinkedIn-Profile-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn">
  </a>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&duration=3000&pause=1000&color=20C997&center=true&vCenter=true&width=500&lines=Turning+Data+Into+Predictions;Building+Smart+Machine+Learning+Solutions;Thanks+for+Visiting!" alt="Animated Footer">
</p>

<p align="center">
  **Built with Python, Machine Learning, and Streamlit.**
</p>
