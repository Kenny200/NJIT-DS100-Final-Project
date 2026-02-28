import pandas as pd
import matplotlib.pyplot as plt  # ✅ correct import

# Read the Excel file
df = pd.read_excel("DS100 Project - cancer patient data sets.xlsx", sheet_name="Sheet1")

# Normalize column names (lowercase, no spaces)
df.columns = df.columns.str.strip().str.lower()

# Drop patient_id if it exists
df = df.drop(columns=['patient_id'], errors='ignore')

# Map gender codes to labels
if 'gender' in df.columns:
    df['gender'] = df['gender'].map({1: 'M', 2: 'F'})

# Check data before filtering
print("Data shape before filtering:", df.shape)
print("\nColumn value ranges:")
for col in ['smoking', 'alcohol use', 'air pollution', 'balanced diet', 'obesity']:
    if col in df.columns:
        print(f"{col}: min={df[col].min()}, max={df[col].max()}")

# Filter rows where ALL risk factor columns are between 1-10
risk_columns = ['smoking', 'alcohol use', 'air pollution', 'balanced diet', 'obesity']
for col in risk_columns:
    if col in df.columns:
        df = df[(df[col] >= 1) & (df[col] <= 10)]

# Calculate average risk factors by cancer level
if 'level' in df.columns:
    avg_by_level = df.groupby('level')[risk_columns].mean()
    print("\nAverage Risk Factors by Cancer Level:")
    print(avg_by_level.round(2))
else:
    print("\n Column 'level' not found in dataset.")
    avg_by_level = pd.DataFrame()

# Visualization 1: Overall averages
plt.figure(figsize=(10, 6))
df[risk_columns].mean().plot(kind='bar', color='steelblue')
plt.title('Average Lifestyle Scores Across All Patients', fontsize=14, fontweight='bold')
plt.ylabel('Average Score (1–10)', fontsize=12)
plt.xlabel('Risk Factors', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

# Visualization 2: Averages by cancer level (if available)
if not avg_by_level.empty:
    plt.figure(figsize=(12, 6))
    avg_by_level.plot(kind='bar')
    plt.title('Lifestyle Factors by Cancer Risk Level (Low, Medium, High)', fontsize=14, fontweight='bold')
    plt.ylabel('Average Score (1–10)', fontsize=12)
    plt.xlabel('Cancer Level', fontsize=12)
    plt.legend(title='Risk Factors', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.xticks(rotation=0)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.show()
