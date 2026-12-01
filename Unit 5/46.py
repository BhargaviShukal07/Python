import pandas as pd

# Read CSV file
df = pd.read_csv("data.csv")
print("CSV Data:")
print(df)

# Read Excel file
df = pd.read_excel("data.xlsx")
print("\nExcel Data:")
print(df)
