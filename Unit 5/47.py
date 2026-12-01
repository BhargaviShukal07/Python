import pandas as pd

data = {
    'Name': ['Bhargavi', 'Keval', 'Sujal'],
    'Marks': [85, None, 75]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

print("\nAfter dropna():")
print(df.dropna())

print("\nAfter fillna():")
print(df.fillna(0))
