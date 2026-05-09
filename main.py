import pandas as pd

# Load Titanic Dataset
df = pd.read_csv("data/titanic.csv")

# Display original dataset shape
print("Original Dataset Shape:", df.shape)

# -----------------------------------
# Handle Missing Values
# -----------------------------------

# Fill missing Age values with median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Embarked values with mode
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Drop Cabin column because it contains too many missing values
if "Cabin" in df.columns:
    df.drop(columns=["Cabin"], inplace=True)

# -----------------------------------
# Remove Duplicate Rows
# -----------------------------------

duplicates = df.duplicated().sum()
print("Duplicate Rows:", duplicates)

df.drop_duplicates(inplace=True)

# -----------------------------------
# Convert Data Types
# -----------------------------------

df["Survived"] = df["Survived"].astype(int)
df["Pclass"] = df["Pclass"].astype(int)

# -----------------------------------
# Rename Columns
# -----------------------------------

df.rename(columns={
    "Pclass": "Passenger_Class",
    "Sex": "Gender",
    "SibSp": "Siblings_Spouses",
    "Parch": "Parents_Children"
}, inplace=True)

# -----------------------------------
# Display Cleaned Dataset Info
# -----------------------------------

print("\nCleaned Dataset Shape:", df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDataset Preview:")
print(df.head())

# -----------------------------------
# Save Cleaned Dataset
# -----------------------------------

df.to_csv("cleaned_data/cleaned_titanic.csv", index=False)

print("\nCleaned dataset saved successfully!")