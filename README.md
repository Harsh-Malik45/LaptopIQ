# 💻 LaptopIQ – Used Laptop Price Prediction

### An End-to-End Machine Learning Project for Predicting Laptop Prices

LaptopIQ is a machine learning-powered web application that predicts laptop prices based on hardware specifications such as brand, processor, RAM, storage, graphics card, and display configuration.

Built using Python, Scikit-learn, and Streamlit, this project demonstrates a complete machine learning workflow — from data exploration and preprocessing to model training, evaluation, model deployment, and interactive price prediction.

---

## 🚀 Project Overview

Determining the price of a used laptop can be challenging because its value depends on several factors, including brand, processor, RAM, storage, graphics capabilities, and display specifications.

LaptopIQ addresses this problem by using machine learning regression algorithms to estimate laptop prices from user-provided specifications.

The application provides a simple and interactive interface where users can enter laptop configurations and receive an estimated price.

## ✨ Key Features

- 💰 **Laptop Price Prediction:** Predict estimated prices using laptop specifications.
- 🤖 **Multiple ML Algorithms:** Implement and compare Linear Regression, Decision Tree, and Random Forest.
- ⚙️ **Hyperparameter Tuning:** Optimize Random Forest using RandomizedSearchCV.
- 🧹 **Data Preprocessing:** Handle missing values, categorical encoding, and numerical scaling.
- 📊 **Model Evaluation:** Evaluate models using MAE, RMSE, and R² Score.
- 🔄 **ML Pipeline:** Combine preprocessing and model prediction into a single Scikit-learn pipeline.
- 💾 **Model Persistence:** Save and load the trained model using Joblib.
- 🖥️ **Interactive Web Interface:** Modern application built using Streamlit.
- ⚡ **Instant Predictions:** Generate predictions based on user-selected laptop specifications.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Web Framework | Streamlit |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

## 📊 Dataset Information

The project uses a laptop dataset containing **662 records** with laptop specifications and their corresponding price values.

### Input Features

| Feature | Description |
|---|---|
| Brand | Laptop manufacturer |
| Model | Laptop model |
| CPU | Processor specifications |
| RAM | Installed memory |
| Storage | Storage capacity |
| Storage type | Type of storage (SSD/HDD) |
| GPU | Graphics processor |
| Screen | Display size |
| Touch | Touchscreen availability |
| GPU_Available | Graphics availability indicator |

**Target Variable:** `Final Price`

The model learns relationships between laptop specifications and their corresponding prices to generate predictions.

## 🔍 Machine Learning Workflow

The project follows a structured end-to-end machine learning workflow.

### 1. Data Understanding
- Load the dataset using Pandas.
- Examine dataset dimensions and data types.
- Perform initial data inspection.
- Understand numerical and categorical features.

### 2. Exploratory Data Analysis (EDA)
- Analyze numerical and categorical variables.
- Study feature distributions.
- Identify relationships between laptop specifications and prices.
- Visualize patterns and correlations.
- Identify potential outliers.

### 3. Data Preprocessing
- Handle missing values using `SimpleImputer`.
- Encode categorical variables using `OneHotEncoder`.
- Scale numerical features using `StandardScaler`.
- Combine preprocessing operations using `ColumnTransformer`.

### 4. Train-Test Split
- Separate independent and dependent variables.
- Divide the dataset into training and testing sets.
- Prepare data for model training and evaluation.

### 5. Model Training

Implemented and evaluated the following regression algorithms:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### 6. Hyperparameter Tuning
- Apply `RandomizedSearchCV`.
- Search for better Random Forest hyperparameter combinations.
- Evaluate the tuned model against the original models.

### 7. Model Evaluation

Compare model performance using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

### 8. Model Deployment
- Save the complete trained ML pipeline using Joblib.
- Load the saved model in the Streamlit application.
- Accept user input through an interactive interface.
- Generate laptop price predictions.

## 📈 Model Performance

The following table shows the evaluation results obtained on the test dataset.

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 278.21 | 401.34 | **0.8209** |
| Random Forest | 285.60 | 439.69 | 0.7850 |
| Tuned Random Forest | 292.94 | 447.58 | 0.7772 |
| Decision Tree | 332.72 | 514.55 | 0.7055 |

### 🏆 Best Performing Model: Linear Regression

Linear Regression achieved the best performance among the evaluated models on the current test split.

| Evaluation Metric | Result |
|---|---:|
| MAE | 278.21 |
| RMSE | 401.34 |
| R² Score | 0.8209 |

**Interpretation:** An R² score of 0.8209 indicates that the model explains approximately 82.09% of the variance in the test-set target values.

*Note: These results are based on the current train-test split. Actual prediction performance may vary on unseen data. Error values use the same units as the dataset's target variable.*

## 🖥️ Application Preview

LaptopIQ provides a modern, interactive interface for entering laptop specifications and generating estimated prices.

### 🏠 Home Page

![LaptopIQ Home Page](https://github.com/user-attachments/assets/5eadd2bc-3525-4e10-9906-80768f2c9e53)

### 💰 Price Prediction Interface

![LaptopIQ Prediction Interface](https://github.com/user-attachments/assets/0456620f-fdd2-465e-b642-3673b97b195b)

## 📁 Project Structure

```text
used-laptop-price-prediction/
│
├── dataset/
│   └── laptops.csv
│
├── notebooks/
│   └── Laptop_Price_Predictor.ipynb
│
├── models/
│   └── laptop_price_model.pkl
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run LaptopIQ on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/Harsh-Malik45/used-laptop-price-prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd used-laptop-price-prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser.

Alternatively, access it at:

```text
http://localhost:8501
```

## 💡 How to Use LaptopIQ

1. Launch the Streamlit application.
2. Select the laptop brand and model.
3. Enter processor and RAM specifications.
4. Select storage capacity and storage type.
5. Provide graphics and display information.
6. Click the prediction button.
7. View the estimated laptop price.

The application uses the saved machine learning pipeline to preprocess the inputs and generate a prediction.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Developing an end-to-end machine learning project.
- Performing Exploratory Data Analysis (EDA).
- Data cleaning and preprocessing.
- Handling missing values and outliers.
- Encoding categorical variables.
- Feature scaling and transformation.
- Implementing regression algorithms.
- Hyperparameter tuning using RandomizedSearchCV.
- Evaluating machine learning models.
- Building Scikit-learn preprocessing pipelines.
- Saving and loading models using Joblib.
- Developing interactive applications using Streamlit.
- Managing projects using Git and GitHub.

## 🔮 Future Improvements

- Integrate a larger and more representative used-laptop dataset.
- Experiment with advanced algorithms such as XGBoost and Gradient Boosting.
- Improve model performance through feature engineering.
- Include laptop age and physical condition as additional features.
- Apply cross-validation for more reliable model evaluation.
- Add model explainability using SHAP.
- Deploy the application publicly.
- Improve prediction reliability using external testing data.

## 👨‍💻 Author

**Harsh Malik**

B.Tech Computer Science Engineering Student

- GitHub: [Harsh-Malik45](https://github.com/Harsh-Malik45)
- Project: [LaptopIQ – Used Laptop Price Prediction](https://github.com/Harsh-Malik45/used-laptop-price-prediction)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with ❤️ using Python, Machine Learning, and Streamlit.**
