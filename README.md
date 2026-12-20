# 🏡 House Price Prediction

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:10172A,50:164E63,100:0F766E&height=220&section=header&text=House%20Price%20Prediction&fontSize=40&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38" width="100%" alt="House Price Prediction Banner"/>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=800&color=20C997&center=true&vCenter=true&width=750&lines=Predict+House+Prices+with+Machine+Learning;Explore+Housing+Data;Train+Regression+Models;Turn+Data+into+Smart+Predictions" alt="Animated Project Description"/>
</p>

<p align="center">
  <strong>An End-to-End Machine Learning Project for Housing Price Prediction</strong>
</p>

<p align="center">
  <a href="https://house-price-prediction-saraalnairat.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Live_Demo-Open_App-20C997?style=for-the-badge" alt="Live Demo"/>
  </a>
  <a href="https://github.com/saraalnairat22-dev/house-price-prediction">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub Repository"/>
  </a>
</p>

---

## 📌 Project Overview

**House Price Prediction** is an end-to-end Machine Learning project designed to analyze housing data, explore relationships between property features, train regression models, and predict house prices.

The project follows a complete Machine Learning workflow, starting from data exploration and preprocessing, moving through model training and evaluation, and ending with an interactive web application built using Streamlit.

Users can enter property characteristics and receive an estimated house price through the deployed application.

## 🎯 Project Objectives

- Analyze housing data and identify important factors affecting house prices.
- Perform data cleaning and preprocessing.
- Explore relationships between housing features and prices.
- Train and compare multiple regression algorithms.
- Evaluate model performance using regression metrics.
- Identify the most influential features.
- Deploy an interactive prediction application using Streamlit.

## 📂 Dataset

The project uses a housing dataset containing **545 records and 13 columns**.

### Dataset Features

| Feature | Description |
|---|---|
| price | House selling price |
| area | Area of the property |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| stories | Number of floors |
| mainroad | Whether the house is connected to the main road |
| guestroom | Availability of a guest room |
| basement | Availability of a basement |
| hotwaterheating | Availability of hot water heating |
| airconditioning | Availability of air conditioning |
| parking | Number of parking spaces |
| prefarea | Whether the property is in a preferred area |
| furnishingstatus | Furnishing condition |

### Dataset Summary

- Total records: 545
- Total columns: 13
- Missing values: 0
- Duplicate records: 0

## 🔍 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset, discover patterns, and investigate the relationships between housing characteristics and prices.

### 1. Area vs. Price

<p align="center">
  <img src="assets/area_vs_price.jpg" width="85%" alt="Area vs House Price"/>
</p>

This visualization explores the relationship between property area and selling price.

### 2. Price Distribution

<p align="center">
  <img src="assets/price_distribution.jpg" width="85%" alt="House Price Distribution"/>
</p>

This chart illustrates the distribution of house prices across the dataset.

### 3. Correlation Heatmap

<p align="center">
  <img src="assets/correlation_heatmap.jpg" width="85%" alt="Housing Features Correlation Heatmap"/>
</p>

The correlation heatmap helps identify relationships between numerical variables and house prices.

## ⚙️ Data Preprocessing

The following preprocessing steps were applied:

1. Checked the dataset for missing values and duplicates.
2. Separated the target variable (`price`) from input features.
3. Applied **One-Hot Encoding** to categorical variables.
4. Split the dataset into training and testing sets.
5. Used an 80/20 train-test split with `random_state=42`.

## 🤖 Machine Learning Models

Four regression algorithms were trained and evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

### 📊 Model Performance

The models were evaluated using three regression metrics:

- **MAE:** Mean Absolute Error
- **RMSE:** Root Mean Squared Error
- **R² Score:** Coefficient of Determination

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 970,043.40 | 1,324,506.96 | **0.6529** |
| Decision Tree | 1,230,810.49 | 1,643,522.79 | 0.4656 |
| Random Forest | 1,021,546.04 | 1,400,565.97 | 0.6119 |
| Gradient Boosting | 973,405.83 | 1,328,783.17 | 0.6507 |

### 🏆 Best Performing Model

**Linear Regression** achieved the best overall performance among the evaluated models, with an R² score of **65.29%**.

## 📈 Feature Importance

Random Forest feature importance was used to understand which property characteristics contribute most to the predictions.

<p align="center">
  <img src="assets/feature_importance.jpg" width="85%" alt="House Price Feature Importance"/>
</p>

### Top Influential Features

| Feature | Importance |
|---|---:|
| Area | 46.84% |
| Bathrooms | 15.15% |
| Air Conditioning | 6.27% |
| Parking | 5.75% |
| Stories | 5.71% |

The results indicate that **area** is the most influential feature in the Random Forest model.

## 🌐 Streamlit Web Application

The project includes an interactive web application developed using Streamlit.

Users can:

- Enter property characteristics.
- Select property features.
- Submit the information to the trained model.
- Receive an estimated house price.

<p align="center">
  <img src="assets/streamlit_app.jpg" width="90%" alt="House Price Prediction Streamlit Application"/>
</p>

<p align="center">
  <a href="https://house-price-prediction-saraalnairat.streamlit.app/">
    <img src="https://img.shields.io/badge/TRY%20THE%20LIVE%20APP-20C997?style=for-the-badge&logo=streamlit&logoColor=white" alt="Try the Live App"/>
  </a>
</p>

## 🛠️ Technologies Used

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,sklearn,pandas,numpy,matplotlib&theme=dark" alt="Technologies"/>
</p>

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning models and preprocessing |
| Streamlit | Interactive web application |
| Pickle | Model and feature storage |

## 📁 Project Structure

```text
house-price-prediction/
│
├── assets/
│   ├── area_vs_price.jpg
│   ├── correlation_heatmap.jpg
│   ├── feature_importance.jpg
│   ├── price_distribution.jpg
│   └── streamlit_app.jpg
│
├── Housing.csv
├── app.py
├── house_background.jpg
├── house_price_analysis.ipynb.ipynb
├── house_price_model.pkl
├── feature_names.pkl
├── requirements.txt
└── README.md
```

## 🚀 Run Locally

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

If Jupyter Notebook or Seaborn is not included in the requirements:

```bash
pip install seaborn jupyter
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔗 Project Links

- **GitHub Repository:** [House Price Prediction](https://github.com/saraalnairat22-dev/house-price-prediction)
- **Live Application:** [Open Streamlit App](https://house-price-prediction-saraalnairat.streamlit.app/)

## 👩‍💻 Author

**Sara Alnairat**

Artificial Intelligence Student | AI & Machine Learning Enthusiast

- GitHub: [saraalnairat22-dev](https://github.com/saraalnairat22-dev)
- LinkedIn: [Sara Alnairat](https://www.linkedin.com/in/sara-alnairat-4336aa297/)

---

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&duration=3000&pause=1000&color=20C997&center=true&vCenter=true&width=650&lines=Turning+Data+Into+Predictions;Building+Smart+Machine+Learning+Solutions;Thanks+for+Visiting!" alt="Animated Footer"/>
</p>

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>
