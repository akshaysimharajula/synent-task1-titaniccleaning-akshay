# Titanic Data Cleaning & Preprocessing

## Project Overview

This project is completed as part of the Synent Technologies Data Science Internship Program.

The objective of this task is to clean and preprocess the Titanic dataset so that it becomes ready for further data analysis and machine learning tasks.

The project focuses on handling missing values, removing duplicate records, converting data types, and renaming columns for better readability and understanding.

---

# Problem Statement

Raw datasets usually contain missing values, duplicate rows, inconsistent data types, and unclear column names. These issues reduce data quality and affect analysis results.

The goal of this project is to preprocess and clean the Titanic dataset using Python and Pandas.

---

# Dataset Information

Dataset Used: Titanic Dataset

Source: Kaggle

Dataset Link:
[https://www.kaggle.com/datasets/yasserh/titanic-dataset](https://www.kaggle.com/datasets/yasserh/titanic-dataset)

The dataset contains passenger information such as:

* Passenger details
* Age
* Gender
* Ticket class
* Fare
* Cabin
* Survival status

---

# Objectives

The main objectives of this project are:

* Handle missing values
* Remove duplicate records
* Convert incorrect data types
* Rename columns for better readability
* Generate a clean dataset ready for analysis

---

# Technologies Used

The following technologies and libraries were used in this project:

* Python
* Pandas
* NumPy
* Jupyter Notebook
* VS Code

---

# Project Structure

```bash
synent-task1-titaniccleaning-akshay/
│
├── data/
│   └── titanic.csv
│
├── cleaned_data/
│   └── cleaned_titanic.csv
│
├── notebook/
│   └── task1_titanic_cleaning.ipynb
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Installation

Follow the steps below to run the project.

## Step 1: Clone Repository

```bash
git clone https://github.com/akshaysimharajula/synent-task1-titaniccleaning-akshay.git
```

## Step 2: Open Project Folder

```bash
cd synent-task1-titaniccleaning-akshay
```

## Step 3: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

---

# Data Cleaning Process

## 1. Loading Dataset

The Titanic dataset is loaded using Pandas for preprocessing and analysis.

---

## 2. Handling Missing Values

### Age Column

Missing values in the Age column are filled using the median value to maintain data consistency.

### Embarked Column

Missing values in the Embarked column are filled using the most frequent category.

### Cabin Column

The Cabin column contains a large number of missing values, so it is removed from the dataset.

---

## 3. Removing Duplicate Rows

Duplicate rows are identified and removed to avoid repeated records in the dataset.

---

## 4. Converting Data Types

Required columns are converted into appropriate data types for better processing and analysis.

---

## 5. Renaming Columns

Some columns are renamed to improve readability and make the dataset easier to understand.

---

## 6. Saving Cleaned Dataset

The cleaned dataset is saved as a new CSV file for future analysis.

---

# How to Run the Project

Run the following command in the terminal:

```bash
python main.py
```

---

# Expected Output

After running the project:

* Missing values will be handled
* Duplicate rows will be removed
* Columns will be renamed
* Data types will be corrected
* A cleaned CSV file will be generated

Generated File:

```bash
cleaned_data/cleaned_titanic.csv
```

---

# Results

The dataset was successfully cleaned and preprocessed.

Key improvements made:

* Missing values handled successfully
* Duplicate rows removed
* Better column naming applied
* Dataset prepared for future analysis and machine learning

---

# Conclusion

This project demonstrates the complete data cleaning and preprocessing workflow using Python and Pandas.

Data preprocessing is an important step in data science because clean data improves analysis quality and machine learning model performance.

The cleaned Titanic dataset is now ready for exploratory data analysis and predictive modeling.

---

# Author

Akshay

GitHub:
[https://github.com/akshaysimharajula](https://github.com/akshaysimharajula)