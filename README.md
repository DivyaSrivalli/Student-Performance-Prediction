# Student Performance Prediction

A Machine Learning project that predicts a student's mathematics score based on their reading and writing scores using Linear Regression.

## Project Overview

This project uses a Linear Regression model to predict mathematics performance from two input features:
- Reading Score
- Writing Score

The trained model is integrated into a Streamlit web application where users can enter scores and get predictions.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Streamlit
- Jupyter Notebook

## Dataset

Dataset: Students Performance in Exams (Kaggle)

The dataset contains students' reading, writing, and mathematics scores.

## Machine Learning Workflow

1. Loaded and explored the dataset.
2. Selected reading and writing scores as input features.
3. Selected mathematics score as the target variable.
4. Split the dataset into training and testing sets (80:20).
5. Trained a Linear Regression model.
6. Evaluated the model using regression metrics.
7. Saved the trained model using Joblib.
8. Integrated the model into a Streamlit application.

## Model Evaluation

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 7.35 |
| Mean Squared Error (MSE) | 77.24 |
| Root Mean Squared Error (RMSE) | 8.79 |
| R² Score | 0.683 |

The model explains approximately 68.26% of the variation in mathematics scores on the test dataset.

## Project Structure

```text
Student_Performance_Prediction/
│
├── app.py
├── student_performance_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## Run Locally

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Student_Performance_Prediction
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## Application

Enter reading and writing scores to get a predicted mathematics score.

## Author

Divya Srivalli

GitHub: [DivyaSrivalli](https://github.com/DivyaSrivalli)