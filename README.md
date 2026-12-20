# 🏡 House Price Prediction

### Machine Learning | Real Estate Analytics | Predictive Modeling

A machine learning project that analyzes housing data, identifies important property characteristics, and predicts house prices using regression algorithms.

---

## 📌 Project Overview

House prices are influenced by several factors, including property size, number of bedrooms and bathrooms, number of floors, parking availability, and additional facilities.

**House Price Prediction** is a data science and machine learning project designed to estimate property prices based on housing characteristics.

The project follows an end-to-end machine learning workflow, starting with data exploration and preprocessing, followed by model development, performance evaluation, and deployment through an interactive Streamlit application.

## 🎯 Project Objectives

- Analyze and understand housing market data.
- Perform data cleaning and preprocessing.
- Explore relationships between property features and prices.
- Apply categorical feature encoding.
- Develop and compare regression models.
- Evaluate model performance using standard regression metrics.
- Identify influential features affecting predictions.
- Build an interactive house price prediction application.

## 🏠 Application Preview

\<p align="center">
&#x20; \<img src="assets/streamlit_app.png" width="90%" alt="House Price Prediction Streamlit Application">
\</p>

The application allows users to enter property characteristics and receive an estimated house price through an interactive interface.

### Application Features

- Enter property area.
- Select the number of bedrooms and bathrooms.
- Specify the number of stories.
- Select parking availability.
- Choose property facilities and amenities.
- Specify furnishing status.
- Generate an estimated house price.

## 📊 Dataset

The project uses a housing dataset containing **545 records and 13 columns**.

### Dataset Features

| Feature          | Description                           |
| ---------------- | ------------------------------------- |
| price            | House selling price (target variable) |
| area             | Property area                         |
| bedrooms         | Number of bedrooms                    |
| bathrooms        | Number of bathrooms                   |
| stories          | Number of floors                      |
| mainroad         | Main road accessibility               |
| guestroom        | Guest room availability               |
| basement         | Basement availability                 |
| hotwaterheating  | Hot water heating availability        |
| airconditioning  | Air conditioning availability         |
| parking          | Number of parking spaces              |
| prefarea         | Preferred area indicator              |
| furnishingstatus | Furnishing condition                  |

### Dataset Summary

- Total Records: 545
- Total Columns: 13
- Missing Values: 0
- Duplicate Records: 0
- Target Variable: `price`

## 🔍 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was conducted to understand the dataset, investigate feature relationships, and identify patterns that may influence house prices.

### 1. House Area vs. Price

This visualization explores the relationship between property size and selling price.

\<p align="center">
&#x20; \<img src="assets/area_vs_price.png" width="85%" alt="House Area vs Price">
\</p>

### 2. House Price Distribution

A distribution analysis used to understand how house prices are spread across the dataset.

\<p align="center">
&#x20; \<img src="assets/price_distribution.png" width="85%" alt="House Price Distribution">
\</p>

### 3. Feature Correlation Analysis

A correlation heatmap used to examine relationships between numerical housing features.

\<p align="center">
&#x20; \<img src="assets/correlation_heatmap.png" width="85%" alt="Feature Correlation Heatmap">
\</p>

## ⚙️ Machine Learning Workflow

The project follows these main stages:

1. Dataset loading and exploration.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis.
4. Categorical feature encoding.
5. Training and testing data split.
6. Regression model training.
7. Model performance evaluation.
8. Best model selection and saving.
9. Streamlit application development.

## 🤖 Model Development

Four regression algorithms were implemented and compared:

| Model                       | Description                                                      |
| --------------------------- | ---------------------------------------------------------------- |
| Linear Regression           | Models linear relationships between features and prices.         |
| Decision Tree Regressor     | Learns decision rules from housing features.                     |
| Random Forest Regressor     | Combines multiple decision trees for prediction.                 |
| Gradient Boosting Regressor | Builds sequential tree-based models to reduce prediction errors. |

### Data Preprocessing

The preprocessing workflow includes:

- Separating input features and target variable.
- Applying One-Hot Encoding to categorical features.
- Splitting the dataset into training and testing sets.
- Using an 80/20 train-test split.
- Setting `random_state=42` for reproducibility.

## 📈 Model Evaluation & Results

The models were evaluated using three regression metrics:

- **MAE (Mean Absolute Error):** Measures the average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Measures prediction error while giving greater weight to larger errors.
- **R² Score:** Measures how much variation in the target variable is explained by the model.

### Model Comparison

| Model             |          MAE |         RMSE |     R² |
| ----------------- | -----------: | -----------: | -----: |
| Linear Regression |   970,043.40 | 1,324,506.96 | 0.6529 |
| Decision Tree     | 1,230,810.49 | 1,643,522.79 | 0.4656 |
| Random Forest     | 1,021,546.04 | 1,400,565.97 | 0.6119 |
| Gradient Boosting |   973,405.83 | 1,328,783.17 | 0.6507 |

### 🏆 Best Performing Model

**Linear Regression** achieved the best overall results among the evaluated models.

- MAE: 970,043.40
- RMSE: 1,324,506.96
- R² Score: 0.6529

The model explains approximately **65.29% of the variation** in house prices on the test set.

## 🔑 Feature Importance

Random Forest feature importance was used to examine which property characteristics contributed most to the model's predictions.

\<p align="center">
&#x20; \<img src="assets/feature_importance.png" width="85%" alt="House Price Prediction Feature Importance">
\</p>

### Top Influential Features

| Feature          | Importance |
| ---------------- | ---------: |
| Area             |     46.84% |
| Bathrooms        |     15.15% |
| Air Conditioning |      6.27% |
| Parking          |      5.75% |
| Stories          |      5.71% |

**Key Insight:** Property area was the most influential feature in the Random Forest model, followed by the number of bathrooms.

*Feature importance represents model reliance on input variables and does not establish causal relationships.*

## 🖥️ Interactive Prediction Application

The project includes a web-based prediction application developed using **Streamlit**.

Users can enter property information through an interactive interface and obtain an estimated house price using the trained Linear Regression model.

### How to Use the Application

1. Enter the property area.
2. Select the number of bedrooms and bathrooms.
3. Specify the number of stories and parking spaces.
4. Select the available property facilities.
5. Choose the furnishing status.
6. Click the prediction button.
7. View the estimated house price.

## 🛠️ Technologies & Tools

| Technology       | Purpose                               |
| ---------------- | ------------------------------------- |
| Python           | Core programming language             |
| Pandas           | Data manipulation and analysis        |
| NumPy            | Numerical computing                   |
| Matplotlib       | Data visualization                    |
| Seaborn          | Statistical visualization             |
| Scikit-learn     | Machine learning and model evaluation |
| Joblib           | Model serialization                   |
| Streamlit        | Interactive web application           |
| Jupyter Notebook | Data analysis and experimentation     |
| Git & GitHub     | Version control and project hosting   |

## 📁 Project Structure

```text
house-price-prediction/
│
├── assets/
│   ├── streamlit_app.png
│   ├── area_vs_price.png
│   ├── price_distribution.png
│   ├── correlation_heatmap.png
│   └── feature_importance.png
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

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/saraalnairat22-dev/house-price-prediction.git

cd house-price-prediction
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

For notebook analysis, install the additional packages if needed:

```bash
pip install seaborn jupyter
```

### 3. Run the Application

```bash
streamlit run app.py
```

### 4. Open the Jupyter Notebook

```bash
jupyter notebook
```

Open `house_price_analysis.ipynb.ipynb` to explore the data analysis and model development process.

## 🔮 Future Improvements

- Experiment with advanced regression algorithms.
- Apply hyperparameter optimization.
- Improve predictive performance through feature engineering.
- Use cross-validation for more reliable evaluation.
- Apply Explainable AI techniques.
- Add interactive visualizations to the application.
- Deploy the application online.

## ⚠️ Limitations

- Model predictions depend on the quality and coverage of the available dataset.
- The dataset contains 545 records, limiting the diversity of housing examples.
- Exact geographic location and current market conditions are not included.
- Predictions are estimates and should not be considered professional property valuations.

## 👩‍💻 Author

**Sara Alnairat**
Artificial Intelligence Student
Interested in Machine Learning, Artificial Intelligence, and Robotics.

- GitHub: [https://github.com/saraalnairat22-dev](https://github.com/saraalnairat22-dev)
- LinkedIn: [https://www.linkedin.com/in/sara-alnairat-4336aa297/](https://www.linkedin.com/in/sara-alnairat-4336aa297/)

---

\<p align="center">   \<b>Turning Housing Data into Intelligent Predictions.\</b>   \<br>   ⭐ If you find this project interesting, consider giving it a star! \</p>
