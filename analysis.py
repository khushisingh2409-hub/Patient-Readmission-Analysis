import pandas as pd

# Load the dataset
df = pd.read_csv("patient_readmission_data.csv")

# Show first 5 rows
print("First 5 Records:")
print(df.head())

# Shape of dataset
print("\nDataset Shape:")
print(df.shape)

# Dataset information
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Statistical summary
print("\nSummary Statistics:")
print(df.describe())

# Total patients
print("\nTotal Patients:", len(df))

# Readmission rate
print("\nReadmission Rate (%):")
print(df["Readmitted_30_Days"].value_counts(normalize=True) * 100)

# Average hospital bill
print("\nAverage Total Bill:")
print(df["Total_Bill"].mean())

# Average length of stay
print("\nAverage Length of Stay:")
print(df["Length_of_Stay"].mean())

# Top diagnoses
print("\nTop Diagnoses:")
print(df["Diagnosis"].value_counts())

# Readmission by diagnosis
print("\nReadmission by Diagnosis:")
print(pd.crosstab(df["Diagnosis"], df["Readmitted_30_Days"]))

# Average bill by department
print("\nAverage Bill by Department:")
print(df.groupby("Department")["Total_Bill"].mean())

# Highest risk patients
print("\nTop 10 Highest Risk Patients:")
print(df.sort_values(by="Risk_Score", ascending=False).head(10))

# Save cleaned dataset
df.to_csv("clean_patient_data.csv", index=False)

print("\nAnalysis Completed Successfully!")
