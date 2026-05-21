import pandas as pd
import numpy as np
df = pd.read_csv("student_scores.csv")
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    df[col].fillna(df[col].mean(), inplace=True)
df['exam_date'] = pd.to_datetime(df['exam_date'])
df = df.drop_duplicates()
def remove_outliers(data, column):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    return data[
        (data[column] >= lower) &
        (data[column] <= upper)
    ]
df = remove_outliers(df, 'math_score')
df = remove_outliers(df, 'science_score')

print("Cleaned Dataset:")
print(df)
