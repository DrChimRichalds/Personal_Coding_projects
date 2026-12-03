

import pandas as pd

path = "/Users/charlesmullins/Documents/Documents - Charles’s MacBook Air/2026/Udemy_COurses/Python_Data_science/Refactored_Py_DS_ML_Bootcamp-master/04-Pandas-Exercises"

sal = pd.read_csv(f"{path}/Salaries.csv")

print(sal.head())

sal.info()

print(sal['BasePay'].mean())

print(sal['OvertimePay'].max())