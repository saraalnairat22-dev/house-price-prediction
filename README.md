# 🏡 House Price Prediction

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=rect&color=0:10172A,45:164E63,100:0F766E&height=230&section=header&text=House%20Price%20Prediction&fontSize=40&fontColor=FFFFFF&fontAlignY=40&desc=Machine%20Learning%20%7C%20Real%20Estate%20Analytics%20%7C%20Predictive%20Modeling&descSize=14&descAlignY=65](https://capsule-render.vercel.app/api?type=rect\&color=0:10172A,45:164E63,100:0F766E\&height=230\&section=header\&text=House%20Price%20Prediction\&fontSize=40\&fontColor=FFFFFF\&fontAlignY=40\&desc=Machine%20Learning%20%7C%20Real%20Estate%20Analytics%20%7C%20Predictive%20Modeling\&descSize=14\&descAlignY=65)" width="100%" />
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Machine%20Learning-0F766E?style=for-the-badge](https://img.shields.io/badge/Machine%20Learning-0F766E?style=for-the-badge)"/>
\</p>

\<p align="center">
&#x20; \<b>Predicting Property Values Through Data and Machine Learning.\</b>
&#x20; \<br/>
&#x20; An interactive machine learning application that estimates house prices based on property characteristics.
\</p>

---

## 📌 Overview

House prices are influenced by multiple factors, including property size, number of bedrooms, bathrooms, location-related characteristics, and available facilities.

**House Price Prediction** is a machine learning project that analyzes housing data and develops regression models to estimate property prices based on different house features.

The project follows a complete data science workflow, including data exploration, preprocessing, visualization, model training, evaluation, and deployment through an interactive Streamlit application.

## 🎯 Project Objectives

- Explore and understand housing data.
- Perform data cleaning and preprocessing.
- Analyze relationships between property features and prices.
- Apply categorical feature encoding.
- Train and compare multiple regression algorithms.
- Evaluate models using MAE, RMSE, and R².
- Identify the most influential features in house price prediction.
- Build an interactive application for estimating house prices.

## 🏠 Application Preview

\<p align="center">
&#x20; \<img src="[https://raw.githubusercontent.com/saraalnairat22-dev/house-price-prediction/main/house_background.jpg](https://raw.githubusercontent.com/saraalnairat22-dev/house-price-prediction/main/house_background.jpg)" width="95%" alt="House Price Prediction Application Background"/>
\</p>

The project includes an interactive Streamlit interface where users can enter property information and receive an estimated house price.

### Application Features

- Property area input (square feet).
- Number of bedrooms and bathrooms.
- Number of stories and parking spaces.
- Main road accessibility.
- Guest room and basement availability.
- Hot water heating and air conditioning.
- Preferred area selection.
- Furnishing status selection.
- Instant price prediction.

## 📊 Dataset

The project uses a housing dataset containing **545 records and 13 columns**.

### Dataset Features

| Feature          | Description                           |
| ---------------- | ------------------------------------- |
| price            | House selling price (target variable) |
| area             | Property area                         |
| bedrooms         | Number of bedrooms                    |
| bathrooms        | Number of bathrooms                   |
| stories          | Number of floors/stories              |
| mainroad         | Main road accessibility               |
| guestroom        | Guest room availability               |
| basement         | Basement availability                 |
| hotwaterheating  | Hot water heating availability        |
| airconditioning  | Air conditioning availability         |
| parking          | Number of parking spaces              |
| prefarea         | Preferred area indicator              |
| furnishingstatus | Furnishing condition                  |

### Dataset Overview

- Total Records: 545
- Total Features: 13
- Target Variable: `price`
- Missing Values: 0
- Duplicate Records: 0

## 🔍 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the distribution of house prices and investigate the relationships between property characteristics.

Key analysis areas include:

- House area versus selling price.
- Distribution of house prices.
- Numerical feature statistics.
- Categorical feature analysis.
- Correlation and feature relationships.

### House Area vs. Price

The relationship between property area and selling price was explored using scatter plots to understand how property size relates to market value.

### House Price Distribution

A histogram was used to examine the distribution of house prices across the dataset.

## ⚙️ Machine Learning Workflow

```mermaid
flowchart TD
    A[Housing Dataset] --> B[Data Exploration]
    B --> C[Data Cleaning]
    C --> D[Exploratory Data Analysis]
    D --> E[Categorical Encoding]
    E --> F[Train Test Split]
    F --> G[Model Training]
    G --> H[Model Evaluation]
    H --> I[Best Model Selection]
    I --> J[Model Saving]
    J --> K[Streamlit Application]
    K --> L[House Price Prediction]
```

## 🤖 Model Development

Four regression algorithms were implemented and evaluated.

| Model                       | Description                                                           |
| --------------------------- | --------------------------------------------------------------------- |
| Linear Regression           | Establishes a linear relationship between features and house prices.  |
| Decision Tree Regressor     | Learns decision rules from property features.                         |
| Random Forest Regressor     | Combines multiple decision trees to improve prediction.               |
| Gradient Boosting Regressor | Builds an ensemble of trees sequentially to reduce prediction errors. |

### Data Preprocessing

The preprocessing workflow includes:

- Separating input features and target variable.
- Encoding categorical variables using One-Hot Encoding.
- Splitting the dataset into training and testing sets.
- Using an 80/20 train-test split.
- Setting `random_state=42` for reproducibility.

## 📈 Model Evaluation & Results

The models were evaluated using three regression metrics:

- **MAE:** Mean Absolute Error.
- **RMSE:** Root Mean Squared Error.
- **R² Score:** Coefficient of Determination.

### Model Comparison

| Model             |          MAE |         RMSE |     R² |
| ----------------- | -----------: | -----------: | -----: |
| Linear Regression |   970,043.40 | 1,324,506.96 | 0.6529 |
| Decision Tree     | 1,230,810.49 | 1,643,522.79 | 0.4656 |
| Random Forest     | 1,021,546.04 | 1,400,565.97 | 0.6119 |
| Gradient Boosting |   973,405.83 | 1,328,783.17 | 0.6507 |

### 🏆 Best Performing Model

**Linear Regression**

Based on the recorded test results, Linear Regression achieved the best overall performance among the evaluated models.

- MAE: 970,043.40
- RMSE: 1,324,506.96
- R² Score: 0.6529

The model explains approximately 65.29% of the variation in house prices on the test set.

## 🔑 Feature Importance

Random Forest feature importance was used to identify which property characteristics contributed most to the model's predictions.

| Feature          | Importance |
| ---------------- | ---------: |
| Area             |     46.84% |
| Bathrooms        |     15.15% |
| Air Conditioning |      6.27% |
| Parking          |      5.75% |
| Stories          |      5.71% |

### Key Insights

1. **Area:** The most influential feature, representing approximately 46.84% of the Random Forest feature importance.
2. **Bathrooms:** The second most influential feature, with approximately 15.15%.
3. **Air Conditioning:** Contributes to the model's predictive decisions.
4. **Parking:** Parking availability is another relevant property characteristic.
5. **Stories:** The number of stories also contributes to price estimation.

*Feature importance indicates model reliance on features, not proof of causal relationships.*

## 🖥️ Interactive Prediction Application

The project includes a web-based application developed using Streamlit.

Users can provide property details through an interactive interface and obtain an estimated house price using the trained Linear Regression model.

### How It Works

1. Enter the house area.
2. Select the number of bedrooms and bathrooms.
3. Specify the number of stories and parking spaces.
4. Select available property facilities.
5. Choose the furnishing status.
6. Click **Predict House Price**.
7. View the estimated property price.

## 🛠️ Technologies & Tools

| Technology       | Purpose                                    |
| ---------------- | ------------------------------------------ |
| Python           | Core programming language                  |
| Pandas           | Data manipulation and analysis             |
| NumPy            | Numerical computing                        |
| Matplotlib       | Data visualization                         |
| Seaborn          | Statistical visualization                  |
| Scikit-learn     | Machine learning algorithms and evaluation |
| Joblib           | Saving and loading trained models          |
| Streamlit        | Interactive web application                |
| Jupyter Notebook | Data analysis and model development        |
| Git & GitHub     | Version control and project hosting        |

## 📁 Project Structure

```text
house-price-prediction/
│
├── Housing.csv
│
├── app.py
│
├── house_background.jpg
│
├── house_price_analysis.ipynb.ipynb
│
├── house_price_model.pkl
│
├── feature_names.pkl
│
├── requirements.txt
│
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

For the analysis notebook, install Seaborn if it is not already available:

```bash
pip install seaborn jupyter
```

### 3. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser.

### 4. Open the Jupyter Notebook

```bash
jupyter notebook
```

Open `house_price_analysis.ipynb.ipynb` to explore the data analysis and model development workflow.

## 🔮 Future Improvements

- Experiment with advanced regression algorithms.
- Apply hyperparameter optimization.
- Improve prediction accuracy through feature engineering.
- Use cross-validation for more reliable model evaluation.
- Apply explainable AI techniques to improve model interpretability.
- Add interactive data visualization to the application.
- Deploy the application online for public access.

## ⚠️ Limitations

- Predictions depend on the quality and coverage of the available dataset.
- The dataset contains 545 records, which limits the diversity of housing examples.
- Important factors such as exact geographic location and current market conditions are not included.
- Predictions are estimates and should not be considered professional property valuations.

## 👩‍💻 Author

\<p align="center">   \<b>Sara Alnairat\</b>   \<br/>   Artificial Intelligence Student   \<br/>   Machine Learning & AI Enthusiast   \<br/>\<br/>   \<a href="[https://github.com/saraalnairat22-dev](https://github.com/saraalnairat22-dev)">     \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)"/>   \</a>   \<a href="[https://www.linkedin.com/in/sara-alnairat-4336aa297/](https://www.linkedin.com/in/sara-alnairat-4336aa297/)">     \<img src="[https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)"/>   \</a> \</p>

---

\<p align="center">   \<b>Transforming Property Data into Intelligent Predictions.\</b>   \<br/>   ⭐ If you find this project interesting, consider giving it a star! \</p>
