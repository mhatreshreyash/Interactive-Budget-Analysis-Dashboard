!pip install pyspark

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, desc
spark = SparkSession.builder.appName('GovBugetAnalysis').getOrCreate()
spark

df = spark.read.csv("/content/Department_Budget_2014_to_2025.csv", inferSchema=True, header=True) #Loading the data  # Add Header= TRUE

df.printSchema()
df.show()

import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
file_path = "/content/Department_Budget_2014_to_2025.csv"
df = pd.read_csv(file_path)

# Select required departments
departments = [
    "Ministry of Defence",
    "Ministry of Agriculture & Farmers Welfare",
    "Ministry of Health & Family Welfare",
    "Ministry of Education (Total)",
    "Department of Higher Education (Medical Ed.)"
]

# Filter the dataset
selected_df = df[df["Department"].isin(departments)]

# Transpose the dataframe to have years as index
selected_df = selected_df.set_index("Department").T

# Convert the index to integers (years)
selected_df.index = selected_df.index.astype(int)

# Plotting
plt.figure(figsize=(14, 8))
for col in selected_df.columns:
    plt.plot(selected_df.index, selected_df[col], marker='o', label=col)

plt.title("Budget Allocation Over the Years (2014–2025)", fontsize=16)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Budget Allocation (₹ Crores)", fontsize=12)
plt.grid(True)
plt.legend(loc='upper left')
plt.xticks(selected_df.index, rotation=45)
plt.tight_layout()
plt.show()



import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("/content/Department_Budget_2014_to_2025.csv")

# Selected departments
departments = [
    "Ministry of Defence",
    "Ministry of Agriculture & Farmers Welfare",
    "Ministry of Health & Family Welfare",
    "Ministry of Education (Total)",
    "Department of Higher Education (Medical Ed.)"
]

# Filter and transform
selected_df = df[df["Department"].isin(departments)]
selected_df = selected_df.set_index("Department").T
selected_df.index = selected_df.index.astype(int)


# Bar plot
selected_df.plot(kind="bar", figsize=(14, 8))
plt.title("Annual Budget Allocation (2014–2025)", fontsize=16)
plt.xlabel("Year")
plt.ylabel("Budget (₹ Crores)")
plt.legend(title="Departments", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load your data
df = pd.read_csv("/content/Department_Budget_2014_to_2025.csv")

# Selected departments
departments = [
    "Ministry of Defence",
    "Ministry of Agriculture & Farmers Welfare",
    "Ministry of Health & Family Welfare",
    "Ministry of Education (Total)",
    "Department of Higher Education (Medical Ed.)"
]

# Filter and reshape data
filtered_df = df[df["Department"].isin(departments)].set_index("Department")

# Years list
years = [str(year) for year in range(2014, 2025)]

# Plot pie charts year-wise
for year in years:
    data_year = filtered_df[year]

    plt.figure(figsize=(7, 7))
    plt.pie(data_year, labels=filtered_df.index, autopct='%1.1f%%', startangle=140)
    plt.title(f"Budget Share by Department – {year}", fontsize=14)
    plt.axis('equal')
    plt.tight_layout()
    plt.show()


# Area plot
selected_df.plot(kind='area', figsize=(14, 8), stacked=True, alpha=0.7, colormap='Set3')
plt.title("Cumulative Budget Area Plot (2014–2025)", fontsize=16)
plt.xlabel("Year")
plt.ylabel("Budget (₹ Crores)")
plt.legend(title="Department", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()



# Stacked bar plot
selected_df.plot(kind='bar', stacked=True, figsize=(14, 8), colormap='tab20')
plt.title("Stacked Budget Composition by Year", fontsize=16)
plt.xlabel("Year")
plt.ylabel("Total Budget (₹ Crores)")
plt.legend(title="Department", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()


# Heatmap using seaborn
plt.figure(figsize=(12, 6))
sns.heatmap(selected_df.T, annot=True, fmt=".0f", cmap="YlGnBu", linewidths=0.5)
plt.title("Heatmap of Department Budgets (₹ Crores)", fontsize=16)
plt.xlabel("Year")
plt.ylabel("Department")
plt.tight_layout()
plt.show()


